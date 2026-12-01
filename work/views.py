from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login as auth_login,logout as auth_logout
from django.contrib.auth.decorators import login_required

from rest_framework import viewsets
from .models import Project, Task, TeamMember
from .serializers import ProjectSerializer, TaskSerializer, TeamMemberSerializer
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly

from django.contrib.auth.decorators import user_passes_test

from work.models import Project 


def login_page(request):
   
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:            
            auth_login(request, user)
            return redirect('dashboard')
        else:
            
            return render(request, 'login.html', {'error': 'Wrong Username or Password '})
    return render(request, 'login.html')
        
def logout_page(request):
    auth_logout(request)
    return redirect('login')


def dashboard(request):
    projects = Project.objects.all()
    members = TeamMember.objects.all()
    tasks = Task.objects.all()
    
    if request.method =='POST' and 'add_task' in request.POST:
        project_id = request.POST.get('project')
        title = request.POST.get('title')
        member_id = request.POST.get('member')
        
        Task.objects.create(
            project_id=project_id,
            title=title,
            assigned_to_id=member_id if member_id else None,            
        )
        return redirect('/')
    
    if request.method == 'POST' and 'delete_task' in request.POST:
        task_id = request.POST.get('task_to_delete')
        Task.objects.filter(id=task_id).delete()
        return redirect('/')
    
    
    
    return render(request, 'dashboard.html', {
        'projects': projects,
        'members': members,
        'tasks': tasks,
        'project_count': projects.count(),
        'member_count': members.count(),
        'task_count': tasks.count(),
    })
@login_required
def project_list(request):
    if request.method == 'POST':
        if not request.user.is_superuser:
            return redirect('/projects/')
            
        Project.objects.create(
            title=request.POST.get('title'),
            description=request.POST.get('description'),
            status=request.POST.get('status'),
            deadline=request.POST.get('deadline')
        )  
        return redirect('/projects/')
    projects = Project.objects.all()
    return render(request, 'projects.html', {'projects': projects})


def project_list(request):
     projects = Project.objects.all()
     return render(request, 'projects.html', {'projects': projects})


@login_required
def team_list(request):
    if request.method == 'POST':
            if not request.user.is_superuser:
                return redirect('team')
    
            TeamMember.objects.create(
                name=request.POST.get('username'),
                email=request.POST.get('email'),
                project_id=request.POST.get('project'),
                role=request.POST.get('role','Member')
               
            )
            return redirect('team')
        
    members = TeamMember.objects.all()
    projects = Project.objects.all()
    return render(request, 'team.html', {'members': members,
                                         'projects':projects})

def team_list(request):
    members = TeamMember.objects.all()
    projects = Project.objects.all()
    return render(request, 'team.html', {'members': members,
                                         'projects':projects})


@login_required
def task_list(request):
        projects = Project.objects.all()
        members = TeamMember.objects.all()
        tasks = Task.objects.all()
        
        if request.method =='POST' and 'add_task' in request.POST:
            project_id = request.POST.get('project')
            title = request.POST.get('title')
            member_id = request.POST.get('member')
            member_name =""
            if member_id:
                try:
                    member_name = TeamMember.objects.get(id=member_id).name
                except:
                    member_name = member_id
            
            Task.objects.create(
                project_id=project_id,
                title=title,
                assigned_to=member_name,            
            )
            return redirect('tasks')
        
        if request.method == 'POST' and 'delete_task' in request.POST:
            task_id = request.POST.get('task_to_delete')
            Task.objects.filter(id=task_id).delete()
            status_filter = request.GET.get('status')
            if status_filter:
                tasks = tasks.filter(status=status_filter)
            return redirect('tasks')
        return render (request, 'task.html',{'projects':projects,'members':members, 'tasks': tasks})
 
def task_list(request):
      tasks = Task.objects.all()
      return render (request, 'task.html', {'tasks': tasks})
  
    
def move_task(request, task_id):
    if request.method == 'POST':
        new_status = request.POST.get('status')
        Task.objects.filter(id=task_id).update(status=new_status)
    return redirect('tasks')

def completed_tasks(request):
    tasks = Task.objects.filter(status='Completed')
    return render(request, 'completed_tasks.html',{'tasks':tasks})




class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]
    
class TeamMemberViewSet(viewsets.ModelViewSet):
    queryset = TeamMember.objects.all()
    serializer_class = TeamMemberSerializer
    
        
