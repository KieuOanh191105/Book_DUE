"""
Admin configuration for jobs app
"""
from django.contrib import admin
from .models import Category, Job, Review, JobHistory


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'icon', 'description']
    search_fields = ['name', 'description']
    list_per_page = 20


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ['title', 'user', 'category', 'price', 'status', 'deadline', 'created_at']
    list_filter = ['status', 'category', 'created_at', 'deadline']
    search_fields = ['title', 'description', 'user__email', 'user__full_name']
    readonly_fields = ['created_at', 'updated_at']
    date_hierarchy = 'created_at'
    list_per_page = 20

    fieldsets = (
        ('Thông tin cơ bản', {
            'fields': ('user', 'title', 'description', 'status')
        }),
        ('Danh mục & Kỹ năng', {
            'fields': ('category', 'category_obj', 'skills')
        }),
        ('Thông tin giá & Thời hạn', {
            'fields': ('price', 'deadline')
        }),
        ('Thông tin liên hệ', {
            'fields': ('phone_number', 'facebook_link', 'zalo_number')
        }),
        ('Thời gian', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['job', 'reviewer', 'worker', 'rating', 'created_at']
    list_filter = ['rating', 'created_at']
    search_fields = ['job__title', 'comment', 'reviewer__email', 'worker__email']
    readonly_fields = ['created_at']
    date_hierarchy = 'created_at'
    list_per_page = 20


@admin.register(JobHistory)
class JobHistoryAdmin(admin.ModelAdmin):
    list_display = ['job', 'worker', 'status', 'completion_date']
    list_filter = ['status', 'completion_date']
    search_fields = ['job__title', 'worker__email']
    readonly_fields = ['completion_date']
    date_hierarchy = 'completion_date'
    list_per_page = 20
