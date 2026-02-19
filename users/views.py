"""
Views for users app
"""
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib import messages
from django.db.models import Avg

from jobs.models import Job, Review, JobHistory
from .forms import UserRegistrationForm, UserProfileForm


def user_profile(request, user_id):
    """
    Xem hồ sơ người dùng
    """
    from django.contrib.auth.models import User
    user = get_object_or_404(User, id=user_id)
    profile = user.profile

    # Get user's posted jobs
    posted_jobs = Job.objects.filter(user=user, status='open')[:6]

    # Get user's completed jobs
    completed_jobs = JobHistory.objects.filter(
        worker=user,
        status='completed'
    ).select_related('job')

    # Get reviews received by this user
    reviews = Review.objects.filter(
        worker=user
    ).select_related('reviewer', 'job').order_by('-created_at')[:10]

    # Get unique skills from user's jobs
    all_skills = []
    for job in Job.objects.filter(user=user):
        all_skills.extend(job.get_skills_list())
    unique_skills = list(set(all_skills))[:10]

    context = {
        'profile_user': user,
        'profile': profile,
        'posted_jobs': posted_jobs,
        'completed_jobs': completed_jobs,
        'reviews': reviews,
        'skills': unique_skills,
        'page_title': f'Hồ sơ - {profile.full_name}',
    }
    return render(request, 'users/profile.html', context)


@login_required
def profile_edit(request):
    """
    Chỉnh sửa hồ sơ cá nhân
    """
    profile = request.user.profile

    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cập nhật hồ sơ thành công!')
            return redirect('users:profile', user_id=request.user.id)
    else:
        form = UserProfileForm(instance=profile)

    context = {
        'form': form,
        'page_title': 'Chỉnh sửa hồ sơ',
    }
    return render(request, 'users/profile_edit.html', context)


def register(request):
    """
    Đăng ký tài khoản mới
    """
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Đăng ký thành công! Chào mừng bạn đến với DUE Micro-Jobs!')
            return redirect('jobs:home')
    else:
        form = UserRegistrationForm()

    context = {
        'form': form,
        'page_title': 'Đăng ký',
    }
    return render(request, 'users/register.html', context)


@login_required
def dashboard(request):
    """
    Dashboard của người dùng
    """
    user = request.user
    profile = user.profile

    # User's posted jobs
    posted_jobs = Job.objects.filter(user=user).order_by('-created_at')

    # User's job history
    job_history = JobHistory.objects.filter(
        worker=user
    ).select_related('job').order_by('-completion_date')

    # Reviews received
    reviews_received = Review.objects.filter(worker=user).order_by('-created_at')[:5]

    # Reviews given
    reviews_given = Review.objects.filter(reviewer=user).order_by('-created_at')[:5]

    context = {
        'profile': profile,
        'posted_jobs': posted_jobs,
        'job_history': job_history,
        'reviews_received': reviews_received,
        'reviews_given': reviews_given,
        'page_title': 'Dashboard',
    }
    return render(request, 'users/dashboard.html', context)
