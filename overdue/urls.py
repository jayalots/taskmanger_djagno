from django.urls import path
from . import views

urlpatterns = [
    path('check-overdue/', views.check_overdue_tasks, name='check_overdue'),
    path('overdue-tasks/', views.get_overdue_tasks, name='overdue_tasks'),
    path('can-update-status/', views.can_update_status, name='can_update_status'),
    # path('task/<int:task_id>/status/', views.get_task_status, name='task_status'),
]