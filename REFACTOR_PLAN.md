# Django Project Refactor Plan
# Kế hoạch chuẩn hóa cấu trúc Django Project

## I. CẤU TRÚC THƯ MỤC MỚI (TARGET)

```
due_microjobs_project/              # Root directory
│
├── due_microjobs/                   # Django Project Configuration
│   ├── __init__.py
│   ├── settings.py                  # Cấu hình project
│   ├── urls.py                      # Main URLs
│   ├── wsgi.py
│   └── asgi.py
│
├── jobs/                            # App: Quản lý công việc
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   ├── views.py
│   ├── migrations/                  # Database migrations
│   └── templatetags/                # Custom template tags
│       ├── __init__.py
│       └── jobs_extras.py
│
├── users/                           # App: Quản lý người dùng
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── templates/                       # Django Templates
│   ├── base.html                    # Base template
│   ├── base/                        # Base components
│   │   ├── header.html              # Header component
│   │   ├── footer.html              # Footer component
│   │   └── nav.html                 # Navigation component
│   │
│   ├── jobs/                        # Job templates
│   │   ├── job_list.html
│   │   ├── job_detail.html
│   │   ├── job_form.html
│   │   ├── job_confirm_delete.html
│   │   └── partials/                # Job partials
│   │       ├── job_card.html
│   │       └── job_filters.html
│   │
│   ├── users/                       # User templates
│   │   ├── profile.html
│   │   ├── profile_edit.html
│   │   ├── dashboard.html
│   │   ├── register.html
│   │   ├── login.html
│   │   └── partials/                # User partials
│   │       ├── user_card.html
│   │       └── review_card.html
│   │
│   └── components/                  # Shared components
│       ├── messages.html            # Flash messages
│       ├── pagination.html          # Pagination
│       └── search_bar.html          # Search bar
│
├── static/                          # Static files
│   ├── css/
│   │   └── custom.css               # Custom CSS (nếu có)
│   │
│   ├── js/
│   │   ├── main.js                  # Main JavaScript
│   │   ├── search.js                # Search functionality
│   │   └── forms.js                 # Form handling
│   │
│   └── images/
│       ├── logo.png
│       └── placeholders/
│
├── media/                           # User uploaded files
│   └── avatars/
│
├── locale/                          # Translation files (optional)
│   └── vi/
│       └── LC_MESSAGES/
│
├── logs/                            # Application logs
│   └── django.log
│
├── tests/                           # Project-wide tests
│   ├── __init__.py
│   ├── test_views.py
│   └── test_models.py
│
├── docs/                            # Documentation
│   ├── api.md
│   └── database_schema.md
│
├── manage.py                        # Django management script
├── seed_data.py                     # Seed data script
├── requirements.txt                 # Python dependencies
├── requirements-dev.txt             # Dev dependencies
├── .env.example                     # Environment variables example
├── .gitignore                       # Git ignore rules
├── README.md                        # Project documentation
├── DJANGO_SETUP_GUIDE.md            # Setup guide
└── db.sqlite3                       # Database (development)
```

## II. DANH SÁCH CÁC BƯỚC REFACTOR (STEP-BY-STEP)

### PHẦN 1: DỌN DẸP ROOT DIRECTORY

#### Bước 1.1: Xóa các file HTML cũ ở root (Đã có template version)
```bash
# Các file cần XÓA:
- index.html        → Đã có templates/jobs/home.html
- jobs.html         → Đã có templates/jobs/job_list.html
- job_detail.html   → Đã có templates/jobs/job_detail.html
- post.html         → Đã có templates/jobs/job_form.html
- profile.html      → Đã có templates/users/profile.html

# Lệnh thực hiện:
cd "d:\2_HOC_KI\6_SEMESTER\3.Quan_Tri_Du_An\1.Code_Project - Copy"
del index.html jobs.html job_detail.html post.html profile.html
```

#### Bước 1.2: Di chuyển mock_data.js vào static/js/
```bash
# Tạo thư mục static/js nếu chưa có
mkdir -p static/js

# Di chuyển file
move mock_data.js static/js/mock_data.js
```

#### Bước 1.3: Di chuyển schema.sql vào docs/
```bash
# Tạo thư mục docs nếu chưa có
mkdir -p docs

# Di chuyển file
move schema.sql docs/database_schema.sql
```

### PHẦN 2: CHUẨN HÓA TEMPLATES

#### Bước 2.1: Tách base.html thành components

**Tạo templates/base/header.html:**
```html
{% load static %}
<nav class="bg-white shadow-lg sticky top-0 z-50">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex justify-between items-center h-16">
            <!-- Logo -->
            <div class="flex items-center space-x-2">
                <i class="fas fa-graduation-cap text-due-primary text-2xl"></i>
                <a href="{% url 'jobs:home' %}" class="text-due-primary font-bold text-xl hover:opacity-80">
                    DUE Micro-Jobs
                </a>
            </div>

            <!-- Desktop Menu -->
            <div class="hidden md:flex items-center space-x-8">
                {% include 'base/nav.html' %}
            </div>

            <!-- Mobile Menu Button -->
            <button class="md:hidden text-due-primary" onclick="toggleMobileMenu()">
                <i class="fas fa-bars text-2xl"></i>
            </button>
        </div>
    </div>

    <!-- Mobile Menu -->
    {% include 'base/mobile_nav.html' %}
</nav>
```

**Tạo templates/base/nav.html:**
```html
{% load static %}
<a href="{% url 'jobs:home' %}"
   class="text-gray-600 hover:text-due-secondary transition {% if request.resolver_match.url_name == 'home' %}text-due-primary font-medium{% endif %}">
    Trang chủ
</a>
<a href="{% url 'jobs:job_list' %}"
   class="text-gray-600 hover:text-due-secondary transition {% if request.resolver_match.url_name == 'job_list' %}text-due-primary font-medium{% endif %}">
    Tìm việc
</a>

{% if user.is_authenticated %}
    <a href="{% url 'users:dashboard' %}" class="text-gray-600 hover:text-due-secondary transition">
        Dashboard
    </a>
    <a href="{% url 'jobs:job_create' %}"
       class="bg-due-secondary text-white px-6 py-2 rounded-full font-medium hover:bg-orange-600 transition shadow-lg">
        <i class="fas fa-plus mr-2"></i>Đăng tin
    </a>

    <!-- User Dropdown -->
    <div class="relative group">
        <button class="flex items-center space-x-2 text-gray-700 hover:text-due-secondary">
            <i class="fas fa-user-circle text-2xl"></i>
            <span>{{ user.profile.full_name|truncatewords:2 }}</span>
        </button>
        <div class="absolute right-0 mt-2 w-48 bg-white rounded-lg shadow-lg py-2 hidden group-hover:block">
            <a href="{% url 'users:dashboard' %}" class="block px-4 py-2 text-gray-700 hover:bg-gray-100">
                <i class="fas fa-tachometer-alt mr-2"></i>Dashboard
            </a>
            <a href="{% url 'users:profile' user.id %}" class="block px-4 py-2 text-gray-700 hover:bg-gray-100">
                <i class="fas fa-user mr-2"></i>Hồ sơ
            </a>
            <a href="{% url 'users:profile_edit' %}" class="block px-4 py-2 text-gray-700 hover:bg-gray-100">
                <i class="fas fa-edit mr-2"></i>Chỉnh sửa
            </a>
            <hr class="my-2">
            <form method="post" action="{% url 'admin:logout' %}">
                {% csrf_token %}
                <button type="submit" class="w-full text-left px-4 py-2 text-red-600 hover:bg-gray-100">
                    <i class="fas fa-sign-out-alt mr-2"></i>Đăng xuất
                </button>
            </form>
        </div>
    </div>
{% else %}
    <a href="{% url 'users:register' %}"
       class="bg-due-primary text-white px-6 py-2 rounded-full font-medium hover:bg-blue-700 transition">
        <i class="fas fa-user-plus mr-2"></i>Đăng ký
    </a>
{% endif %}
```

**Tạo templates/base/footer.html:**
```html
<footer class="bg-gray-900 text-white py-12 px-4 mt-16">
    <div class="max-w-7xl mx-auto">
        <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
            <div>
                <div class="flex items-center space-x-2 mb-4">
                    <i class="fas fa-graduation-cap text-due-secondary text-2xl"></i>
                    <span class="font-bold text-xl">DUE Micro-Jobs</span>
                </div>
                <p class="text-gray-400">Sàn kết nối dịch vụ vi mô dành riêng cho sinh viên Đại học Kinh tế</p>
            </div>
            <div>
                <h3 class="font-semibold text-lg mb-4">Liên Kết Nhanh</h3>
                <ul class="space-y-2 text-gray-400">
                    <li><a href="{% url 'jobs:home' %}" class="hover:text-due-secondary transition">Trang chủ</a></li>
                    <li><a href="{% url 'jobs:job_list' %}" class="hover:text-due-secondary transition">Tìm việc</a></li>
                    <li><a href="{% url 'jobs:job_create' %}" class="hover:text-due-secondary transition">Đăng tin</a></li>
                </ul>
            </div>
            <div>
                <h3 class="font-semibold text-lg mb-4">Liên Hệ</h3>
                <ul class="space-y-2 text-gray-400">
                    <li><i class="fas fa-envelope mr-2"></i>support@due.edu.vn</li>
                    <li><i class="fas fa-phone mr-2"></i>090-xxx-xxxx</li>
                </ul>
            </div>
        </div>
        <div class="border-t border-gray-800 mt-10 pt-8 text-center text-gray-400">
            <p>&copy; 2025 DUE Micro-Jobs Platform. All rights reserved.</p>
        </div>
    </div>
</footer>
```

**Cập nhật templates/base.html:**
```html
{% load static %}
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}DUE Micro-Jobs{% endblock %}</title>

    <!-- External CSS -->
    <script src="https://cdn.tailwindcss.com"></script>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">

    <!-- Custom CSS -->
    {% load static %}
    <link rel="stylesheet" href="{% static 'css/custom.css' %}">

    <!-- Tailwind Config -->
    <script>
        tailwind.config = {
            theme: {
                extend: {
                    fontFamily: {
                        sans: ['Inter', 'sans-serif'],
                    },
                    colors: {
                        due: {
                            primary: '#005A9C',
                            secondary: '#F37021',
                            success: '#009639',
                            background: '#F3F4F6',
                        }
                    }
                }
            }
        }
    </script>

    {% block extra_css %}{% endblock %}
</head>
<body class="bg-due-background min-h-screen">
    <!-- Header -->
    {% include 'base/header.html' %}

    <!-- Messages -->
    {% include 'components/messages.html' %}

    <!-- Main Content -->
    <main>
        {% block content %}{% endblock %}
    </main>

    <!-- Footer -->
    {% include 'base/footer.html' %}

    <!-- Scripts -->
    <script src="{% static 'js/main.js' %}"></script>
    {% block extra_js %}{% endblock %}
</body>
</html>
```

### PHẦN 3: CHUẨN HÓA STATIC FILES

#### Bước 3.1: Tạo static/css/custom.css
```css
/* Custom CSS for DUE Micro-Jobs Platform */

/* Base Styles */
body {
    font-family: 'Inter', sans-serif;
}

/* Hero Gradient */
.gradient-hero {
    background: linear-gradient(135deg, #005A9C 0%, #004080 100%);
}

/* Card Hover Effect */
.card-hover {
    transition: all 0.3s ease;
}

.card-hover:hover {
    transform: translateY(-5px);
    box-shadow: 0 20px 40px rgba(0, 90, 156, 0.15);
}

/* Contact Card Gradient */
.contact-card {
    background: linear-gradient(135deg, #005A9C 0%, #004080 100%);
}

/* Button Pulse Animation */
.btn-pulse {
    animation: pulse 2s infinite;
}

@keyframes pulse {
    0%, 100% {
        box-shadow: 0 0 0 0 rgba(0, 150, 57, 0.4);
    }
    50% {
        box-shadow: 0 0 0 15px rgba(0, 150, 57, 0);
    }
}

/* Verified Badge Animation */
.verified-badge {
    animation: badge-pulse 2s infinite;
}

@keyframes badge-pulse {
    0%, 100% {
        transform: scale(1);
    }
    50% {
        transform: scale(1.05);
    }
}

/* Skill Tag Hover */
.skill-tag {
    transition: all 0.2s ease;
}

.skill-tag:hover {
    transform: scale(1.05);
}

/* Utility Classes */
.line-clamp-2 {
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
}

.line-clamp-3 {
    display: -webkit-box;
    -webkit-line-clamp: 3;
    -webkit-box-orient: vertical;
    overflow: hidden;
}

/* Form Styles */
.form-input {
    @apply w-full px-4 py-3 border-2 border-gray-300 rounded-xl focus:border-due-primary focus:outline-none transition;
}

.form-input-error {
    @apply border-red-500;
}

/* Loading Spinner */
.spinner {
    border: 3px solid #f3f3f3;
    border-top: 3px solid #005A9C;
    border-radius: 50%;
    width: 40px;
    height: 40px;
    animation: spin 1s linear infinite;
}

@keyframes spin {
    0% { transform: rotate(0deg); }
    100% { transform: rotate(360deg); }
}

/* Responsive Utilities */
@media (max-width: 768px) {
    .mobile-hide {
        display: none;
    }

    .mobile-full {
        width: 100%;
    }
}
```

#### Bước 3.2: Tạo static/js/main.js
```javascript
// Main JavaScript for DUE Micro-Jobs Platform

// Mobile Menu Toggle
function toggleMobileMenu() {
    const menu = document.getElementById('mobileMenu');
    menu.classList.toggle('hidden');
}

// Copy Link to Clipboard
function copyLink() {
    const link = window.location.href;
    navigator.clipboard.writeText(link).then(() => {
        alert('Đã sao chép liên kết!');
    }).catch(err => {
        console.error('Không thể sao chép:', err);
    });
}

// Format Currency (Vietnamese Dong)
function formatPrice(amount) {
    return new Intl.NumberFormat('vi-VN').format(amount) + ' VNĐ';
}

// Format Date (Vietnamese)
function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('vi-VN');
}

// Format DateTime (Vietnamese)
function formatDateTime(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('vi-VN', {
        year: 'numeric',
        month: '2-digit',
        day: '2-digit',
        hour: '2-digit',
        minute: '2-digit'
    });
}

// Debounce Function (for search)
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// Confirm Delete
function confirmDelete(message) {
    return confirm(message || 'Bạn có chắc chắn muốn xóa?');
}

// Initialize on DOM Ready
document.addEventListener('DOMContentLoaded', function() {
    // Initialize all tooltips if using any
    // Initialize modals if using any
    // Set up event listeners

    console.log('DUE Micro-Jobs Platform initialized');
});

// Export for use in other scripts
window.DUEMicroJobs = {
    toggleMobileMenu,
    copyLink,
    formatPrice,
    formatDate,
    formatDateTime,
    debounce,
    confirmDelete
};
```

### PHẦN 4: CẬP NHẬT SETTINGS.PY

**File: due_microjobs/settings.py**

```python
"""
Django settings for due_microjobs project.
"""

import os
from pathlib import Path

# Build paths inside the project
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY', 'django-insecure-change-in-production')

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = os.environ.get('DEBUG', 'True') == 'True'

ALLOWED_HOSTS = os.environ.get('ALLOWED_HOSTS', 'localhost,127.0.0.1').split(',')

# Application definition
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Local apps
    'jobs.apps.JobsConfig',
    'users.apps.UsersConfig',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'due_microjobs.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'django.template.context_processors.static',
            ],
        },
    },
]

WSGI_APPLICATION = 'due_microjobs.wsgi.application'

# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# Internationalization
LANGUAGE_CODE = 'vi-vn'
TIME_ZONE = 'Asia/Ho_Chi_Minh'
USE_I18N = True
USE_TZ = True

# Static files (CSS, JavaScript, Images)
STATIC_URL = 'static/'
STATICFILES_DIRS = [
    BASE_DIR / 'static',
]
STATIC_ROOT = BASE_DIR / 'staticfiles'

# Media files
MEDIA_URL = 'media/'
MEDIA_ROOT = BASE_DIR / 'media'

# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Login URLs
LOGIN_URL = 'users:login'
LOGIN_REDIRECT_URL = 'jobs:home'
LOGOUT_REDIRECT_URL = 'jobs:home'

# Messages
MESSAGE_STORAGE = 'django.contrib.messages.storage.session.SessionStorage'

# Logging
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'file': {
            'level': 'INFO',
            'class': 'logging.FileHandler',
            'filename': BASE_DIR / 'logs' / 'django.log',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['file'],
            'level': 'INFO',
            'propagate': True,
        },
    },
}
```

### PHẦN 5: CẬP NHẬT VIEWS.PY (VÍ DỤ)

**File: jobs/views.py**

```python
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Q, Avg
from django.core.paginator import Paginator
from django.contrib import messages

from .models import Job, Category, Review, JobHistory
from .forms import JobForm


def home(request):
    """
    Trang chủ - Hiển thị các job mới nhất
    """
    # Get featured jobs (latest 6 open jobs)
    featured_jobs = Job.objects.filter(
        status='open'
    ).select_related('user', 'user__profile', 'category_obj').order_by('-created_at')[:6]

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
    jobs_queryset = Job.objects.filter(
        status='open'
    ).select_related('user', 'user__profile', 'category_obj')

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
            avg_rating=Avg('user__profile__reputation_score')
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
    job = get_object_or_404(
        Job.objects.select_related('user', 'user__profile', 'category_obj'),
        id=job_id
    )
    poster = job.user

    # Get reviews for this job
    reviews = Review.objects.filter(
        job=job
    ).select_related('reviewer__profile', 'worker__profile')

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
```

## III. CHECKLIST KIỂM TRA CUỐI CÙNG

### 1. Root Directory
- [ ] Không còn file HTML nào ở root
- [ ] Chỉ còn file: manage.py, seed_data.py, requirements.txt, README.md
- [ ] Không còn file JS, CSS trực tiếp ở root
- [ ] Schema.sql đã được di chuyển vào docs/

### 2. Templates
- [ ] Tất cả templates nằm trong templates/
- [ ] Có base.html với include components
- [ ] Mỗi app có thư mục riêng (jobs/, users/)
- [ ] Có partials/ cho reusable components
- [ ] Tất cả templates extend từ base.html

### 3. Static Files
- [ ] static/css/ chứa file CSS
- [ ] static/js/ chứa file JavaScript
- [ ] static/images/ chứa hình ảnh
- [ ] Không còn file CSS/JS ở root
- [ ] settings.py cấu hình đúng STATICFILES_DIRS

### 4. Apps Structure
- [ ] jobs/ có đầy đủ: models.py, views.py, urls.py, forms.py, admin.py
- [ ] users/ có đầy đủ: models.py, views.py, urls.py, forms.py, admin.py
- [ ] Mỗi app có templatetags/ nếu cần

### 5. Settings & Configuration
- [ ] TEMPLATES_DIR pointing đúng
- [ ] STATICFILES_DIRS pointing đúng
- [ ] MEDIA_ROOT và MEDIA_URL cấu hình đúng
- [ ] INSTALLED_APPS bao gồm jobs và users
- [ ] ALLOWED_HOSTS cấu hình đúng

### 6. Testing
- [ ] Chạy: python manage.py check (không có lỗi)
- [ ] Chạy: python manage.py runserver (server khởi động bình thường)
- [ ] Truy cập http://127.0.0.1:8000/ (home page hiển thị)
- [ ] Truy cập http://127.0.0.1:8000/jobs/ (job list page hiển thị)
- [ ] Truy cập http://127.0.0.1:8000/admin/ (admin page hoạt động)

### 7. Code Quality
- [ ] Không còn hardcode URL (đã dùng {% url %})
- [ ] Không còn hardcode static files (đã dùng {% static %})
- [ ] Tất cả views có docstrings
- [ ] Models có verbose_name tiếng Việt

## IV. LỆNH THỰC HIỆN TỔNG HỢP

```bash
# 1. Kích hoạt virtual environment
venv\Scripts\activate

# 2. Di chuyển vào thư mục project
cd "d:\2_HOC_KI\6_SEMESTER\3.Quan_Tri_Du_An\1.Code_Project - Copy"

# 3. Xóa các file HTML cũ ở root
del index.html jobs.html job_detail.html post.html profile.html

# 4. Tạo cấu trúc thư mục
mkdir -p static\css static\js static\images
mkdir -p static\images\placeholders
mkdir -p templates\base templates\components
mkdir -p templates\jobs\partials
mkdir -p templates\users\partials
mkdir -p docs logs tests

# 5. Di chuyển files
move schema.sql docs\database_schema.sql
move mock_data.js static\js\mock_data.js

# 6. Kiểm tra Django
python manage.py check

# 7. Chạy migration (nếu cần)
python manage.py makemigrations
python manage.py migrate

# 8. Tạo superuser (nếu chưa có)
python manage.py createsuperuser

# 9. Seed data
python seed_data.py

# 10. Chạy server
python manage.py runserver
```

## V. FILE CẦN TẠO THÊM

### .gitignore
```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
venv/
env/
ENV/

# Django
*.log
db.sqlite3
db.sqlite3-journal
/media
/staticfiles
/static

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Environment
.env
.env.local
```

### .env.example
```
DJANGO_SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=sqlite:///db.sqlite3
```

### requirements-dev.txt
```
-r requirements.txt

# Development tools
django-debug-toolbar>=4.0
django-extensions>=3.2
flake8>=6.0
black>=23.0
ipython>=8.0
```

---

**Sau khi hoàn thành tất cả các bước, project của bạn sẽ có cấu trúc chuẩn Django, dễ maintain và mở rộng!**
