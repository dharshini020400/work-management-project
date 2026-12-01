from django.db import models
#from django.contrib.auth.models import User

# Create your models here.
class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    deadline = models.DateField()
    status=models.CharField(default=0)
    
    def __str__(self):
        return self.title
    
    
class Task(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='tasks')
    title = models.CharField(max_length=200)
    status = models.CharField(max_length=200)
    assigned_to = models.CharField(max_length=100, blank=True, null=True)
    def __str__(self):
            return self.title
    
class TeamMember(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='team_members', null=True, blank=True)
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=50)
    email = models.EmailField(blank=True)
    
    
    def __str__(self):
        return f"{self.name}  ({self.role})"
    