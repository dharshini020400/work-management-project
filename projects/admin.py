from django.contrib import admin
from.models import Project, Task, TeamMember

# Register your models here.
#from.models import Project
admin.site.register(Project)
admin.site.register(Task)
admin.site.register(TeamMember)


