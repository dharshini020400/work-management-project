from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from .views import ProjectViewSet, TaskViewSet, TeamMemberViewSet, project_list


router = DefaultRouter()
router.register(r'projects', ProjectViewSet)
router.register(r'tasks', TaskViewSet)
router.register(r'team-members', TeamMemberViewSet)


urlpatterns = [
    path('api/', include(router.urls)),
    path('admin/', admin.site.urls),
    path('', views.login_page, name='login'),
    path('logout/', views.logout_page, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('projects/', views.project_list, name='project_list'),
    path('team/', views.team_list, name='team'),
    path('tasks/', views.task_list, name='tasks'),
    path('tasks/move/<int:task_id>/', views.move_task, name='move_task'),
    path('completed-tasks/', views.completed_tasks, name='completed_tasks'),
    
    
    
]