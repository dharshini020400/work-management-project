from django.shortcuts import render,redirect, get_object_or_404

# Create your views here.
from rest_framework import viewsets
from .models import Project, Task, TeamMember
from .serializers import ProjectSerializer, TaskSerializer, TeamMemberSerializer


from rest_framework.permissions import IsAuthenticated
from rest_framework.permissions import IsAdminUser, IsAuthenticatedOrReadOnly

from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required



from django.http import JsonResponse
import json
#FOR LOGIN PAGE

from .models import Project, Task, TeamMember




def dashboard(request):
    return render (request, 'projects/dashboard.html')

def project(request):
    return render(request, 'projects/project.html')

def team(request):
    return render (request, 'projects/team.html')

def task(request):
    return render (request, 'projects/task.html')




# ===== AI BRAIN - START =====


def get_ai_data():
    tasks = Task.objects.all()
    todo = tasks.filter(status='todo').count()
    doing = tasks.filter(status='doing').count()
    done = tasks.filter(status='done').count()
    return tasks, todo, doing, done

def ai_chat(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        q = data.get('question','').lower()
        tasks, todo, doing, done = get_ai_data()

        # 1. Pending / Summary
        if 'pending' in q or 'balance' in q or 'micham' in q:
            reply = f"Total {tasks.count()} Task. {done} Done, {doing} Doing, {todo} To-Do la irukku da!"
        
        # 2. Yaaru Free?
        elif 'free' in q or 'yaaru' in q or 'free-a' in q:
            busy = []
            for t in tasks.filter(status__in=['todo','doing']):
                if t.assigned_to:
                    busy.append(t.assigned_to.name)
            all_members = list(TeamMember.objects.all().values_list('name', flat=True))
            free = [m for m in all_members if m not in busy]
            if free:
                reply = f"Free-a irukravanga: {', '.join(free)} da!"
            else:
                reply = "Ellarum busy da! Yaarum free illa."

        # 3. Specific member task
        elif 'mithra' in q or 'priya' in q or 'diya' in q or 'surya' in q:
            for name in ['mithra','priya','diya','surya','naveen','miya']:
                if name in q:
                    my_tasks = tasks.filter(assigned_to__name__icontains=name, status__in=['todo','doing'])
                    if my_tasks.exists():
                        reply = f"{name.title()} ku {my_tasks.count()} task irukku: " + ", ".join([t.title for t in my_tasks])
                    else:
                        reply = f"{name.title()} ku task-e illa da, free-a thaan irukkaru!"
                    break
            else:
                reply = "Yaaroda task venum nu sollu da!"
        
        # 4. Default
        else:
            reply = f"Hi da! Enakku {tasks.count()} task theriyum. 'Pending task ethana?' 'Yaar free?' nu kelu!"

        return JsonResponse({'reply': reply})
    return JsonResponse({'reply': 'Hi da!'})

def ai_summary(request):
    tasks, todo, doing, done = get_ai_data()
    # Busiest member
    from django.db.models import Count
    busy = tasks.filter(status__in=['todo','doing']).values('assigned_to__name').annotate(c=Count('id')).order_by('-c').first()
    busy_text = f"{busy['assigned_to__name']} thaan busiest ({busy['c']} tasks)" if busy else "Yaarum busy illa"
    summary = f"📊 TODAY SUMMARY: Total {tasks.count()} | Done {done} | Doing {doing} | To-Do {todo}. {busy_text}."
    return JsonResponse({'summary': summary})

# ===== AI BRAIN - END =====




    
def move_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    if request.method == 'POST':
        s = task.status.lower()
        if s =='todo':
            task.status = 'doing'
        elif s == 'doing':
            task.status = 'done'
        else:
            task.status = 'todo'
        task.save()
        print("MOVED :", task.title, "->", task.status )
    return redirect('projects/dashboard.html')

def login_page(request):
    if request.method == 'POST':
        username = request.POST.get['username']
        password = request.POST.get['password']
        user = authenticate(request,username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('projects/dashboard.html')
        else:
            return render(request, 'projects/login.html', {'error':'username / passwordwrong '})
    return render(request, 'projects/login.html')

def logout_page(request):
    logout(request)
    return redirect('projects/dashboard.html')
     
@login_required
def add_member(request):
    if not request.user.is_staff:
        return redirect('projects/dashboard.html')
    
    if request.method == 'POST':
        print("FROM DATA ARRIVED", request.POST)
        name = request.POST.get('name')
        role = request.POST.get('role')
        email = request.POST.get('email')
        project_id = request.POST.get('project') or request.POST.get('project_id')

       
        if name and project_id:
                project_obj = Project.objects.get(id=project_id)
                TeamMember.objects.create(name=name, role=role, email=email,project=project_obj)
                print("SAVE,", name)
        else: 
            print("DIDNT SAVE")
               
    return redirect('projects/dashboard.html')

# views.py - Kadasiya itha paste pannu

def add_task(request):
    if request.method == 'POST':
        
        # Form la irunthu data vaangrom
        project_id = request.POST.get('project')
        title = request.POST.get('title')
        assigned_to = request.POST.get('assigned_to')
        status = request.POST.get('status')

        # Project-a kandupidi
        project = Project.objects.get(id=project_id)

       
        # Task-a save pannu!
        Task.objects.create(
            title=title,
            project=project,
            assigned_to=assigned_to,
            status=status
        )

        # Thirumba antha Project page ku poi kaatu
        return redirect('projects/dashboard.html')  # Unga dashboard url name enna nu paaru
    


def delete_task(request):
    if not request.user.is_superuser:
        return redirect('projects/dashboard.html')
    
    if request.method == 'POST':
        task_id =request.POST.get('task_to_delete')
        if task_id:
            task = Task.objects.get(id=task_id)
            task.delete()
    return redirect('projects/dashboard.html')

def mark_completed(request, task_id):
    task=Task.objects.get(id=task_id)
    if request.method == 'POST':
        task.status = 'completed'
        task.save()
    return redirect('projects/completed_task')
    
        
def completed_task(request):
    completed = Task.objects.filter(status='completed')
    return render(request, 'projects/completed.html', {'completed_task':completed})
    
        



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
    
        
"""   def get_permissions(self):
        if self.action == 'create':
            A return [IsAdminUser()]
        return [IsAuthenticated()]
 """
 

 
 

  
  
  