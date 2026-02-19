"""
Models for Campus Micro-Job Platform
"""
from django.db import models
from django.contrib.auth import get_user_model
from django.core.validators import MinValueValidator
from django.utils import timezone

User = get_user_model()


class Category(models.Model):
    """Category model for job classifications"""
    name = models.CharField(max_length=100, unique=True, verbose_name='Tên danh mục')
    description = models.TextField(blank=True, verbose_name='Mô tả')
    icon = models.CharField(max_length=50, blank=True, verbose_name='Icon class')

    class Meta:
        verbose_name = 'Danh mục'
        verbose_name_plural = 'Danh mục'
        ordering = ['name']

    def __str__(self):
        return self.name


class Job(models.Model):
    """Job model for micro-jobs"""
    STATUS_CHOICES = [
        ('open', 'Đang tìm'),
        ('in_progress', 'Đang làm'),
        ('closed', 'Đã đóng'),
        ('completed', 'Hoàn thành'),
    ]

    # Basic Information
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posted_jobs', verbose_name='Người đăng')
    title = models.CharField(max_length=255, verbose_name='Tiêu đề')
    description = models.TextField(verbose_name='Mô tả chi tiết')

    # Category
    category = models.CharField(max_length=100, verbose_name='Danh mục')
    category_obj = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True,
                                     related_name='jobs', verbose_name='Danh mục (FK)')

    # Pricing and Deadline
    price = models.DecimalField(
        max_digits=12,
        decimal_places=0,
        validators=[MinValueValidator(1000)],
        verbose_name='Mức lương (VNĐ)'
    )
    deadline = models.DateField(verbose_name='Hạn chót')

    # Contact Information
    phone_number = models.CharField(max_length=20, verbose_name='Số điện thoại')
    facebook_link = models.URLField(max_length=500, verbose_name='Link Facebook')
    zalo_number = models.CharField(max_length=20, verbose_name='Số Zalo')

    # Skills
    skills = models.CharField(max_length=500, blank=True, verbose_name='Kỹ năng',
                              help_text='Comma-separated skills: "Photoshop, Excel, Design"')

    # Status
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='open',
        verbose_name='Trạng thái'
    )

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Ngày đăng')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Cập nhật lần cuối')

    class Meta:
        verbose_name = 'Công việc'
        verbose_name_plural = 'Công việc'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['status', '-created_at']),
            models.Index(fields=['category']),
            models.Index(fields=['deadline']),
        ]

    def __str__(self):
        return self.title

    def get_skills_list(self):
        """Return skills as a list"""
        if self.skills:
            return [skill.strip() for skill in self.skills.split(',') if skill.strip()]
        return []

    def is_open(self):
        """Check if job is still open"""
        return self.status == 'open' and self.deadline >= timezone.now().date()


class Review(models.Model):
    """Review model for job completion feedback"""
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='reviews', verbose_name='Công việc')
    reviewer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='given_reviews',
                                 verbose_name='Người đánh giá')
    worker = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_reviews',
                               verbose_name='Người được đánh giá')

    rating = models.IntegerField(
        validators=[MinValueValidator(1)],
        verbose_name='Đánh giá (1-5 sao)',
        help_text='Rating from 1 to 5'
    )
    comment = models.TextField(blank=True, verbose_name='Nhận xét')

    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Ngày đánh giá')

    class Meta:
        verbose_name = 'Đánh giá'
        verbose_name_plural = 'Đánh giá'
        ordering = ['-created_at']
        unique_together = ['job', 'reviewer']  # One review per job per reviewer

    def __str__(self):
        return f'{self.reviewer} -> {self.worker}: {self.rating}/5'


class JobHistory(models.Model):
    """Job history to track completed jobs"""
    STATUS_CHOICES = [
        ('completed', 'Hoàn thành'),
        ('cancelled', 'Hủy bỏ'),
    ]

    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='history', verbose_name='Công việc')
    worker = models.ForeignKey(User, on_delete=models.CASCADE, related_name='job_history',
                              verbose_name='Người làm việc')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, verbose_name='Trạng thái')
    completion_date = models.DateTimeField(auto_now_add=True, verbose_name='Ngày hoàn thành')

    class Meta:
        verbose_name = 'Lịch sử công việc'
        verbose_name_plural = 'Lịch sử công việc'
        ordering = ['-completion_date']

    def __str__(self):
        return f'{self.job.title} - {self.status}'
