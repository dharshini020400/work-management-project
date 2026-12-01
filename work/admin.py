#from django.contrib import admin

# Register your models here.


from django.contrib import admin

# Register your models here.
from .models import Project,Task, TeamMember

admin.site.register(Project)
admin.site.register(Task)
admin.site.register(TeamMember)