from django.urls import path

from . import views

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
    path('api/admin/overview', views.admin_overview),
    path('api/admin/schools', views.admin_create_school),
    path('api/admin/schools/<str:school_id>', views.admin_update_school),
    path('api/admin/teachers', views.admin_assign_teacher),
    path('api/admin/teachers/<str:uid>', views.admin_revoke_teacher),
    path('api/admin/invites/<str:invite_id>', views.admin_delete_invite),
    path('api/admin/users/<str:uid>/school', views.admin_set_user_school),
]
