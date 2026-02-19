"""
Seed Data Script for DUE Micro-Jobs Platform
Run this script after migrations to populate the database with sample data
"""
import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'due_microjobs.settings')
django.setup()

from django.contrib.auth.models import User
from jobs.models import Category, Job, Review, JobHistory
from users.models import UserProfile
from datetime import datetime, timedelta


def create_categories():
    """Create sample categories"""
    categories_data = [
        {
            'name': 'IT Services',
            'description': 'Lập trình, sửa máy tính, cài đặt phần mềm',
            'icon': 'fa-laptop'
        },
        {
            'name': 'Photography',
            'description': 'Chụp ảnh, chỉnh sửa ảnh, video',
            'icon': 'fa-camera'
        },
        {
            'name': 'Design',
            'description': 'Thiết kế đồ họa, poster, banner',
            'icon': 'fa-palette'
        },
        {
            'name': 'Writing',
            'description': 'Viết bài, soạn thảo, biên tập',
            'icon': 'fa-pen'
        },
        {
            'name': 'Marketing',
            'description': 'Quảng cáo, social media, content',
            'icon': 'fa-bullhorn'
        },
        {
            'name': 'Tutoring',
            'description': 'Gia sư, dạy kèm, hướng dẫn',
            'icon': 'fa-chalkboard-teacher'
        },
        {
            'name': 'Running Errands',
            'description': 'Chạy vặt, giao hàng, làm việc nhà',
            'icon': 'fa-running'
        },
        {
            'name': 'Translation',
            'description': 'Dịch thuật, phiên dịch',
            'icon': 'fa-language'
        }
    ]

    categories = []
    for cat_data in categories_data:
        category, created = Category.objects.get_or_create(
            name=cat_data['name'],
            defaults={
                'description': cat_data['description'],
                'icon': cat_data['icon']
            }
        )
        categories.append(category)
        print(f"{'Created' if created else 'Exists'} category: {category.name}")

    return categories


def create_users():
    """Create sample users"""
    users_data = [
        {
            'username': 'nguyenvana',
            'email': 'nguyenvana@due.edu.vn',
            'password': 'password123',
            'full_name': 'Nguyễn Văn A',
            'phone_number': '0901234567',
            'facebook_link': 'https://facebook.com/nguyenvana',
            'zalo_number': '0901234567',
            'student_id': 'SV001',
            'avatar': 'https://ui-avatars.com/api/?name=Nguyen+Van+A&background=005A9C&color=fff&size=200',
            'bio': 'Sinh viên năm 3 chuyên ngành Quản Trị, kinh nghiệm 2 năm làm việc tự do',
            'is_verified': True,
            'reputation_score': 4.8,
            'total_reviews': 12
        },
        {
            'username': 'tranthib',
            'email': 'tranthib@due.edu.vn',
            'password': 'password123',
            'full_name': 'Trần Thị B',
            'phone_number': '0912345678',
            'facebook_link': 'https://facebook.com/tranthib',
            'zalo_number': '0912345678',
            'student_id': 'SV002',
            'avatar': 'https://ui-avatars.com/api/?name=Tran+Thi+B&background=F37021&color=fff&size=200',
            'bio': 'Sinh viên CNTT, chuyên về sửa chữa và cài đặt phần mềm',
            'is_verified': True,
            'reputation_score': 4.5,
            'total_reviews': 8
        },
        {
            'username': 'levanc',
            'email': 'levanc@due.edu.vn',
            'password': 'password123',
            'full_name': 'Lê Văn C',
            'phone_number': '0923456789',
            'facebook_link': 'https://facebook.com/levanc',
            'zalo_number': '0923456789',
            'student_id': 'SV003',
            'avatar': 'https://ui-avatars.com/api/?name=Le+Van+C&background=009639&color=fff&size=200',
            'bio': 'Designer tự do, đam mê sáng tạo và nghệ thuật',
            'is_verified': False,
            'reputation_score': 4.2,
            'total_reviews': 5
        },
        {
            'username': 'phamthid',
            'email': 'phamthid@due.edu.vn',
            'password': 'password123',
            'full_name': 'Phạm Thị D',
            'phone_number': '0934567890',
            'facebook_link': 'https://facebook.com/phamthid',
            'zalo_number': '0934567890',
            'student_id': 'SV004',
            'avatar': 'https://ui-avatars.com/api/?name=Pham+Thi+D&background=005A9C&color=fff&size=200',
            'bio': 'Sinh viên năm 4, chuyên gia về social media marketing',
            'is_verified': True,
            'reputation_score': 4.9,
            'total_reviews': 15
        }
    ]

    users = []
    for user_data in users_data:
        # Extract profile data
        profile_data = {
            'full_name': user_data.pop('full_name'),
            'phone_number': user_data.pop('phone_number'),
            'facebook_link': user_data.pop('facebook_link'),
            'zalo_number': user_data.pop('zalo_number'),
            'student_id': user_data.pop('student_id'),
            'avatar': user_data.pop('avatar'),
            'bio': user_data.pop('bio'),
            'is_verified': user_data.pop('is_verified'),
            'reputation_score': user_data.pop('reputation_score'),
            'total_reviews': user_data.pop('total_reviews')
        }

        # Create or get user
        user, created = User.objects.get_or_create(
            username=user_data['username'],
            defaults=user_data
        )

        # Set password if created
        if created:
            user.set_password(user_data['password'])
            user.email = user_data['email']
            user.save()
            print(f"Created user: {user.username}")

        # Create or update profile
        profile, profile_created = UserProfile.objects.get_or_create(
            user=user,
            defaults=profile_data
        )
        if not profile_created:
            # Update existing profile
            for key, value in profile_data.items():
                setattr(profile, key, value)
            profile.save()
            print(f"Updated profile for: {user.username}")
        else:
            print(f"Created profile for: {user.username}")

        users.append(user)

    return users


def create_jobs(users, categories):
    """Create sample jobs"""
    jobs_data = [
        {
            'user': users[0],
            'title': 'Chụp ảnh sự kiện',
            'description': 'Cần tìm người chụp ảnh cho sự kiện sinh viên, có kinh nghiệm chụp ảnh sự kiện là lợi thế. Sự kiện diễn ra tại trường, cần khoảng 100 bức ảnh chất lượng cao.',
            'category_obj': categories[1],  # Photography
            'category': 'Photography',
            'price': 500000,
            'deadline': (datetime.now() + timedelta(days=5)).date(),
            'phone_number': '0901234567',
            'facebook_link': 'https://facebook.com/nguyenvana',
            'zalo_number': '0901234567',
            'skills': 'Photography, Photoshop, Lightroom',
            'status': 'open'
        },
        {
            'user': users[1],
            'title': 'Sửa máy tính xách tay',
            'description': 'Sửa lỗi máy tính, cài lại windows, nâng cấp phần cứng. Đảm bảo dữ liệu an toàn. Máy bị lỗi màn hình xanh và chạy chậm.',
            'category_obj': categories[0],  # IT Services
            'category': 'IT Services',
            'price': 300000,
            'deadline': (datetime.now() + timedelta(days=3)).date(),
            'phone_number': '0912345678',
            'facebook_link': 'https://facebook.com/tranthib',
            'zalo_number': '0912345678',
            'skills': 'Windows, Hardware, Troubleshooting',
            'status': 'open'
        },
        {
            'user': users[2],
            'title': 'Design poster sự kiện',
            'description': 'Thiết kế poster cho sự kiện văn nghệ, sáng tạo, màu sắc tươi sáng. Kích thước A3, cần file gốc và ảnh JPG chất lượng cao.',
            'category_obj': categories[2],  # Design
            'category': 'Design',
            'price': 400000,
            'deadline': (datetime.now() + timedelta(days=4)).date(),
            'phone_number': '0923456789',
            'facebook_link': 'https://facebook.com/levanc',
            'zalo_number': '0923456789',
            'skills': 'Photoshop, Illustrator, Creative',
            'status': 'open'
        },
        {
            'user': users[3],
            'title': 'Viết bài quảng cáo Facebook',
            'description': 'Viết 10 bài content marketing cho fanpage, ngắn gọn, hấp dẫn, thu hút tương tác. Chủ đề về các khóa học online.',
            'category_obj': categories[3],  # Writing
            'category': 'Writing',
            'price': 250000,
            'deadline': (datetime.now() + timedelta(days=7)).date(),
            'phone_number': '0934567890',
            'facebook_link': 'https://facebook.com/phamthid',
            'zalo_number': '0934567890',
            'skills': 'Copywriting, Facebook, Marketing',
            'status': 'open'
        },
        {
            'user': users[1],
            'title': 'Cài đặt Office 365',
            'description': 'Cài đặt và hướng dẫn sử dụng Office 365 cho sinh viên. Cần cài cho 2 máy tính và hướng dẫn các tính năng cơ bản.',
            'category_obj': categories[0],  # IT Services
            'category': 'IT Services',
            'price': 150000,
            'deadline': (datetime.now() + timedelta(days=2)).date(),
            'phone_number': '0912345678',
            'facebook_link': 'https://facebook.com/tranthib',
            'zalo_number': '0912345678',
            'skills': 'Office, Installation, Teaching',
            'status': 'open'
        },
        {
            'user': users[2],
            'title': 'Chỉnh sửa ảnh thẻ',
            'description': 'Chỉnh sửa 50 ảnh thẻ, làm sáng, xóa mụn, chỉnh màu sắc. Cần giao file trong vòng 2 ngày.',
            'category_obj': categories[1],  # Photography
            'category': 'Photography',
            'price': 200000,
            'deadline': (datetime.now() + timedelta(days=2)).date(),
            'phone_number': '0923456789',
            'facebook_link': 'https://facebook.com/levanc',
            'zalo_number': '0923456789',
            'skills': 'Photoshop, Photo Editing, Retouching',
            'status': 'in_progress'
        },
        {
            'user': users[3],
            'title': 'Quản lý Fanpage Facebook',
            'description': 'Quản lý và đăng bài cho fanpage trong 1 tuần, tối ưu tương tác và tăng follower. Cần đăng 2 bài/ngày.',
            'category_obj': categories[4],  # Marketing
            'category': 'Marketing',
            'price': 800000,
            'deadline': (datetime.now() + timedelta(days=10)).date(),
            'phone_number': '0934567890',
            'facebook_link': 'https://facebook.com/phamthid',
            'zalo_number': '0934567890',
            'skills': 'Social Media, Facebook, Content Strategy',
            'status': 'open'
        },
        {
            'user': users[0],
            'title': 'Gia sư Tiếng Anh',
            'description': 'Gia sư Tiếng Anh cho sinh viên năm nhất, tập trung vào ngữ pháp và giao tiếp cơ bản. 2 buổi/tuần, 90 phút/buổi.',
            'category_obj': categories[5],  # Tutoring
            'category': 'Tutoring',
            'price': 600000,
            'deadline': (datetime.now() + timedelta(days=15)).date(),
            'phone_number': '0901234567',
            'facebook_link': 'https://facebook.com/nguyenvana',
            'zalo_number': '0901234567',
            'skills': 'English, Teaching, Communication',
            'status': 'open'
        }
    ]

    jobs = []
    for job_data in jobs_data:
        job, created = Job.objects.get_or_create(
            title=job_data['title'],
            user=job_data['user'],
            defaults=job_data
        )
        jobs.append(job)
        print(f"{'Created' if created else 'Exists'} job: {job.title}")

    return jobs


def create_reviews(users, jobs):
    """Create sample reviews"""
    reviews_data = [
        {
            'job': jobs[0],
            'reviewer': users[1],
            'worker': users[2],
            'rating': 5,
            'comment': 'Chụp ảnh rất đẹp, giao ảnh nhanh, giá cả hợp lý. Rất hài lòng!'
        },
        {
            'job': jobs[1],
            'reviewer': users[0],
            'worker': users[1],
            'rating': 4,
            'comment': 'Sửa máy tính nhanh nhưng hơi đắt chút. Nhưng vẫn đáng tiền.'
        },
        {
            'job': jobs[2],
            'reviewer': users[3],
            'worker': users[2],
            'rating': 5,
            'comment': 'Thiết kế poster cực đẹp, sáng tạo, đúng ý mình. Sẽ ủng hộ lần sau!'
        },
        {
            'job': jobs[3],
            'reviewer': users[1],
            'worker': users[3],
            'rating': 5,
            'comment': 'Content viết rất hay, tương tác cao. Rất chuyên nghiệp!'
        },
        {
            'job': jobs[4],
            'reviewer': users[2],
            'worker': users[1],
            'rating': 5,
            'comment': 'Hướng dẫn cài đặt rất nhiệt tình, dễ hiểu. Rất cảm ơn!'
        }
    ]

    for review_data in reviews_data:
        review, created = Review.objects.get_or_create(
            job=review_data['job'],
            reviewer=review_data['reviewer'],
            defaults={
                'worker': review_data['worker'],
                'rating': review_data['rating'],
                'comment': review_data['comment']
            }
        )
        print(f"{'Created' if created else 'Exists'} review for job: {review.job.title}")


def create_job_history(users, jobs):
    """Create sample job history"""
    # Mark some jobs as completed and create history
    completed_jobs = [
        (jobs[0], users[2]),  # Photography job done by user 2
        (jobs[1], users[1]),  # IT job done by user 1
        (jobs[2], users[2]),  # Design job done by user 2
        (jobs[3], users[3]),  # Writing job done by user 3
    ]

    for job, worker in completed_jobs:
        # Update job status
        job.status = 'completed'
        job.save()

        # Create job history
        history, created = JobHistory.objects.get_or_create(
            job=job,
            worker=worker,
            defaults={'status': 'completed'}
        )
        print(f"{'Created' if created else 'Exists'} job history for: {job.title}")


def run():
    """Run all seed data functions"""
    print("=== Starting Seed Data ===\n")

    print("1. Creating categories...")
    categories = create_categories()
    print(f"Created {len(categories)} categories\n")

    print("2. Creating users...")
    users = create_users()
    print(f"Created {len(users)} users\n")

    print("3. Creating jobs...")
    jobs = create_jobs(users, categories)
    print(f"Created {len(jobs)} jobs\n")

    print("4. Creating reviews...")
    create_reviews(users, jobs)
    print("Created reviews\n")

    print("5. Creating job history...")
    create_job_history(users, jobs)
    print("Created job history\n")

    print("=== Seed Data Complete ===")
    print(f"\nSummary:")
    print(f"- Categories: {Category.objects.count()}")
    print(f"- Users: {User.objects.count()}")
    print(f"- Jobs: {Job.objects.count()}")
    print(f"- Reviews: {Review.objects.count()}")
    print(f"- Job History: {JobHistory.objects.count()}")
    print("\nYou can now login with:")
    for user in users:
        print(f"  - Username: {user.username} | Password: password123")


if __name__ == '__main__':
    run()
