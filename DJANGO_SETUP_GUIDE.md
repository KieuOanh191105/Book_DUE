# Django Micro-Job Platform - Hướng Dẫn Cài Đặt

## Cấu trúc thư mục Project

```
due_microjobs/                # Project configuration
├── __init__.py
├── asgi.py
├── settings.py              # Cấu hình project
├── urls.py                  # URLs chính của project
├── wsgi.py

jobs/                        # App quản lý công việc
├── __init__.py
├── admin.py                 # Admin configuration
├── apps.py
├── forms.py                 # Forms cho jobs
├── models.py                # Models: Job, Category, Review, JobHistory
├── templatetags/            # Custom template tags
│   ├── __init__.py
│   └── jobs_extras.py       # Custom filters: format_price, format_date, etc.
├── tests.py
├── urls.py                  # URLs cho jobs app
└── views.py                 # Views: home, job_list, job_detail, etc.

users/                       # App quản lý người dùng
├── __init__.py
├── admin.py
├── apps.py
├── forms.py                 # Forms: UserRegistrationForm, UserProfileForm
├── models.py                # Models: UserProfile (extends User)
├── urls.py                  # URLs cho users app
└── views.py                 # Views: profile, register, dashboard

templates/                   # Templates directory
├── base.html                # Base template with header/footer
├── jobs/                    # Job templates
│   ├── home.html            # Trang chủ
│   ├── job_detail.html      # Chi tiết công việc
│   ├── job_form.html        # Form đăng/cập nhật job
│   └── job_list.html        # Danh sách công việc
└── users/                   # User templates
    ├── dashboard.html       # Dashboard người dùng
    └── profile.html         # Hồ sơ người dùng

static/                      # Static files (CSS, JS, images)
media/                       # User uploaded files
db.sqlite3                   # Database (SQLite)
manage.py                    # Django management script
seed_data.py                 # Script tạo dữ liệu mẫu
requirements.txt             # Python dependencies
```

## Bước 1: Cài đặt Python và Virtual Environment

### Windows
```bash
# Kiểm tra Python (cần Python 3.9+)
python --version

# Tạo virtual environment
python -m venv venv

# Kích hoạt virtual environment
venv\Scripts\activate

# Hoặc trên PowerShell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
venv\Scripts\Activate.ps1
```

### Linux/Mac
```bash
# Kiểm tra Python
python3 --version

# Tạo virtual environment
python3 -m venv venv

# Kích hoạt virtual environment
source venv/bin/activate
```

## Bước 2: Cài đặt Django

```bash
# Cài Django
pip install django

# Hoặc cài từ requirements.txt
pip install -r requirements.txt
```

### Tạo file `requirements.txt`:
```
Django>=5.0,<6.0
Pillow>=10.0
```

## Bước 3: Chạy Migration

```bash
# Tạo migration files từ models
python manage.py makemigrations

# Áp dụng migrations vào database
python manage.py migrate
```

**Lưu ý**: Sau lần đầu tiên, khi sửa models.py:
- Chỉ cần chạy: `python manage.py makemigrations`
- Sau đó: `python manage.py migrate`

## Bước 4: Tạo Superuser (Admin)

```bash
python manage.py createsuperuser
```

Nhập thông tin:
- Username: admin
- Email: admin@due.edu.vn
- Password: (nhập password)
- Password (again): (nhập lại password)

## Bước 5: Tạo Dữ liệu Mẫu (Seed Data)

```bash
python seed_data.py
```

Script này sẽ tạo:
- 8 danh mục (Categories)
- 4 người dùng (Users) với mật khẩu: `password123`
- 8 công việc (Jobs)
- 5 đánh giá (Reviews)
- 4 lịch sử công việc (Job History)

### Tài khoản test:
```
Username: nguyenvana    Password: password123
Username: tranthib      Password: password123
Username: levanc        Password: password123
Username: phamthid      Password: password123
```

## Bước 6: Chạy Development Server

```bash
# Chạy server
python manage.py runserver

# Hoặc chọn port khác
python manage.py runserver 8001
```

Truy cập:
- **Website**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/

## Bước 7: Truy Cập Admin Panel

1. Đăng nhập tại http://127.0.0.1:8000/admin/
2. Bạn sẽ thấy các mục:
   - Users & Groups (Authentication)
   - Categories (Danh mục)
   - Jobs (Công việc)
   - Reviews (Đánh giá)
   - Job History (Lịch sử công việc)
   - User Profiles (Hồ sơ người dùng)

## URLs Chính

| URL | Mô tả |
|-----|-------|
| `/` | Trang chủ |
| `/jobs/` | Danh sách công việc |
| `/jobs/1/` | Chi tiết công việc ID=1 |
| `/jobs/new/` | Đăng tin mới (cần đăng nhập) |
| `/users/dashboard/` | Dashboard (cần đăng nhập) |
| `/users/profile/1/` | Hồ sơ người dùng ID=1 |
| `/users/register/` | Đăng ký tài khoản |
| `/admin/` | Admin Panel |

## Các Lệnh Django Quan Trọng

```bash
# Tạo migration
python manage.py makemigrations

# Áp dụng migration
python manage.py migrate

# Tạo superuser
python manage.py createsuperuser

# Chạy server
python manage.py runserver

# Chạy shell Django
python manage.py shell

# Thu thập static files
python manage.py collectstatic

# Tạo app mới
python manage.py startapp app_name

# Kiểm tra lỗi
python manage.py check
```

## Xử Lý Lỗi Thường Gặp

### 1. Lỗi "ModuleNotFoundError: No module named 'django'"
```bash
# Đảm bảo đang ở trong virtual environment
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

# Sau đó cài lại Django
pip install django
```

### 2. Lỗi "You have unapplied migrations"
```bash
python manage.py migrate
```

### 3. Lỗi "Relation does not exist" (Database lỗi)
```bash
# Xóa database cũ và tạo lại
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser
python seed_data.py
```

### 4. Port 8000 đã được sử dụng
```bash
# Dùng port khác
python manage.py runserver 8001
```

## Custom Template Tags

Project sử dụng các custom template tags trong `jobs/templatetags/jobs_extras.py`:

```django
{% load jobs_extras %}

{{ price|format_price }}           # Format tiền tệ: 500000 -> 500.000 VNĐ
{{ date|format_date }}             # Format ngày: 2025-01-20 -> 20/01/2025

{% get_status_color status %}      # Trả về class CSS cho trạng thái
{% get_status_text status %}       # Trả về text tiếng Việt

{{ skills|get_skills_list }}       # Chuyển string "a,b,c" thành list ['a', 'b', 'c']
{% get_star_rating rating %}       # Render stars HTML (★)
```

## Mở rộng Project

### Thêm Model mới
```python
# Trong jobs/models.py
class NewModel(models.Model):
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Tên model'
        verbose_name_plural = 'Tên models (số nhiều)'

    def __str__(self):
        return self.name
```

### Thêm View mới
```python
# Trong jobs/views.py
def new_view(request):
    context = {'key': 'value'}
    return render(request, 'jobs/new_template.html', context)
```

### Thêm URL mới
```python
# Trong jobs/urls.py
urlpatterns = [
    # ...
    path('new-url/', views.new_view, name='new_view'),
]
```

## Security Checklist (Trước khi deployment)

- [ ] Thay `SECRET_KEY` trong `settings.py`
- [ ] Set `DEBUG = False` trong production
- [ ] Cấu hình `ALLOWED_HOSTS` đúng domain
- [ ] Sử dụng database PostgreSQL (thay vì SQLite)
- [ ] Cấu hình static files serving
- [ ] Enable HTTPS
- [ ] Cấu hình email backend
- [ ] Setup backup database

## Tài liệu tham khảo

- [Django Documentation](https://docs.djangoproject.com/)
- [Django Girls Tutorial](https://tutorial.djangogirls.org/)
- [Mozilla Django Tutorial](https://developer.mozilla.org/en-US/docs/Learn/Server-side/Django)

## Hỗ trợ

Nếu gặp vấn đề:
1. Kiểm tra logs ở terminal
2. Xem traceback lỗi
3. Check Django documentation
4. Google search lỗi

---
**Chúc bạn phát triển project thành công!**
