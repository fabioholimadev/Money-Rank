"""Escola: turmas, ranking por temporada e painel dos alunos.

Regras (definidas em 11/12/2026):
- o ranking é por escola; os alunos e as turmas da mesma escola competem entre si;
- a escola escolhe a duração da temporada (semana, mês, trimestre ou período livre),
  os prêmios e se a turma é medida pela soma ou pela média dos pontos;
- os pontos são as moedas ganhas na trilha durante a temporada; as oficinas têm
  competição própria e ficam de fora;
- quem administra a escola: o admin do sistema ou um professor vinculado a ela.
"""
import calendar
from datetime import datetime, time, timedelta
from zoneinfo import ZoneInfo

from django.db import transaction
from django.db.models import Count, Max, Q, Sum
from django.utils import timezone

from .. import access
from ..errors import ApiError
from ..models import (
    ActivityAttempt,
    CapiCoinTransaction,
    ClassScoring,
    CompetitionPeriodScope,
    ProgressStatus,
    RankingCadence,
    RankingSeasonStatus,
    School,
    SchoolClass,
    SchoolRankingSeason,
    StudentProgress,
    User,
    UserRole,
)
from ..serializers import iso
from ..validation import is_uuid

LOCAL_TZ = ZoneInfo('America/Fortaleza')
MAX_CUSTOM_DAYS = 200
MAX_PRIZES = 20
STUDENT_LIMIT = 100


# ---------------------------------------------------------------------------
# Acesso
# ---------------------------------------------------------------------------

def school_for_staff(identity, school_id):
    """A escola, se quem pede é admin ou professor dela. Senão, 403 ou 404."""
    if not is_uuid(school_id):
        raise ApiError('invalid_school_id', status=400)
    school = School.objects.filter(pk=school_id).first()
    if school is None:
        raise ApiError('school_not_found', status=404)
    if access.is_admin_account(identity):
        return school
    if access.is_teacher_account(identity):
        row = access.get_user_access(identity)
        if row and str(row.get('school_id') or '') == str(school.id):
            return school
    raise ApiError('school_staff_required', status=403)


def student_with_school(identity):
    user = User.objects.select_related('school', 'school_class').filter(uid=identity.uid).first()
    if user is None or not user.profile_completed:
        raise ApiError('student_profile_required', status=409)
    return user


# ---------------------------------------------------------------------------
# Turmas
# ---------------------------------------------------------------------------

def _text(value, *, max_length, min_length=1, error):
    text = ' '.join(str(value or '').split())
    if len(text) < min_length or len(text) > max_length:
        raise ApiError(error, status=400)
    return text


def _optional_text(value, *, max_length, error):
    if value in (None, ''):
        return None
    return _text(value, max_length=max_length, error=error)


def class_json(school_class, students=None):
    data = {
        'id': str(school_class.id),
        'schoolId': str(school_class.school_id),
        'name': school_class.name,
        'grade': school_class.grade,
        'shift': school_class.shift,
        'active': school_class.active,
        'createdAt': iso(school_class.created_at),
    }
    if students is not None:
        data['students'] = students
    return data


def list_classes(school, *, include_inactive=False):
    rows = SchoolClass.objects.filter(school=school)
    if not include_inactive:
        rows = rows.filter(active=True)
    rows = rows.annotate(student_count=Count('students', filter=Q(students__role=UserRole.STUDENT)))
    return [class_json(row, students=row.student_count) for row in rows.order_by('name')]


def normalize_class_input(data, *, partial=False):
    if not isinstance(data, dict):
        raise ApiError('invalid_body', status=400)
    result = {}
    if not partial or 'name' in data:
        result['name'] = _text(data.get('name'), min_length=2, max_length=60, error='invalid_class_name')
    for key, size in (('grade', 40), ('shift', 20)):
        if not partial or key in data:
            result[key] = _optional_text(data.get(key), max_length=size, error=f'invalid_class_{key}')
    if partial and 'active' in data:
        if not isinstance(data['active'], bool):
            raise ApiError('invalid_class_active', status=400)
        result['active'] = data['active']
    return result


def create_class(school, data, creator_uid):
    if SchoolClass.objects.filter(school=school, name__iexact=data['name']).exists():
        raise ApiError('class_name_in_use', status=409)
    row = SchoolClass.objects.create(school=school, created_by_uid=creator_uid, **data)
    return class_json(row, students=0)


def update_class(school, class_id, data):
    if not is_uuid(class_id):
        raise ApiError('invalid_class_id', status=400)
    row = SchoolClass.objects.filter(school=school, pk=class_id).first()
    if row is None:
        raise ApiError('class_not_found', status=404)
    if 'name' in data and SchoolClass.objects.filter(
        school=school, name__iexact=data['name'],
    ).exclude(pk=row.pk).exists():
        raise ApiError('class_name_in_use', status=409)
    for key, value in data.items():
        setattr(row, key, value)
    row.updated_at = timezone.now()
    row.save()
    return class_json(row, students=row.students.filter(role=UserRole.STUDENT).count())


def join_class(user, class_id):
    """O aluno escolhe a própria turma, entre as turmas ativas da escola dele."""
    if user.school_id is None:
        raise ApiError('school_required', status=409)
    if not is_uuid(class_id):
        raise ApiError('invalid_class_id', status=400)
    school_class = SchoolClass.objects.filter(pk=class_id, school_id=user.school_id, active=True).first()
    if school_class is None:
        raise ApiError('class_not_found', status=404)
    User.objects.filter(uid=user.uid).update(school_class=school_class, updated_at=timezone.now())
    return class_json(school_class)


# ---------------------------------------------------------------------------
# Temporadas
# ---------------------------------------------------------------------------

def _add_months(day, months):
    month_index = day.month - 1 + months
    year = day.year + month_index // 12
    month = month_index % 12 + 1
    return day.replace(year=year, month=month, day=min(day.day, calendar.monthrange(year, month)[1]))


def _parse_datetime(value, error):
    if not isinstance(value, str) or not value.strip():
        raise ApiError(error, status=400)
    text = value.strip()
    try:
        if len(text) == 10:
            parsed = datetime.combine(datetime.fromisoformat(text).date(), time.min)
        else:
            parsed = datetime.fromisoformat(text.replace('Z', '+00:00'))
    except ValueError:
        raise ApiError(error, status=400) from None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=LOCAL_TZ)
    return parsed


def season_window(cadence, starts_at, ends_at=None):
    """Janela da temporada. Semana, mês e trimestre começam à meia-noite (horário de
    Fortaleza) do dia de início e terminam no mesmo horário do fim do intervalo."""
    if cadence == RankingCadence.CUSTOM:
        if ends_at is None:
            raise ApiError('season_end_required', status=400)
        end = ends_at
    else:
        local_day = starts_at.astimezone(LOCAL_TZ).date()
        starts_at = datetime.combine(local_day, time.min, tzinfo=LOCAL_TZ)
        if cadence == RankingCadence.WEEKLY:
            end_day = local_day + timedelta(days=7)
        elif cadence == RankingCadence.MONTHLY:
            end_day = _add_months(local_day, 1)
        else:
            end_day = _add_months(local_day, 3)
        end = datetime.combine(end_day, time.min, tzinfo=LOCAL_TZ)
    if end <= starts_at:
        raise ApiError('invalid_season_window', status=400)
    if end - starts_at > timedelta(days=MAX_CUSTOM_DAYS):
        raise ApiError('season_window_too_long', status=400)
    return starts_at, end


def normalize_prizes(value):
    if value in (None, ''):
        return []
    if not isinstance(value, list) or len(value) > MAX_PRIZES:
        raise ApiError('invalid_prizes', status=400)
    prizes = []
    for item in value:
        if not isinstance(item, dict):
            raise ApiError('invalid_prizes', status=400)
        target = item.get('target', 'STUDENT')
        position = item.get('position')
        if target not in ('STUDENT', 'CLASS') or not isinstance(position, int) or isinstance(position, bool) \
                or not 1 <= position <= 100:
            raise ApiError('invalid_prizes', status=400)
        description = _text(item.get('description'), min_length=2, max_length=160, error='invalid_prizes')
        prizes.append({'target': target, 'position': position, 'description': description})
    prizes.sort(key=lambda prize: (prize['target'] != 'CLASS', prize['position']))
    return prizes


def normalize_season_input(data, *, current=None):
    if not isinstance(data, dict):
        raise ApiError('invalid_body', status=400)
    cadence = data.get('cadence', current.cadence if current else RankingCadence.MONTHLY)
    if cadence not in RankingCadence.values:
        raise ApiError('invalid_cadence', status=400)
    scoring = data.get('classScoring', current.class_scoring if current else ClassScoring.TOTAL)
    if scoring not in ClassScoring.values:
        raise ApiError('invalid_class_scoring', status=400)
    if 'startsAt' in data or current is None:
        starts_at = _parse_datetime(data.get('startsAt'), 'invalid_season_start')
    else:
        starts_at = current.starts_at
    ends_at = None
    if data.get('endsAt') not in (None, ''):
        ends_at = _parse_datetime(data.get('endsAt'), 'invalid_season_end')
    elif current is not None and cadence == RankingCadence.CUSTOM:
        ends_at = current.ends_at
    starts_at, ends_at = season_window(cadence, starts_at, ends_at)
    if 'name' in data or current is None:
        name = _optional_text(data.get('name'), max_length=80, error='invalid_season_name') \
            or default_season_name(cadence, starts_at, ends_at)
    else:
        name = current.name
    prizes = normalize_prizes(data['prizes']) if 'prizes' in data else (current.prizes if current else [])
    return {
        'name': name, 'cadence': cadence, 'class_scoring': scoring,
        'starts_at': starts_at, 'ends_at': ends_at, 'prizes': prizes,
    }


MONTHS = ['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho', 'julho', 'agosto', 'setembro',
          'outubro', 'novembro', 'dezembro']


def default_season_name(cadence, starts_at, ends_at):
    start = starts_at.astimezone(LOCAL_TZ)
    last = (ends_at - timedelta(seconds=1)).astimezone(LOCAL_TZ)
    if cadence == RankingCadence.MONTHLY and start.day == 1:
        return f'Ranking de {MONTHS[start.month - 1]} de {start.year}'
    if cadence == RankingCadence.QUARTERLY:
        return f'Ranking do trimestre {start:%d/%m} a {last:%d/%m/%Y}'
    if cadence == RankingCadence.WEEKLY:
        return f'Ranking da semana {start:%d/%m} a {last:%d/%m/%Y}'
    return f'Ranking de {start:%d/%m} a {last:%d/%m/%Y}'


def season_json(season, *, now=None):
    now = now or timezone.now()
    return {
        'id': str(season.id),
        'schoolId': str(season.school_id),
        'name': season.name,
        'cadence': season.cadence,
        'classScoring': season.class_scoring,
        'status': season.status,
        'isOpen': season.status == RankingSeasonStatus.ACTIVE and season.starts_at <= now < season.ends_at,
        'startsAt': iso(season.starts_at),
        'endsAt': iso(season.ends_at),
        'closedAt': iso(season.closed_at),
        'prizes': season.prizes or [],
        'createdAt': iso(season.created_at),
    }


def list_seasons(school):
    now = timezone.now()
    return [season_json(row, now=now) for row in SchoolRankingSeason.objects.filter(school=school)[:100]]


def _get_season(school, season_id):
    if not is_uuid(season_id):
        raise ApiError('invalid_season_id', status=400)
    season = SchoolRankingSeason.objects.filter(school=school, pk=season_id).first()
    if season is None:
        raise ApiError('season_not_found', status=404)
    return season


def _ensure_no_active_overlap(school, starts_at, ends_at, exclude_id=None):
    rows = SchoolRankingSeason.objects.filter(
        school=school, status=RankingSeasonStatus.ACTIVE, starts_at__lt=ends_at, ends_at__gt=starts_at,
    )
    if exclude_id is not None:
        rows = rows.exclude(pk=exclude_id)
    if rows.exists():
        raise ApiError('season_overlap', status=409,
                       message='Já existe uma temporada ativa nesse intervalo. Encerre-a ou mude as datas.')


def create_season(school, data, creator_uid, *, activate=False):
    with transaction.atomic():
        if activate:
            _ensure_no_active_overlap(school, data['starts_at'], data['ends_at'])
        season = SchoolRankingSeason.objects.create(
            school=school, created_by_uid=creator_uid,
            status=RankingSeasonStatus.ACTIVE if activate else RankingSeasonStatus.DRAFT, **data,
        )
    return season_json(season)


def update_season(school, season_id, payload):
    season = _get_season(school, season_id)
    if season.status == RankingSeasonStatus.CLOSED:
        raise ApiError('season_closed', status=409, message='Uma temporada encerrada não pode ser alterada.')
    fields = {key: payload[key] for key in ('name', 'cadence', 'classScoring', 'startsAt', 'endsAt', 'prizes')
              if key in payload}
    data = normalize_season_input(fields, current=season)
    if season.status == RankingSeasonStatus.ACTIVE and data['starts_at'] != season.starts_at \
            and season.starts_at <= timezone.now():
        raise ApiError('season_already_started', status=409,
                       message='O início de uma temporada que já começou não pode mudar.')
    with transaction.atomic():
        if season.status == RankingSeasonStatus.ACTIVE:
            _ensure_no_active_overlap(school, data['starts_at'], data['ends_at'], exclude_id=season.pk)
        for key, value in data.items():
            setattr(season, key, value)
        season.updated_at = timezone.now()
        season.save()
    return season_json(season)


def set_season_status(school, season_id, status):
    season = _get_season(school, season_id)
    if status not in (RankingSeasonStatus.ACTIVE, RankingSeasonStatus.CLOSED):
        raise ApiError('invalid_season_status', status=400)
    if season.status == RankingSeasonStatus.CLOSED:
        raise ApiError('season_closed', status=409, message='Uma temporada encerrada não pode ser alterada.')
    with transaction.atomic():
        now = timezone.now()
        if status == RankingSeasonStatus.ACTIVE:
            _ensure_no_active_overlap(school, season.starts_at, season.ends_at, exclude_id=season.pk)
        else:
            season.final_standings = standings(season, student_limit=STUDENT_LIMIT, include_uid=True)
            season.closed_at = now
        season.status = status
        season.updated_at = now
        season.save()
    return season_json(season)


def delete_season(school, season_id):
    season = _get_season(school, season_id)
    if season.status != RankingSeasonStatus.DRAFT:
        raise ApiError('season_not_draft', status=409, message='Só rascunhos podem ser apagados. Encerre a temporada.')
    season.delete()


def create_next_season(school, season_id, creator_uid):
    """Cria a temporada seguinte com a mesma duração, pontuação e prêmios (em rascunho)."""
    season = _get_season(school, season_id)
    if season.cadence == RankingCadence.CUSTOM:
        length = season.ends_at - season.starts_at
        starts_at, ends_at = season_window(season.cadence, season.ends_at, season.ends_at + length)
    else:
        starts_at, ends_at = season_window(season.cadence, season.ends_at)
    return create_season(school, {
        'name': default_season_name(season.cadence, starts_at, ends_at),
        'cadence': season.cadence, 'class_scoring': season.class_scoring,
        'starts_at': starts_at, 'ends_at': ends_at, 'prizes': season.prizes or [],
    }, creator_uid)


def current_season(school_id, now=None):
    now = now or timezone.now()
    return SchoolRankingSeason.objects.filter(
        school_id=school_id, status=RankingSeasonStatus.ACTIVE, starts_at__lte=now, ends_at__gt=now,
    ).order_by('starts_at').first()


# ---------------------------------------------------------------------------
# Classificação
# ---------------------------------------------------------------------------

def season_points(school_id, starts_at, ends_at):
    """Pontos por aluno na janela: moedas positivas, sem dados de teste e sem oficinas."""
    return (
        CapiCoinTransaction.objects
        .filter(
            amount__gt=0, is_test=False, created_at__gte=starts_at, created_at__lt=ends_at,
            user__school_id=school_id, user__role=UserRole.STUDENT,
        )
        .exclude(competition_period__scope=CompetitionPeriodScope.WORKSHOP)
        .values('user_id')
        .annotate(points=Sum('amount'))
    )


def _dense_rank(rows, key):
    position, previous = 0, None
    for row in rows:
        if row[key] != previous:
            position += 1
            previous = row[key]
        row['position'] = position
    return rows


def standings(season, *, student_limit=STUDENT_LIMIT, include_uid=False, viewer_uid=None):
    points = {row['user_id']: row['points'] for row in season_points(season.school_id, season.starts_at, season.ends_at)}
    students = list(
        User.objects
        .filter(school_id=season.school_id, role=UserRole.STUDENT, profile_completed=True, is_test=False)
        .select_related('school_class')
        .only('uid', 'preferred_name', 'avatar_id', 'avatar_url', 'school_class__id', 'school_class__name')
    )
    student_rows = []
    for student in students:
        row = {
            'preferredName': student.preferred_name,
            'classId': str(student.school_class_id) if student.school_class_id else None,
            'className': student.school_class.name if student.school_class_id else None,
            'avatarId': student.avatar_id,
            'avatarUrl': student.avatar_url,
            'totalPoints': int(points.get(student.uid, 0)),
            '_uid': student.uid,
        }
        student_rows.append(row)
    student_rows.sort(key=lambda row: (-row['totalPoints'], row['preferredName'].lower()))
    _dense_rank(student_rows, 'totalPoints')

    classes = {
        str(row.id): {'classId': str(row.id), 'className': row.name, 'registeredStudents': 0,
                      'participatingStudents': 0, 'totalPoints': 0}
        for row in SchoolClass.objects.filter(school_id=season.school_id, active=True)
    }
    for row in student_rows:
        target = classes.get(row['classId'])
        if target is None:
            continue
        target['registeredStudents'] += 1
        target['totalPoints'] += row['totalPoints']
        if row['totalPoints'] > 0:
            target['participatingStudents'] += 1
    class_rows = list(classes.values())
    for row in class_rows:
        registered = row['registeredStudents']
        row['averagePoints'] = round(row['totalPoints'] / registered, 1) if registered else 0
        row['score'] = row['averagePoints'] if season.class_scoring == ClassScoring.AVERAGE else row['totalPoints']
    class_rows.sort(key=lambda row: (-row['score'], row['className'].lower()))
    _dense_rank(class_rows, 'score')

    me = None
    for row in student_rows:
        if viewer_uid and row['_uid'] == viewer_uid:
            me = {key: value for key, value in row.items() if key != '_uid'}
        if include_uid:
            row['uid'] = row['_uid']
        del row['_uid']
    return {
        'classRanking': class_rows,
        'individualRanking': student_rows[:max(1, min(student_limit, 500))],
        'me': me,
        'participants': len(student_rows),
    }


def season_ranking(season, **kwargs):
    if season.status == RankingSeasonStatus.CLOSED and season.final_standings:
        result = dict(season.final_standings)
        if not kwargs.get('include_uid'):
            viewer = kwargs.get('viewer_uid')
            rows = result.get('individualRanking', [])
            mine = next((row for row in rows if row.get('uid') == viewer), None) if viewer else None
            result['individualRanking'] = [{k: v for k, v in row.items() if k != 'uid'} for row in rows]
            result['me'] = {k: v for k, v in mine.items() if k != 'uid'} if mine else None
        return result
    return standings(season, **kwargs)


# ---------------------------------------------------------------------------
# Painel do professor: o que cada aluno da escola está fazendo
# ---------------------------------------------------------------------------

def student_overview(school, *, class_id=None):
    students = User.objects.filter(school=school, role=UserRole.STUDENT, is_test=False).select_related('school_class')
    if class_id:
        if not is_uuid(class_id):
            raise ApiError('invalid_class_id', status=400)
        students = students.filter(school_class_id=class_id)
    students = list(students.order_by('preferred_name'))
    uids = [student.uid for student in students]

    progress = {}
    for row in (
        StudentProgress.objects.filter(user_id__in=uids)
        .values('user_id')
        .annotate(
            completed=Count('phase_number', filter=Q(status=ProgressStatus.COMPLETED)),
            attempts=Sum('attempts'),
            correct=Sum('correct_answers'),
        )
    ):
        progress[row['user_id']] = row
    last_activity = {
        row['user_id']: row['last']
        for row in CapiCoinTransaction.objects.filter(user_id__in=uids, is_test=False)
        .values('user_id').annotate(last=Max('created_at'))
    }
    season = current_season(school.id)
    season_totals = {}
    if season is not None:
        season_totals = {row['user_id']: row['points']
                         for row in season_points(school.id, season.starts_at, season.ends_at)}

    from . import consent as consent_service
    consented = consent_service.accepted_uids(uids)

    rows = []
    for student in students:
        info = progress.get(student.uid, {})
        rows.append({
            'uid': student.uid,
            'preferredName': student.preferred_name,
            'classId': str(student.school_class_id) if student.school_class_id else None,
            'className': student.school_class.name if student.school_class_id else None,
            'profileCompleted': student.profile_completed,
            'currentPhase': student.current_phase,
            'phasesCompleted': info.get('completed') or 0,
            'attempts': info.get('attempts') or 0,
            'correctAnswers': info.get('correct') or 0,
            'capiCoins': student.capi_coins,
            'seasonPoints': int(season_totals.get(student.uid, 0)),
            'currentStreak': student.current_streak,
            'lastActivityAt': iso(last_activity.get(student.uid)),
            'consentAccepted': student.uid in consented,
        })
    return {
        'school': {'id': str(school.id), 'name': school.name},
        'season': season_json(season) if season else None,
        'students': rows,
    }


# ---------------------------------------------------------------------------
# Painel da escola (visão do professor): período atual x anterior
# ---------------------------------------------------------------------------

ANALYTICS_RANGES = {7, 30, 90}
HEATMAP_DAYS = 182
FINAL_PHASE = 4


def _local_day(value):
    return value.astimezone(LOCAL_TZ).date()


def school_analytics(school, *, days=30, class_id=None, now=None):
    """Números do painel: KPIs com o período anterior, série diária, funil da trilha,
    calendário de atividades (26 semanas), turmas e atividade recente."""
    if days not in ANALYTICS_RANGES:
        raise ApiError('invalid_range', status=400)
    now = now or timezone.now()
    students = User.objects.filter(school=school, role=UserRole.STUDENT, is_test=False)
    if class_id:
        if not is_uuid(class_id):
            raise ApiError('invalid_class_id', status=400)
        students = students.filter(school_class_id=class_id)
    student_rows = list(students.select_related('school_class').values(
        'uid', 'preferred_name', 'profile_completed', 'school_class_id', 'school_class__name',
    ))
    uids = [row['uid'] for row in student_rows]
    by_uid = {row['uid']: row for row in student_rows}

    today = _local_day(now)
    first_day = today - timedelta(days=2 * days - 1)
    since = datetime.combine(min(first_day, today - timedelta(days=HEATMAP_DAYS - 1)), time.min, tzinfo=LOCAL_TZ)

    attempts = list(
        ActivityAttempt.objects
        .filter(user_id__in=uids, is_test=False, created_at__gte=since)
        .values('user_id', 'activity_id', 'phase_number', 'score', 'passed', 'correct_answers',
                'wrong_answers', 'created_at')
    )
    coins = list(
        CapiCoinTransaction.objects
        .filter(user_id__in=uids, amount__gt=0, is_test=False, created_at__gte=since)
        .exclude(competition_period__scope=CompetitionPeriodScope.WORKSHOP)
        .values_list('user_id', 'amount', 'created_at')
    )

    def empty_day():
        return {'points': 0, 'attempts': 0, 'passed': 0, 'correct': 0, 'wrong': 0, 'active': set()}

    daily = {}
    for uid, amount, created in coins:
        day = daily.setdefault(_local_day(created), empty_day())
        day['points'] += amount
        day['active'].add(uid)
    for row in attempts:
        day = daily.setdefault(_local_day(row['created_at']), empty_day())
        day['attempts'] += 1
        day['passed'] += 1 if row['passed'] else 0
        day['correct'] += row['correct_answers']
        day['wrong'] += row['wrong_answers']
        day['active'].add(row['user_id'])

    def window(start_offset):
        days_list = [today - timedelta(days=start_offset + days - 1 - index) for index in range(days)]
        series = []
        totals = empty_day()
        for day in days_list:
            values = daily.get(day, empty_day())
            series.append({
                'date': day.isoformat(), 'points': values['points'], 'attempts': values['attempts'],
                'passed': values['passed'], 'activeStudents': len(values['active']),
            })
            for key in ('points', 'attempts', 'passed', 'correct', 'wrong'):
                totals[key] += values[key]
            totals['active'] |= values['active']
        answered = totals['correct'] + totals['wrong']
        kpis = {
            'activeStudents': len(totals['active']),
            'points': totals['points'],
            'attempts': totals['attempts'],
            'passedAttempts': totals['passed'],
            'accuracy': round(100 * totals['correct'] / answered, 1) if answered else 0,
        }
        return series, kpis

    current_series, current = window(0)
    previous_series, previous = window(days)

    completed = {}
    started = set()
    for row in StudentProgress.objects.filter(user_id__in=uids).values('user_id', 'phase_number', 'status'):
        started.add(row['user_id'])
        if row['status'] == ProgressStatus.COMPLETED:
            completed.setdefault(row['user_id'], set()).add(row['phase_number'])
    funnel = [
        {'key': 'registered', 'label': 'Cadastrados', 'value': len(student_rows)},
        {'key': 'profile', 'label': 'Perfil completo', 'value': sum(1 for row in student_rows if row['profile_completed'])},
        {'key': 'started', 'label': 'Começaram a trilha', 'value': len(started)},
        {'key': 'phase1', 'label': 'Concluíram a fase 1', 'value': sum(1 for phases in completed.values() if 1 in phases)},
        {'key': 'finished', 'label': 'Concluíram a trilha',
         'value': sum(1 for phases in completed.values() if set(range(1, FINAL_PHASE + 1)) <= phases)},
    ]

    heat_start = today - timedelta(days=HEATMAP_DAYS - 1)
    heatmap = [
        {'date': (heat_start + timedelta(days=index)).isoformat(),
         'attempts': daily.get(heat_start + timedelta(days=index), empty_day())['attempts']}
        for index in range(HEATMAP_DAYS)
    ]

    season = current_season(school.id, now)
    if season is not None:
        classes = standings(season)['classRanking']
    else:
        classes = []
        window_start = datetime.combine(today - timedelta(days=days - 1), time.min, tzinfo=LOCAL_TZ)
        points = {row['user_id']: row['points'] for row in season_points(school.id, window_start, now)}
        grouped = {}
        for row in User.objects.filter(school=school, role=UserRole.STUDENT, is_test=False,
                                       school_class__isnull=False).values('uid', 'school_class_id', 'school_class__name'):
            item = grouped.setdefault(str(row['school_class_id']), {
                'classId': str(row['school_class_id']), 'className': row['school_class__name'],
                'registeredStudents': 0, 'participatingStudents': 0, 'totalPoints': 0,
            })
            item['registeredStudents'] += 1
            value = int(points.get(row['uid'], 0))
            item['totalPoints'] += value
            item['participatingStudents'] += 1 if value > 0 else 0
        classes = sorted(grouped.values(), key=lambda row: (-row['totalPoints'], row['className'].lower()))
        for row in classes:
            row['averagePoints'] = round(row['totalPoints'] / row['registeredStudents'], 1)
            row['score'] = row['totalPoints']
        _dense_rank(classes, 'score')

    recent = []
    for row in sorted(attempts, key=lambda item: item['created_at'], reverse=True)[:8]:
        student = by_uid.get(row['user_id'], {})
        recent.append({
            'preferredName': student.get('preferred_name'),
            'className': student.get('school_class__name'),
            'activityId': row['activity_id'],
            'phaseNumber': row['phase_number'],
            'score': row['score'],
            'passed': row['passed'],
            'createdAt': iso(row['created_at']),
        })

    return {
        'school': {'id': str(school.id), 'name': school.name},
        'range': {'days': days, 'from': current_series[0]['date'], 'to': current_series[-1]['date']},
        'classId': class_id,
        'season': season_json(season, now=now) if season else None,
        'kpis': {'current': current, 'previous': previous},
        'series': {'current': current_series, 'previous': previous_series},
        'funnel': funnel,
        'heatmap': heatmap,
        'classes': classes,
        'recent': recent,
    }

