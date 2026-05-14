from django.urls import path
from . import views

urlpatterns = [
    path("", views.job_list, name="job-list"),
    path("<int:job_id>/", views.job_detail, name="job-detail"),
    path("<int:job_id>/save/", views.saved_job, name="save-job"),
    path("saved/", views.saved_jobs, name="saved-jobs"),
    path('jobs/<int:pk>/apply/', views.apply_job_view, name='apply-job'),
    path('jobs/apply/success/',  views.application_success, name='application-success'),

]