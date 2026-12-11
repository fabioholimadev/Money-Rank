from django.urls import path

from . import views
from . import views_activities as activities
from . import views_teacher as teacher
from . import views_school as school
from . import views_workshops as workshops
from . import views_consent as consent

# Mesmos caminhos da API Node. Rotas ainda não portadas continuam no Node
# (veja docs/MIGRACAO_DJANGO_POWER_BI.md).
urlpatterns = [
    path('healthz', views.healthz),
    path('readyz', views.readyz),
    path('api/me/profile', views.my_profile),
    path('api/period', views.current_period),
    path('api/ranking', views.ranking),
    path('api/teacher/periods', views.teacher_periods),
    path('api/teacher/dashboard', views.teacher_dashboard),
    path('api/export.xlsx', views.teacher_export),
    path('api/workshop/context', workshops.workshop_context),
    path('api/workshop/team', workshops.workshop_team),
    path('api/workshop/join', workshops.workshop_join),
    path('api/workshop/ranking', workshops.workshop_ranking),
    path('api/workshop/activities/sessions/<str:session_id>/submit', activities.submit_workshop_session),
    path('api/workshop/activities/<str:activity_key>/sessions', activities.start_workshop_session),
    path('api/activity/sessions/start', activities.start_session),
    path('api/activity/sessions/<str:session_id>/step', activities.step_session),
    path('api/activity/sessions/<str:session_id>/submit', activities.submit_session),
    path('api/me/progress', activities.my_progress),
    path('api/me/transactions', activities.my_transactions),
    path('api/me/trail/initialize', activities.initialize_trail),
    path('api/me/trail/introduction/complete', activities.complete_introduction),
    path('api/me/trail/content/complete', activities.complete_content),
    path('api/actions/<str:action>', teacher.actions),
    path('api/teacher/test-mode', teacher.test_mode),
    path('api/teacher/test-mode/start', teacher.test_mode_start),
    path('api/teacher/test-mode/end', teacher.test_mode_end),
    path('api/teacher/test-mode/data', teacher.test_mode_data),
    path('api/teacher/test-mode/workshop/activities/sessions/<str:session_id>/submit', teacher.test_mode_workshop_submit),
    path('api/teacher/test-mode/workshop/activities/<str:activity_key>/sessions', teacher.test_mode_workshop_start),
    path('api/teacher/diagnostics', teacher.diagnostics),
    path('api/teacher/workshops', workshops.teacher_workshops),
    path('api/teacher/workshops/standalone', workshops.teacher_standalone_workshop),
    path('api/teacher/workshops/<str:event_id>/teams', workshops.teacher_workshop_teams),
    path('api/teacher/workshops/<str:event_id>/teams/<str:team_id>', workshops.teacher_workshop_team),
    path('api/teacher/workshops/<str:event_id>/ranking', workshops.teacher_workshop_ranking),
    path('api/teacher/workshops/<str:event_id>/dashboard', workshops.teacher_workshop_dashboard),
    path('api/admin/overview', views.admin_overview),
    path('api/admin/schools', views.admin_create_school),
    path('api/admin/schools/<str:school_id>', views.admin_update_school),
    path('api/admin/teachers', views.admin_assign_teacher),
    path('api/admin/teachers/<str:uid>', views.admin_revoke_teacher),
    path('api/admin/invites/<str:invite_id>', views.admin_delete_invite),
    path('api/admin/users/<str:uid>/school', views.admin_set_user_school),
    # Escola: turmas, ranking por temporada e painel dos alunos (dezembro/2026).
    path('api/schools/<str:school_id>/classes', school.school_classes),
    path('api/schools/<str:school_id>/classes/<str:class_id>', school.school_class),
    path('api/schools/<str:school_id>/seasons', school.school_seasons),
    path('api/schools/<str:school_id>/seasons/<str:season_id>', school.school_season),
    path('api/schools/<str:school_id>/seasons/<str:season_id>/status', school.school_season_status),
    path('api/schools/<str:school_id>/seasons/<str:season_id>/next', school.school_season_next),
    path('api/schools/<str:school_id>/seasons/<str:season_id>/ranking', school.school_season_ranking),
    path('api/schools/<str:school_id>/students', school.school_students),
    path('api/schools/<str:school_id>/analytics', school.school_analytics),
    path('api/me/consent', consent.my_consent),
    path('api/me/consent/revoke', consent.my_consent_revoke),
    path('api/me/school', school.my_school),
    path('api/me/school-ranking', school.my_school_ranking),
    path('api/me/access', school.my_access),
    path('api/admin/entitlements', school.admin_entitlements),
    path('api/admin/entitlements/<str:entitlement_id>/end', school.admin_end_entitlement),
]
