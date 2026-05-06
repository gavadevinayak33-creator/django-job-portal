from django.db import models

# Create your models here.
from django.db import models

class Job(models.Model):
    title = models.CharField(max_length=100)
    required_skills = models.TextField()
    def __str__(self):
        return self.title

class Candidate(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    skills = models.TextField()
    resume = models.FileField(upload_to='resumes/')
    def __str__(self):
        return self.name

class Application(models.Model):
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    candidate = models.ForeignKey(Candidate, on_delete=models.CASCADE)
    score = models.FloatField()
    def __str__(self):
            return f"{self.candidate.name} - {self.job.title} ({self.score}%)"

class Notification(models.Model):
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):  
        return self.message[:50]  