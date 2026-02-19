"""
Views for Campus Micro-Job Platform
"""
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Q, Avg, Count
from django.core.paginator import Paginator
from django.utils import timezone
from django.contrib import messages

from .models import Job, Category, Review, JobHistory
from .forms import JobForm, ReviewForm


def home(request):
    """
    Trang chủ - Hiển thị các job mới nhất
    """
    # Get featured jobs (latest 6 open jobs)
    featured_jobs = Job.objects.filter(
        status='open'
    ).select_related('user').order_by('-created_at')[:6]

    # Get all categories
    categories = Category.objects.all()

    context = {
        'featured_jobs': featured_jobs,
        'categories': categories,
        'page_title': 'Trang chủ',
    }
    return render(request, 'jobs/home.html', context)


def job_list(request):
    """
    Danh sách công việc với bộ lọc và tìm kiếm
    """
    jobs_queryset = Job.objects.filter(status='open').select_related('user', 'category_obj')

    # Search functionality
    search_query = request.GET.get('search', '')
    if search_query:
        jobs_queryset = jobs_queryset.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(category__icontains=search_query) |
            Q(skills__icontains=search_query)
        )

    # Category filter
    category_ids = request.GET.getlist('category')
    if category_ids:
        jobs_queryset = jobs_queryset.filter(category_obj__id__in=category_ids)

    # Price filter
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    if min_price:
        jobs_queryset = jobs_queryset.filter(price__gte=min_price)
    if max_price:
        jobs_queryset = jobs_queryset.filter(price__lte=max_price)

    # Sorting
    sort_by = request.GET.get('sort', 'newest')
    if sort_by == 'price_low':
        jobs_queryset = jobs_queryset.order_by('price')
    elif sort_by == 'price_high':
        jobs_queryset = jobs_queryset.order_by('-price')
    elif sort_by == 'reputation':
        jobs_queryset = jobs_queryset.annotate(
            avg_rating=Avg('user__received_reviews__rating')
        ).order_by('-avg_rating')
    else:  # newest
        jobs_queryset = jobs_queryset.order_by('-created_at')

    # Pagination
    paginator = Paginator(jobs_queryset, 12)  # 12 jobs per page
    page_number = request.GET.get('page', 1)
    jobs = paginator.get_page(page_number)

    # Get all categories for filter sidebar
    categories = Category.objects.all()

    context = {
        'jobs': jobs,
        'categories': categories,
        'search_query': search_query,
        'selected_categories': category_ids,
        'min_price': min_price,
        'max_price': max_price,
        'sort_by': sort_by,
        'page_title': 'Tìm việc làm',
    }
    return render(request, 'jobs/job_list.html', context)


def job_detail(request, job_id):
    """
    Chi tiết công việc
    """
    job = get_object_or_404(Job, id=job_id)
    poster = job.user

    # Get reviews for this job
    reviews = Review.objects.filter(job=job).select_related('reviewer', 'worker')

    # Get related jobs (same category, excluding current job)
    related_jobs = Job.objects.filter(
        category=job.category,
        status='open'
    ).exclude(id=job_id)[:4]

    context = {
        'job': job,
        'poster': poster,
        'reviews': reviews,
        'related_jobs': related_jobs,
        'page_title': job.title,
    }
    return render(request, 'jobs/job_detail.html', context)


@login_required
def job_create(request):
    """
    Đăng tin công việc mới
    """
    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.user = request.user
            job.status = 'open'
            job.save()
            messages.success(request, 'Đăng tin thành công!')
            return redirect('jobs:job_detail', job_id=job.id)
    else:
        form = JobForm()

    categories = Category.objects.all()

    context = {
        'form': form,
        'categories': categories,
        'page_title': 'Đăng tin mới',
    }
    return render(request, 'jobs/job_form.html', context)


@login_required
def job_update(request, job_id):
    """
    Cập nhật công việc
    """
    job = get_object_or_404(Job, id=job_id)

    # Check if user is the owner
    if job.user != request.user:
        messages.error(request, 'Bạn không có quyền chỉnh sửa công việc này!')
        return redirect('jobs:job_detail', job_id=job.id)

    if request.method == 'POST':
        form = JobForm(request.POST, instance=job)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cập nhật thành công!')
            return redirect('jobs:job_detail', job_id=job.id)
    else:
        form = JobForm(instance=job)

    categories = Category.objects.all()

    context = {
        'form': form,
        'job': job,
        'categories': categories,
        'page_title': 'Cập nhật công việc',
    }
    return render(request, 'jobs/job_form.html', context)


@login_required
def job_delete(request, job_id):
    """
    Xóa công việc
    """
    job = get_object_or_404(Job, id=job_id)

    # Check if user is the owner
    if job.user != request.user:
        messages.error(request, 'Bạn không có quyền xóa công việc này!')
        return redirect('jobs:job_detail', job_id=job.id)

    if request.method == 'POST':
        job.delete()
        messages.success(request, 'Đã xóa công việc!')
        return redirect('jobs:job_list')

    context = {
        'job': job,
        'page_title': 'Xóa công việc',
    }
    return render(request, 'jobs/job_confirm_delete.html', context)


@login_required
def add_review(request, job_id):
    """
    Thêm đánh giá cho công việc
    """
    job = get_object_or_404(Job, id=job_id)

    # Check if job is completed
    if job.status != 'completed':
        messages.error(request, 'Chỉ có thể đánh giá công việc đã hoàn thành!')
        return redirect('jobs:job_detail', job_id=job.id)

    # Check if user is the reviewer (job poster)
    if job.user != request.user:
        messages.error(request, 'Chỉ người đăng tin mới có thể đánh giá!')
        return redirect('jobs:job_detail', job_id=job.id)

    # Check if already reviewed
    existing_review = Review.objects.filter(job=job, reviewer=request.user).first()
    if existing_review:
        messages.error(request, 'Bạn đã đánh giá công việc này rồi!')
        return redirect('jobs:job_detail', job_id=job.id)

    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.job = job
            review.reviewer = request.user

            # Get worker from job history
            job_history = JobHistory.objects.filter(job=job, status='completed').first()
            if job_history:
                review.worker = job_history.worker
            else:
                messages.error(request, 'Không tìm thấy thông tin người làm việc!')
                return redirect('jobs:job_detail', job_id=job.id)

            review.save()
            messages.success(request, 'Đánh giá thành công!')
            return redirect('jobs:job_detail', job_id=job.id)
    else:
        form = ReviewForm()

    context = {
        'form': form,
        'job': job,
        'page_title': 'Đánh giá công việc',
    }
    return render(request, 'jobs/review_form.html', context)
