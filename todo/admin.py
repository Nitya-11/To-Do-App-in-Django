from django.contrib import admin
from .models import Task


class TaskAdmin(admin.ModelAdmin):
    list_display = ('task','is_complected','updated_at')
    search_field = ('task',)

# Register your models here.
admin.site.register(Task,TaskAdmin)