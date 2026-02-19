// Mock Data for Campus Micro-Job Platform

// Categories
export const categories = [
    { id: 1, name: 'IT Services', description: 'Lập trình, sửa máy tính, cài đặt phần mềm', icon: 'fa-laptop' },
    { id: 2, name: 'Photography', description: 'Chụp ảnh, chỉnh sửa ảnh, video', icon: 'fa-camera' },
    { id: 3, name: 'Design', description: 'Thiết kế đồ họa, poster, banner', icon: 'fa-palette' },
    { id: 4, name: 'Writing', description: 'Viết bài, soạn thảo, biên tập', icon: 'fa-pen' },
    { id: 5, name: 'Marketing', description: 'Quảng cáo, social media, content', icon: 'fa-bullhorn' },
    { id: 6, name: 'Tutoring', description: 'Gia sư, dạy kèm, hướng dẫn', icon: 'fa-chalkboard-teacher' },
    { id: 7, name: 'Running Errands', description: 'Chạy vặt, giao hàng, làm việc nhà', icon: 'fa-running' },
    { id: 8, name: 'Translation', description: 'Dịch thuật, phiên dịch', icon: 'fa-language' }
];

// Users
export const users = [
    {
        id: 1,
        full_name: 'Nguyễn Văn A',
        email: 'nguyenvana@due.edu.vn',
        phone_number: '0901234567',
        facebook_link: 'https://facebook.com/nguyenvana',
        zalo_number: '0901234567',
        student_id: 'SV001',
        avatar: 'https://ui-avatars.com/api/?name=Nguyen+Van+A&background=005A9C&color=fff&size=200',
        bio: 'Sinh viên năm 3 chuyên ngành Quản Trị, kinh nghiệm 2 năm làm việc tự do',
        is_verified: true,
        reputation_score: 4.8,
        total_reviews: 12
    },
    {
        id: 2,
        full_name: 'Trần Thị B',
        email: 'tranthib@due.edu.vn',
        phone_number: '0912345678',
        facebook_link: 'https://facebook.com/tranthib',
        zalo_number: '0912345678',
        student_id: 'SV002',
        avatar: 'https://ui-avatars.com/api/?name=Tran+Thi+B&background=F37021&color=fff&size=200',
        bio: 'Sinh viên CNTT, chuyên về sửa chữa và cài đặt phần mềm',
        is_verified: true,
        reputation_score: 4.5,
        total_reviews: 8
    },
    {
        id: 3,
        full_name: 'Lê Văn C',
        email: 'levanc@due.edu.vn',
        phone_number: '0923456789',
        facebook_link: 'https://facebook.com/levanc',
        zalo_number: '0923456789',
        student_id: 'SV003',
        avatar: 'https://ui-avatars.com/api/?name=Le+Van+C&background=009639&color=fff&size=200',
        bio: 'Designer tự do, đam mê sáng tạo và nghệ thuật',
        is_verified: false,
        reputation_score: 4.2,
        total_reviews: 5
    },
    {
        id: 4,
        full_name: 'Phạm Thị D',
        email: 'phamthid@due.edu.vn',
        phone_number: '0934567890',
        facebook_link: 'https://facebook.com/phamthid',
        zalo_number: '0934567890',
        student_id: 'SV004',
        avatar: 'https://ui-avatars.com/api/?name=Pham+Thi+D&background=005A9C&color=fff&size=200',
        bio: 'Sinh viên năm 4, chuyên gia về social media marketing',
        is_verified: true,
        reputation_score: 4.9,
        total_reviews: 15
    }
];

// Jobs
export const jobs = [
    {
        id: 1,
        user_id: 1,
        title: 'Chụp ảnh sự kiện',
        description: 'Cần tìm người chụp ảnh cho sự kiện sinh viên, có kinh nghiệm chụp ảnh sự kiện là lợi thế. Sự kiện diễn ra tại trường, cần khoảng 100 bức ảnh chất lượng cao.',
        category: 'Photography',
        category_id: 2,
        price: 500000,
        deadline: '2025-01-20',
        phone_number: '0901234567',
        facebook_link: 'https://facebook.com/nguyenvana',
        zalo_number: '0901234567',
        skills: ['Photography', 'Photoshop', 'Lightroom'],
        status: 'open',
        created_at: '2025-01-10'
    },
    {
        id: 2,
        user_id: 2,
        title: 'Sửa máy tính xách tay',
        description: 'Sửa lỗi máy tính, cài lại windows, nâng cấp phần cứng. Đảm bảo dữ liệu an toàn. Máy bị lỗi màn hình xanh và chạy chậm.',
        category: 'IT Services',
        category_id: 1,
        price: 300000,
        deadline: '2025-01-15',
        phone_number: '0912345678',
        facebook_link: 'https://facebook.com/tranthib',
        zalo_number: '0912345678',
        skills: ['Windows', 'Hardware', 'Troubleshooting'],
        status: 'open',
        created_at: '2025-01-09'
    },
    {
        id: 3,
        user_id: 3,
        title: 'Design poster sự kiện',
        description: 'Thiết kế poster cho sự kiện văn nghệ, sáng tạo, màu sắc tươi sáng. Kích thước A3, cần file gốc và ảnh JPG chất lượng cao.',
        category: 'Design',
        category_id: 3,
        price: 400000,
        deadline: '2025-01-18',
        phone_number: '0923456789',
        facebook_link: 'https://facebook.com/levanc',
        zalo_number: '0923456789',
        skills: ['Photoshop', 'Illustrator', 'Creative'],
        status: 'open',
        created_at: '2025-01-08'
    },
    {
        id: 4,
        user_id: 4,
        title: 'Viết bài quảng cáo Facebook',
        description: 'Viết 10 bài content marketing cho fanpage, ngắn gọn, hấp dẫn, thu hút tương tác. Chủ đề về các khóa học online.',
        category: 'Writing',
        category_id: 4,
        price: 250000,
        deadline: '2025-01-22',
        phone_number: '0934567890',
        facebook_link: 'https://facebook.com/phamthid',
        zalo_number: '0934567890',
        skills: ['Copywriting', 'Facebook', 'Marketing'],
        status: 'open',
        created_at: '2025-01-07'
    },
    {
        id: 5,
        user_id: 2,
        title: 'Cài đặt Office 365',
        description: 'Cài đặt và hướng dẫn sử dụng Office 365 cho sinh viên. Cần cài cho 2 máy tính và hướng dẫn các tính năng cơ bản.',
        category: 'IT Services',
        category_id: 1,
        price: 150000,
        deadline: '2025-01-16',
        phone_number: '0912345678',
        facebook_link: 'https://facebook.com/tranthib',
        zalo_number: '0912345678',
        skills: ['Office', 'Installation', 'Teaching'],
        status: 'open',
        created_at: '2025-01-06'
    },
    {
        id: 6,
        user_id: 3,
        title: 'Chỉnh sửa ảnh thẻ',
        description: 'Chỉnh sửa 50 ảnh thẻ, làm sáng, xóa mụn, chỉnh màu sắc. Cần giao file trong vòng 2 ngày.',
        category: 'Photography',
        category_id: 2,
        price: 200000,
        deadline: '2025-01-17',
        phone_number: '0923456789',
        facebook_link: 'https://facebook.com/levanc',
        zalo_number: '0923456789',
        skills: ['Photoshop', 'Photo Editing', 'Retouching'],
        status: 'in_progress',
        created_at: '2025-01-05'
    },
    {
        id: 7,
        user_id: 4,
        title: 'Quản lý Fanpage Facebook',
        description: 'Quản lý và đăng bài cho fanpage trong 1 tuần, tối ưu tương tác và tăng follower. Cần đăng 2 bài/ngày.',
        category: 'Marketing',
        category_id: 5,
        price: 800000,
        deadline: '2025-01-25',
        phone_number: '0934567890',
        facebook_link: 'https://facebook.com/phamthid',
        zalo_number: '0934567890',
        skills: ['Social Media', 'Facebook', 'Content Strategy'],
        status: 'open',
        created_at: '2025-01-04'
    },
    {
        id: 8,
        user_id: 1,
        title: 'Gia sư Tiếng Anh',
        description: 'Gia sư Tiếng Anh cho sinh viên năm nhất, tập trung vào ngữ pháp và giao tiếp cơ bản. 2 buổi/tuần, 90 phút/buổi.',
        category: 'Tutoring',
        category_id: 6,
        price: 600000,
        deadline: '2025-02-01',
        phone_number: '0901234567',
        facebook_link: 'https://facebook.com/nguyenvana',
        zalo_number: '0901234567',
        skills: ['English', 'Teaching', 'Communication'],
        status: 'open',
        created_at: '2025-01-03'
    }
];

// Reviews
export const reviews = [
    {
        id: 1,
        job_id: 1,
        reviewer_id: 2,
        worker_id: 3,
        rating: 5,
        comment: 'Chụp ảnh rất đẹp, giao ảnh nhanh, giá cả hợp lý. Rất hài lòng!',
        created_at: '2025-01-10'
    },
    {
        id: 2,
        job_id: 2,
        reviewer_id: 1,
        worker_id: 2,
        rating: 4,
        comment: 'Sửa máy tính nhanh nhưng hơi đắt chút. Nhưng vẫn đáng tiền.',
        created_at: '2025-01-08'
    },
    {
        id: 3,
        job_id: 3,
        reviewer_id: 4,
        worker_id: 3,
        rating: 5,
        comment: 'Thiết kế poster cực đẹp, sáng tạo, đúng ý mình. Sẽ ủng hộ lần sau!',
        created_at: '2025-01-09'
    },
    {
        id: 4,
        job_id: 4,
        reviewer_id: 2,
        worker_id: 4,
        rating: 5,
        comment: 'Content viết rất hay, tương tác cao. Rất chuyên nghiệp!',
        created_at: '2025-01-11'
    },
    {
        id: 5,
        job_id: 5,
        reviewer_id: 3,
        worker_id: 2,
        rating: 5,
        comment: 'Hướng dẫn cài đặt rất nhiệt tình, dễ hiểu. Rất cảm ơn!',
        created_at: '2025-01-12'
    }
];

// Job History
export const jobHistory = [
    {
        id: 1,
        job_id: 1,
        worker_id: 3,
        status: 'completed',
        completion_date: '2025-01-10'
    },
    {
        id: 2,
        job_id: 2,
        worker_id: 2,
        status: 'completed',
        completion_date: '2025-01-08'
    },
    {
        id: 3,
        job_id: 3,
        worker_id: 3,
        status: 'completed',
        completion_date: '2025-01-09'
    },
    {
        id: 4,
        job_id: 4,
        worker_id: 4,
        status: 'completed',
        completion_date: '2025-01-11'
    }
];

// Helper functions
export const formatPrice = (price) => {
    return new Intl.NumberFormat('vi-VN').format(price) + ' VNĐ';
};

export const formatDate = (dateString) => {
    const date = new Date(dateString);
    return date.toLocaleDateString('vi-VN', {
        year: 'numeric',
        month: '2-digit',
        day: '2-digit'
    });
};

export const getStatusColor = (status) => {
    switch(status) {
        case 'open': return 'bg-green-100 text-green-800';
        case 'in_progress': return 'bg-yellow-100 text-yellow-800';
        case 'closed': return 'bg-gray-100 text-gray-800';
        case 'completed': return 'bg-blue-100 text-blue-800';
        default: return 'bg-gray-100 text-gray-800';
    }
};

export const getStatusText = (status) => {
    switch(status) {
        case 'open': return 'Đang tìm';
        case 'in_progress': return 'Đang làm';
        case 'closed': return 'Đã đóng';
        case 'completed': return 'Hoàn thành';
        default: return status;
    }
};