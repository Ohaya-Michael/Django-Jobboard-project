from django.contrib.auth import get_user_model
from django.db import models
from config import settings

User = get_user_model()

# Create your models here.
class Job(models.Model):

    FULL_TIME  = 'full-time'
    PART_TIME  = 'part-time'
    FREELANCE  = 'freelance'

    JOB_TYPES = [
        (FULL_TIME, 'Full Time'),
        (PART_TIME, 'Part Time'),
        (FREELANCE, 'Freelance'),
    ]

    title       = models.CharField(max_length=200)
    company     = models.CharField(max_length=200)
    location    = models.CharField(max_length=200)
    job_type    = models.CharField(max_length=20, choices=JOB_TYPES, default=FULL_TIME)
    description = models.TextField()
    salary      = models.PositiveIntegerField(null=True, blank=True)
    created_at  = models.DateTimeField(auto_now_add=True)
    saved_by = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name='saved_jobs',
        blank=True,
    )

    def __str__(self):
        return self.title + ' at ' + self.company
    


class JobApplication(models.Model):
    STATUS_CHOICES = [
        ('pending',  'Pending'),
        ('reviewed', 'Reviewed'),
        ('rejected', 'Rejected'),
        ('accepted', 'Accepted'),
    ]

    job         = models.ForeignKey('Job', on_delete=models.CASCADE, related_name='applications')
    user        = models.ForeignKey(User, on_delete=models.CASCADE, related_name='applications')
    full_name   = models.CharField(max_length=150)
    email       = models.EmailField()
    phone       = models.CharField(max_length=20)
    cv          = models.FileField(upload_to='cvs/')
    cover_letter= models.TextField()
    status      = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    applied_at  = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('job', 'user')  # one application per job per user

    def __str__(self):
        return f"{self.full_name} → {self.job.title}"