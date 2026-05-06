from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .models import Job, Candidate, Application, Notification
from .froms import ApplyForm

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required


# Job Listing
def jobs(request):
    jobs = Job.objects.all()
    return render(request, 'website/jobs.html', {'jobs': jobs})


def apply_job(request, job_id):
    job = Job.objects.get(id=job_id)

    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        skills = request.POST['skills']
        resume = request.FILES.get('resume')

        candidate = Candidate.objects.create(
            name=name,
            email=email,
            skills=skills,
            resume=resume
        )

        job_skills = set(job.required_skills.lower().split(","))
        cand_skills = set(skills.lower().split(","))

        match = job_skills.intersection(cand_skills)
        score = (len(match) * 100) // len(job_skills) if job_skills else 0

        Application.objects.create(
            job=job,   # ✅ important fix
            candidate=candidate,
            score=score
        )

        return redirect(f'/candidates/{job.id}/')

    return render(request, 'website/apply.html')

def candidates(request, job_id):
    apps = Application.objects.filter(job_id=job_id).order_by('-score')
    return render(request, 'website/candidates.html', {'apps': apps})


# Notifications
def notifications(request):
    notes = Notification.objects.all().order_by('-created_at')
    return render(request, 'website/notifications.html', {'notes': notes})


# Mark Read
def mark_read(request, id):
    note = Notification.objects.get(id=id)
    note.is_read = True
    note.save()
    return redirect('notifications')

# Add Job
@login_required(login_url='login')
def add_job(request):
    if request.method == 'POST':
        title = request.POST['title']
        skills = request.POST['skills']

        Job.objects.create(title=title, required_skills=skills)
        return redirect('jobs')

    return render(request, 'website/add_jobs.html')


# Edit Job
@login_required(login_url='login')
def edit_job(request, id):
    job = Job.objects.get(id=id)

    if request.method == 'POST':
        job.title = request.POST['title']
        job.required_skills = request.POST['skills']
        job.save()
        return redirect('jobs')

    return render(request, 'website/edit_job.html', {'job': job})


# Delete Job
@login_required(login_url='login')
def delete_job(request, id):
    job = Job.objects.get(id=id)
    job.delete()
    return redirect('jobs')






# ----------------------------------------------------------------


from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

# Login
def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('jobs')
        else:
            return render(request, 'jobs/login.html', {'error': 'Invalid credentials'})

    return render(request, 'website/login.html')


# Logout
def logout_view(request):
    logout(request)
    return redirect('login')
# ----------------------------------------------------------------