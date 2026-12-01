from rest_framework import serializers
from .models import Project, Task, TeamMember
from .models import TeamMember




class TaskSerializer(serializers.ModelSerializer):
    project_title = serializers.CharField(source='project.title', read_only=True)
    class Meta:
        model = Task
        fields = ['id', 'title', 'status', 'project', 'project_title']

class ProjectSerializer(serializers.ModelSerializer):
    tasks = TaskSerializer(many=True, read_only=True)
    class Meta:
        model = Project
        fields = '__all__'
        
class TeamMemberSerializer(serializers.ModelSerializer):
    class Meta:
        model =TeamMember
        fields = '__all__'