from django.contrib import admin
from .models import Job, JobApplication

@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display  = ['title', 'company', 'location', 'job_type', 'created_at']
    list_filter   = ['job_type', 'location']
    search_fields = ['title', 'company']


@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display  = ['full_name', 'email', 'phone', 'job', 'status', 'applied_at']
    list_filter   = ['status', 'applied_at']
    search_fields = ['full_name', 'email', 'phone']