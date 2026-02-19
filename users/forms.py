"""
Forms for users app
"""
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import UserProfile


class UserRegistrationForm(UserCreationForm):
    """Form for user registration"""

    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-xl focus:border-due-primary focus:outline-none transition',
            'placeholder': 'email@due.edu.vn'
        })
    )
    full_name = forms.CharField(
        max_length=255,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-xl focus:border-due-primary focus:outline-none transition',
            'placeholder': 'Nguyễn Văn A'
        })
    )
    phone_number = forms.CharField(
        max_length=20,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-xl focus:border-due-primary focus:outline-none transition',
            'placeholder': '0901234567'
        })
    )
    facebook_link = forms.URLField(
        required=True,
        widget=forms.URLInput(attrs={
            'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-xl focus:border-due-primary focus:outline-none transition',
            'placeholder': 'https://facebook.com/your-profile'
        })
    )
    zalo_number = forms.CharField(
        max_length=20,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-xl focus:border-due-primary focus:outline-none transition',
            'placeholder': '0901234567'
        })
    )
    student_id = forms.CharField(
        max_length=50,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-xl focus:border-due-primary focus:outline-none transition',
            'placeholder': 'SV001'
        })
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-xl focus:border-due-primary focus:outline-none transition',
                'placeholder': 'Tên đăng nhập'
            }),
            'password1': forms.PasswordInput(attrs={
                'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-xl focus:border-due-primary focus:outline-none transition',
                'placeholder': 'Mật khẩu'
            }),
            'password2': forms.PasswordInput(attrs={
                'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-xl focus:border-due-primary focus:outline-none transition',
                'placeholder': 'Xác nhận mật khẩu'
            }),
        }

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']

        if commit:
            user.save()
            # Create user profile
            UserProfile.objects.create(
                user=user,
                full_name=self.cleaned_data['full_name'],
                phone_number=self.cleaned_data['phone_number'],
                facebook_link=self.cleaned_data['facebook_link'],
                zalo_number=self.cleaned_data['zalo_number'],
                student_id=self.cleaned_data.get('student_id', ''),
            )

        return user


class UserProfileForm(forms.ModelForm):
    """Form for editing user profile"""

    class Meta:
        model = UserProfile
        fields = ['full_name', 'phone_number', 'facebook_link', 'zalo_number',
                  'student_id', 'avatar', 'bio']
        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-xl focus:border-due-primary focus:outline-none transition'
            }),
            'phone_number': forms.TextInput(attrs={
                'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-xl focus:border-due-primary focus:outline-none transition'
            }),
            'facebook_link': forms.URLInput(attrs={
                'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-xl focus:border-due-primary focus:outline-none transition'
            }),
            'zalo_number': forms.TextInput(attrs={
                'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-xl focus:border-due-primary focus:outline-none transition'
            }),
            'student_id': forms.TextInput(attrs={
                'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-xl focus:border-due-primary focus:outline-none transition'
            }),
            'avatar': forms.URLInput(attrs={
                'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-xl focus:border-due-primary focus:outline-none transition',
                'placeholder': 'https://example.com/avatar.jpg'
            }),
            'bio': forms.Textarea(attrs={
                'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-xl focus:border-due-primary focus:outline-none transition resize-none',
                'rows': 4
            }),
        }
        labels = {
            'full_name': 'Họ và tên',
            'phone_number': 'Số điện thoại',
            'facebook_link': 'Link Facebook',
            'zalo_number': 'Số Zalo',
            'student_id': 'Mã sinh viên',
            'avatar': 'URL Avatar',
            'bio': 'Giới thiệu bản thân',
        }
