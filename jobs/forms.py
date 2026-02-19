"""
Forms for jobs app
"""
from django import forms
from .models import Job, Review


class JobForm(forms.ModelForm):
    """Form for creating and editing jobs"""

    class Meta:
        model = Job
        fields = [
            'title', 'description', 'category_obj', 'price',
            'deadline', 'phone_number', 'facebook_link',
            'zalo_number', 'skills'
        ]
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-xl focus:border-due-primary focus:outline-none transition',
                'placeholder': 'Ví dụ: Cần tìm người chụp ảnh sự kiện'
            }),
            'description': forms.Textarea(attrs={
                'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-xl focus:border-due-primary focus:outline-none transition resize-none',
                'rows': 5,
                'placeholder': 'Mô tả chi tiết về công việc, yêu cầu, thời gian, địa điểm...'
            }),
            'category_obj': forms.Select(attrs={
                'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-xl focus:border-due-primary focus:outline-none transition'
            }),
            'price': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-xl focus:border-due-primary focus:outline-none transition',
                'min': '1000',
                'placeholder': 'Nhập mức lương'
            }),
            'deadline': forms.DateInput(attrs={
                'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-xl focus:border-due-primary focus:outline-none transition',
                'type': 'date'
            }),
            'phone_number': forms.TextInput(attrs={
                'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-xl focus:border-due-primary focus:outline-none transition',
                'placeholder': 'Nhập số điện thoại của bạn'
            }),
            'facebook_link': forms.URLInput(attrs={
                'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-xl focus:border-due-primary focus:outline-none transition',
                'placeholder': 'https://facebook.com/your-profile'
            }),
            'zalo_number': forms.TextInput(attrs={
                'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-xl focus:border-due-primary focus:outline-none transition',
                'placeholder': 'Nhập số Zalo của bạn'
            }),
            'skills': forms.TextInput(attrs={
                'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-xl focus:border-due-primary focus:outline-none transition',
                'placeholder': 'Photoshop, Excel, Design'
            }),
        }
        labels = {
            'title': 'Tiêu đề công việc',
            'description': 'Mô tả chi tiết',
            'category_obj': 'Danh mục',
            'price': 'Mức lương (VNĐ)',
            'deadline': 'Hạn chót',
            'phone_number': 'Số điện thoại',
            'facebook_link': 'Link Facebook',
            'zalo_number': 'Số Zalo',
            'skills': 'Kỹ năng yêu cầu',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['category_obj'].empty_label = '-- Chọn danh mục --'
        self.fields['category_obj'].label_from_instance = lambda obj: obj.name


class ReviewForm(forms.ModelForm):
    """Form for creating reviews"""

    class Meta:
        model = Review
        fields = ['rating', 'comment']
        widgets = {
            'rating': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-xl focus:border-due-primary focus:outline-none transition',
                'min': '1',
                'max': '5'
            }),
            'comment': forms.Textarea(attrs={
                'class': 'w-full px-4 py-3 border-2 border-gray-300 rounded-xl focus:border-due-primary focus:outline-none transition resize-none',
                'rows': 4,
                'placeholder': 'Chia sẻ trải nghiệm của bạn...'
            }),
        }
        labels = {
            'rating': 'Đánh giá (1-5 sao)',
            'comment': 'Nhận xét',
        }
