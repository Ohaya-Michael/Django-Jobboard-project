from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import CreateView, TemplateView
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from .models import Job, JobApplication
from .forms import JobApplicationForm


@login_required
def saved_jobs(request):
    jobs = request.user.saved_jobs.all()
    return render(request, 'jobs/saved.html', {'jobs': jobs})


@login_required
def saved_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    if request.user in job.saved_by.all():
        job.saved_by.remove(request.user) # already saved, so unsave it
    else:
        job.saved_by.add(request.user) # not saved, so save it

    return redirect('job-detail', job_id=job_id)


@login_required
def job_list(request):
    jobs = Job.objects.all().order_by('-created_at')
    query = request.GET.get('q', '')
    job_type = request.GET.get('job_type', '')

    if query:
        jobs = jobs.filter(
            title__icontains=query 
        ) | jobs.filter(
            company__icontains=query
        ) | jobs.filter(
            location__icontains=query
        )

    if job_type:
        jobs = jobs.filter(job_type=job_type)

    return render(request, "jobs/list.html", {
        "jobs": jobs,
        'query': query,
        'job_type': job_type,
        })


@login_required
def job_detail(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    return render(request, "jobs/detail.html", {"job": job})


# class ApplyJobView(LoginRequiredMixin, CreateView):
#     model         = JobApplication
#     form_class    = JobApplicationForm
#     template_name = 'jobs/apply.html'

#     def dispatch(self, request, *args, **kwargs):
#         self.job = get_object_or_404(Job, pk=kwargs['pk'])
#         # redirect if already applied
#         if request.user.is_authenticated:
#             if JobApplication.objects.filter(job=self.job, user=request.user).exists():
#                 return redirect('application-success')
#         return super().dispatch(request, *args, **kwargs)

#     def get_context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs)
#         context['job'] = self.job
#         return context

#     def form_valid(self, form):
#         form.instance.job  = self.job
#         form.instance.user = self.request.user
#         return super().form_valid(form)

#     def get_success_url(self):
#         return reverse_lazy('application-success')


# class ApplicationSuccessView(LoginRequiredMixin, TemplateView):
#     template_name = 'jobs/application_success.html'


@login_required
def apply_job_view(request, pk):
    job = get_object_or_404(Job, pk=pk)

    # redirect if already applied
    if JobApplication.objects.filter(job=job, user=request.user).exists():
        return redirect('application-success')

    if request.method == 'POST':
        form = JobApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            application = form.save(commit=False)
            application.job  = job
            application.user = request.user
            application.save()
            return redirect('application-success')
    else:
        form = JobApplicationForm()

    return render(request, 'jobs/apply.html', {'form': form, 'job': job})


@login_required
def application_success(request):
    return render(request, 'jobs/application_success.html')

