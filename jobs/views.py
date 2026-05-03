from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required

from .models import Job, Application
from .forms import RegisterForm, JobForm, ApplicationForm


def home(request):
    return redirect('job_list')


def register(request):
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        login(request, user)
        return redirect('job_list')

    return render(request, 'jobs/register.html', {'form': form})


def login_view(request):
    form = AuthenticationForm(data=request.POST or None)
    if form.is_valid():
        login(request, form.get_user())
        return redirect('job_list')

    return render(request, 'jobs/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')


def job_list(request):
    jobs = Job.objects.all()
    return render(request, 'jobs/job_list.html', {'jobs': jobs})


def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk)
    return render(request, 'jobs/job_detail.html', {'job': job})


@login_required
def post_job(request):
    form = JobForm(request.POST or None)
    if form.is_valid():
        job = form.save(commit=False)
        job.posted_by = request.user
        job.save()
        return redirect('job_list')

    return render(request, 'jobs/post_job.html', {'form': form})


@login_required
def apply_job(request, pk):
    job = get_object_or_404(Job, pk=pk)
    form = ApplicationForm(request.POST or None, request.FILES or None)

    if form.is_valid():
        application = form.save(commit=False)
        application.job = job
        application.applicant = request.user
        application.save()
        return redirect('job_list')

    return render(request, 'jobs/apply.html', {'form': form, 'job': job})


@login_required
def recruiter_dashboard(request):
    jobs = Job.objects.filter(posted_by=request.user)
    return render(request, 'jobs/dashboard.html', {'jobs': jobs})


@login_required
def update_status(request, app_id, status):
    application = get_object_or_404(Application, id=app_id)

    if request.user != application.job.posted_by:
        return redirect('dashboard')

    if status in ['selected', 'rejected']:
        application.status = status
        application.save()

    return redirect('dashboard')

