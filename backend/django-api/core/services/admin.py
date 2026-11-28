"""Administração: escolas → professores → alunos dependentes.

Porte de GetAdminOverview, buildAdminTree e das mutações Admin* da API Node,
agora com o ORM do Django em vez de SQL bruto do SQL Connect.
"""
import uuid

from django.db import IntegrityError, transaction
from django.db.models import Count, OuterRef, Q, Subquery
from django.utils import timezone

from ..access import invalidate_access
from ..models import School, SchoolStaffInvite, User, UserRole, WorkshopEvent, WorkshopMembership
from ..serializers import iso, school_row, uuid_text

USER_LIMIT = 5000


def _latest_membership(field):
    return Subquery(
        WorkshopMembership.objects.filter(user_id=OuterRef('uid'))
        .order_by('-joined_at')
        .values(field)[:1]
    )


def load_overview_rows():
    schools = (
        School.objects.annotate(
            teacher_count=Count(
                'members', filter=Q(members__role=UserRole.TEACHER, members__is_test=False), distinct=True,
            ),
            student_count=Count(
                'members', filter=Q(members__role=UserRole.STUDENT, members__is_test=False), distinct=True,
            ),
            workshop_count=Count('workshops', distinct=True),
        )
        .order_by('-active', 'name')
    )
    users = (
        User.objects.filter(is_test=False)
        .annotate(
            workshop_event_id=_latest_membership('event_id'),
            workshop_name=_latest_membership('event__name'),
            workshop_team=_latest_membership('team__name'),
            workshop_class_name=_latest_membership('class_name'),
            workshop_teacher_uid=_latest_membership('event__created_by'),
        )
        .order_by('-role', 'preferred_name')[:USER_LIMIT]
    )
    invites = SchoolStaffInvite.objects.order_by('-created_at')
    workshops = (
        WorkshopEvent.objects.select_related('competition_period', 'created_by')
        .annotate(
            team_count=Count('teams', distinct=True),
            participant_count=Count('memberships__user', distinct=True),
        )
        .order_by('-created_at')
    )
    return {
        'schools': [
            {
                **school_row(school),
                'createdAt': iso(school.created_at),
                'teacherCount': school.teacher_count,
                'studentCount': school.student_count,
                'workshopCount': school.workshop_count,
            }
            for school in schools
        ],
        'users': [
            {
                'uid': user.uid,
                'preferredName': user.preferred_name,
                # E-mails de alunos nunca saem da API.
                'email': user.email if user.role == UserRole.TEACHER or user.is_admin else None,
                'role': user.role,
                'isAdmin': user.is_admin,
                'schoolId': uuid_text(user.school_id),
                'classGroup': user.class_group,
                'capiCoins': user.capi_coins,
                'currentPhase': user.current_phase,
                'profileCompleted': user.profile_completed,
                'createdAt': iso(user.created_at),
                'workshopEventId': uuid_text(user.workshop_event_id),
                'workshopName': user.workshop_name,
                'workshopTeam': user.workshop_team,
                'workshopClassName': user.workshop_class_name,
                'workshopTeacherUid': user.workshop_teacher_uid,
            }
            for user in users
        ],
        'invites': [
            {
                'id': uuid_text(invite.id),
                'email': invite.email,
                'schoolId': uuid_text(invite.school_id),
                'acceptedAt': iso(invite.accepted_at),
                'createdAt': iso(invite.created_at),
            }
            for invite in invites
        ],
        'workshops': [
            {
                'id': uuid_text(event.id),
                'name': event.name,
                'status': event.status,
                'schoolId': uuid_text(event.school_id),
                'createdByUid': event.created_by_id,
                'createdByName': getattr(event.created_by, 'preferred_name', None),
                'periodStatus': event.competition_period.status,
                'startsAt': iso(event.competition_period.starts_at),
                'endsAt': iso(event.competition_period.ends_at),
                'teamCount': event.team_count,
                'participantCount': event.participant_count,
            }
            for event in workshops
        ],
    }


def _describe_student(student):
    return {
        'uid': student['uid'],
        'preferredName': student.get('preferredName'),
        'classGroup': student.get('classGroup'),
        'workshopName': student.get('workshopName'),
        'workshopTeam': student.get('workshopTeam'),
        'workshopClassName': student.get('workshopClassName'),
        'capiCoins': int(student.get('capiCoins') or 0),
        'currentPhase': int(student.get('currentPhase') or 0),
        'schoolId': student.get('schoolId'),
        'profileCompleted': bool(student.get('profileCompleted')),
    }


def _teacher_card(teacher):
    return {
        'uid': teacher['uid'],
        'preferredName': teacher.get('preferredName'),
        'email': teacher.get('email'),
        'isAdmin': bool(teacher.get('isAdmin')),
    }


def build_admin_tree(schools=(), users=(), invites=(), workshops=()):
    """Mesmo resultado de buildAdminTree (admin.mjs).

    Um aluno é dependente de um professor quando participou de uma oficina
    criada por ele; alunos da escola sem oficina ficam em "sem professor".
    """
    teachers = [user for user in users if user.get('role') == UserRole.TEACHER]
    students = [user for user in users if user.get('role') != UserRole.TEACHER]
    school_ids = {school['id'] for school in schools}

    school_nodes = []
    for school in schools:
        school_teachers = [teacher for teacher in teachers if teacher.get('schoolId') == school['id']]
        teacher_ids = {teacher['uid'] for teacher in school_teachers}
        school_students = [
            student for student in students
            if student.get('schoolId') == school['id']
            or (student.get('workshopTeacherUid') and student['workshopTeacherUid'] in teacher_ids)
        ]
        school_nodes.append({
            **school,
            'teachers': [
                {
                    **_teacher_card(teacher),
                    'workshops': [item for item in workshops if item.get('createdByUid') == teacher['uid']],
                    'dependents': [
                        _describe_student(student) for student in school_students
                        if student.get('workshopTeacherUid') == teacher['uid']
                    ],
                }
                for teacher in school_teachers
            ],
            'unassignedStudents': [
                _describe_student(student) for student in school_students
                if not student.get('workshopTeacherUid') or student['workshopTeacherUid'] not in teacher_ids
            ],
            'pendingInvites': [
                invite for invite in invites
                if invite.get('schoolId') == school['id'] and not invite.get('acceptedAt')
            ],
        })

    placed = {
        student['uid']
        for node in school_nodes
        for student in node['unassignedStudents'] + [
            dependent for teacher in node['teachers'] for dependent in teacher['dependents']
        ]
    }

    return {
        'schools': school_nodes,
        'teachersWithoutSchool': [
            _teacher_card(teacher) for teacher in teachers
            if not teacher.get('schoolId') or teacher['schoolId'] not in school_ids
        ],
        'studentsWithoutSchool': [
            _describe_student(student) for student in students if student['uid'] not in placed
        ],
        'workshopsWithoutSchool': [item for item in workshops if not item.get('schoolId')],
        'totals': {
            'schools': len(schools),
            'activeSchools': sum(1 for school in schools if school.get('active')),
            'teachers': len(teachers),
            'students': len(students),
            'workshops': len({item['id'] for item in workshops}),
            'pendingInvites': sum(1 for invite in invites if not invite.get('acceptedAt')),
        },
    }


def load_admin_overview():
    rows = load_overview_rows()
    return {**rows, 'tree': build_admin_tree(**rows)}


def create_school(data, actor_uid):
    """Devolve None quando o nome já está em uso (ON CONFLICT DO NOTHING)."""
    if School.objects.filter(name=data['name']).exists():
        return None
    now = timezone.now()
    try:
        with transaction.atomic():
            school = School.objects.create(
                id=uuid.uuid4(), active=True, created_by_uid=actor_uid,
                created_at=now, updated_at=now, **data,
            )
    except IntegrityError:
        return None
    return school_row(school)


def update_school(school_id, data):
    updated = School.objects.filter(id=school_id).update(updated_at=timezone.now(), **data)
    if not updated:
        return None
    return school_row(School.objects.get(id=school_id))


def assign_teacher(email, school_id, actor_uid):
    """Convite + promoção imediata de quem já tem perfil completo.

    Devolve None quando a escola não existe ou está inativa.
    """
    now = timezone.now()
    with transaction.atomic():
        school = School.objects.select_for_update().filter(id=school_id, active=True).first()
        if school is None:
            return None
        promoted = User.objects.filter(email__iexact=email, profile_completed=True).update(
            role=UserRole.TEACHER, school_id=school.id, updated_at=now,
        )
        invite, _ = SchoolStaffInvite.objects.update_or_create(
            email=email,
            defaults={
                'school_id': school.id,
                'invited_by_uid': actor_uid,
                'accepted_at': now if promoted else None,
            },
            create_defaults={
                'id': uuid.uuid4(),
                'school_id': school.id,
                'invited_by_uid': actor_uid,
                'accepted_at': now if promoted else None,
                'created_at': now,
            },
        )
    invalidate_access()
    account = User.objects.filter(email__iexact=email).values('preferred_name').first()
    invite_row = {
        'id': uuid_text(invite.id),
        'email': invite.email,
        'schoolId': uuid_text(invite.school_id),
        'acceptedAt': iso(invite.accepted_at),
        'preferredName': account['preferred_name'] if account else None,
    }
    was_promoted = bool(invite.accepted_at)
    return {
        'invite': invite_row,
        'promoted': {'preferredName': invite_row['preferredName']} if was_promoted else None,
        'status': 'PROMOTED' if was_promoted else 'INVITED',
    }


def revoke_teacher(uid):
    with transaction.atomic():
        account = User.objects.filter(uid=uid).values('email').first()
        if account:
            SchoolStaffInvite.objects.filter(email__iexact=account['email']).delete()
        revoked = User.objects.filter(uid=uid, role=UserRole.TEACHER).update(
            role=UserRole.STUDENT, updated_at=timezone.now(),
        )
    invalidate_access(uid)
    return revoked == 1


def delete_pending_invite(invite_id):
    deleted, _ = SchoolStaffInvite.objects.filter(id=invite_id, accepted_at__isnull=True).delete()
    return deleted == 1


def set_user_school(uid, school_id):
    if school_id is not None and not School.objects.filter(id=school_id).exists():
        return None
    updated = User.objects.filter(uid=uid).update(school_id=school_id, updated_at=timezone.now())
    invalidate_access(uid)
    if not updated:
        return None
    return {'uid': uid, 'schoolId': uuid_text(school_id)}
