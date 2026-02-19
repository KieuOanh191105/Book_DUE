# DUE Micro-Jobs Platform - Django Version

Sàn kết nối dịch vụ vi mô dành riêng cho sinh viên Đại học Kinh tế.

## Tính năng

- Đăng tin và tìm kiếm công việc vi mô
- Phân loại theo danh mục (IT, Photography, Design, Writing, etc.)
- Hệ thống đánh giá và uy tín
- Hồ sơ người dùng chi tiết
- Dashboard quản lý công việc
- Responsive design với Tailwind CSS

## Quick Start

### 1. Cài đặt
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

pip install -r requirements.txt
```

### 2. Migration
```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Tạo admin
```bash
python manage.py createsuperuser
```

### 4. Seed data
```bash
python seed_data.py
```

### 5. Chạy server
```bash
python manage.py runserver
```

Truy cập http://127.0.0.1:8000/

## Tài khoản test

- Username: `nguyenvana` | Password: `password123`
- Username: `tranthib` | Password: `password123`
- Username: `levanc` | Password: `password123`
- Username: `phamthid` | Password: `password123`

## Cấu trúc Project

```
due_microjobs/          # Django project settings
├── settings.py         # Configuration
└── urls.py            # Main URLs

jobs/                   # Jobs app
├── models.py          # Job, Category, Review models
├── views.py           # Views for jobs
├── urls.py            # URLs for jobs
└── templates/jobs/    # Job templates

users/                  # Users app
├── models.py          # UserProfile model
├── views.py           # Profile, dashboard views
└── templates/users/   # User templates

templates/
└── base.html          # Base template
```

## Tài liệu chi tiết

Xem [DJANGO_SETUP_GUIDE.md](DJANGO_SETUP_GUIDE.md) để biết thêm chi tiết.

## License

MIT
