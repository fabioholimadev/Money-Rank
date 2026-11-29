from django.urls import path

from . import views
from . import views_workshops as workshops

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
]
