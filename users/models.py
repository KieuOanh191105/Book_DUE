"""
Extended User model using Django's built-in User model
"""
from django.db import models
from django.contrib.auth.models import User
from django.db.models import Avg


class UserProfile(models.Model):
    """Extended profile for User model"""

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile', verbose_name='Người dùng')

    # Additional Information
    full_name = models.CharField(max_length=255, verbose_name='Họ và tên')
    phone_number = models.CharField(max_length=20, verbose_name='Số điện thoại')
    facebook_link = models.URLField(max_length=500, verbose_name='Link Facebook')
    zalo_number = models.CharField(max_length=20, verbose_name='Số Zalo')
    student_id = models.CharField(max_length=50, blank=True, verbose_name='Mã sinh viên')

    # Profile Details
    avatar = models.URLField(max_length=500, blank=True, verbose_name='URL Avatar',
                             help_text='URL đến ảnh đại diện')
    bio = models.TextField(blank=True, verbose_name='Giới thiệu bản thân')

    # Verification
    is_verified = models.BooleanField(default=False, verbose_name='Đã xác thực',
                                      help_text='Sinh viên đã xác thực')

    # Reputation (computed from reviews)
    reputation_score = models.FloatField(default=0.0, verbose_name='Điểm uy tín')
    total_reviews = models.IntegerField(default=0, verbose_name='Tổng số đánh giá')

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Ngày tạo')

    class Meta:
        verbose_name = 'Hồ sơ người dùng'
        verbose_name_plural = 'Hồ sơ người dùng'

    def __str__(self):
        return self.full_name

    def update_reputation(self):
        """Update reputation score from reviews"""
        from jobs.models import Review

        reviews = Review.objects.filter(worker=self.user)
        self.total_reviews = reviews.count()

        if reviews.exists():
            avg_rating = reviews.aggregate(Avg('rating'))['rating__avg']
            self.reputation_score = round(avg_rating, 1)
        else:
            self.reputation_score = 0.0

        self.save()

    @property
    def email(self):
        """Get email from user"""
        return self.user.email


# Signal to create/update UserProfile when User is created/updated
from django.db.models.signals import post_save
from django.dispatch import receiver


@receiver(post_save, sender=User)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    """Create or update UserProfile when User is saved"""
    if created:
        # Create default profile for new user
        UserProfile.objects.create(
            user=instance,
            full_name=instance.get_full_name() or instance.username,
            email=instance.email,
            phone_number='',
            facebook_link='',
            zalo_number='',
        )
    else:
        # Ensure profile exists
        if not hasattr(instance, 'profile'):
            UserProfile.objects.create(
                user=instance,
                full_name=instance.get_full_name() or instance.username,
                email=instance.email,
                phone_number='',
                facebook_link='',
                zalo_number='',
            )
