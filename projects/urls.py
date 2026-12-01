from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProjectViewSet, TaskViewSet, TeamMemberViewSet, dashboard


from .views import TeamMemberViewSet  #, login_page, logout_page
from. import views

router = DefaultRouter()
router.register(r'projects', ProjectViewSet)
router.register(r'tasks', TaskViewSet)
router.register(r'team-members', TeamMemberViewSet)

urlpatterns = [
   
    path('login/', views.login_page, name='login'),
     path('', views.dashboard, name ='dashboard'),
     path('project/', views.project, name='project'),
     path('team/', views.team, name='team'),
     path('task/', views.task, name='task'),
     
     
     
   # path('logout/', logout_page, name='logout'),
    path('api/', include(router.urls)),
    path('move-task/<int:task_id>/', views.move_task, name='move_task'),
    path('add_member/', views.add_member,name='add_member'),
    path('add_task/', views.add_task, name='add_task'),
    path('delete_task/', views.delete_task, name='delete_task'),
    path('completed/', views.completed_task, name='completed_task'),
    path('tasks/<int:task_id>/complete',  views.mark_completed, name='mark_completed'),
    path('ai_chat/', views.ai_chat, name='ai_chat'),
    path('ai_summary/', views.ai_summary, name='ai_summary'),
   
]