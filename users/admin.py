"""
Admin configuration for users app
"""
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from .models import UserProfile


# Inline profile admin
class UserProfileInline(admin.StackedInline):
    model = UserProfile
    can_delete = False
    verbose_name_plural = 'Hồ sơ'
    fields = ['full_name', 'phone_number', 'facebook_link', 'zalo_number',
              'student_id', 'avatar', 'bio', 'is_verified',
              'reputation_score', 'total_reviews']
    readonly_fields = ['reputation_score', 'total_reviews']


# Extend User admin
class UserAdmin(BaseUserAdmin):
    inlines = [UserProfileInline]
    list_display = ['username', 'email', 'first_name', 'last_name', 'is_staff', 'get_reputation']
    list_filter = BaseUserAdmin.list_filter + ('profile__is_verified',)

    def get_reputation(self, obj):
        """Get reputation score from profile"""
        if hasattr(obj, 'profile'):
            return obj.profile.reputation_score
        return 0.0
    get_reputation.short_description = 'Điểm uy tín'


# Re-register User admin
admin.site.unregister(User)
admin.site.register(User, UserAdmin)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'full_name', 'email', 'phone_number', 'is_verified',
                    'reputation_score', 'total_reviews', 'created_at']
    list_filter = ['is_verified', 'created_at']
    search_fields = ['full_name', 'user__email', 'phone_number', 'student_id']
    readonly_fields = ['created_at', 'reputation_score', 'total_reviews']
    date_hierarchy = 'created_at'
    list_per_page = 20
