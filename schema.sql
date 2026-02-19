-- Campus Micro-Job Platform Database Schema (SQLite3) - Enhanced Version

-- Users Table (Updated with reputation system)
CREATE TABLE Users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    phone_number TEXT NOT NULL,
    facebook_link TEXT NOT NULL,
    zalo_number TEXT NOT NULL,
    student_id TEXT,
    avatar TEXT, -- URL to avatar image
    bio TEXT, -- Short bio/description
    is_verified BOOLEAN DEFAULT 0, -- Verified student badge
    reputation_score FLOAT DEFAULT 0.0, -- 0-5 rating
    total_reviews INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Categories Table
CREATE TABLE Categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    description TEXT,
    icon TEXT
);

-- Jobs Table (Updated with enhanced features)
CREATE TABLE Jobs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    title TEXT NOT NULL,
    description TEXT NOT NULL,
    category TEXT NOT NULL,
    category_id INTEGER,
    price REAL NOT NULL,
    deadline TEXT NOT NULL,
    phone_number TEXT NOT NULL,
    facebook_link TEXT NOT NULL,
    zalo_number TEXT NOT NULL,
    skills TEXT, -- Comma-separated skills: "Photoshop, Excel, Design"
    status TEXT DEFAULT 'open', -- 'open', 'in_progress', 'closed', 'completed'
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES Users(id),
    FOREIGN KEY (category_id) REFERENCES Categories(id)
);

-- Reviews Table
CREATE TABLE Reviews (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    job_id INTEGER NOT NULL,
    reviewer_id INTEGER NOT NULL, -- User who posted the job
    worker_id INTEGER NOT NULL, -- User who completed the job
    rating INTEGER NOT NULL CHECK (rating >= 1 AND rating <= 5),
    comment TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (job_id) REFERENCES Jobs(id),
    FOREIGN KEY (reviewer_id) REFERENCES Users(id),
    FOREIGN KEY (worker_id) REFERENCES Users(id)
);

-- Job History Table (Track completed jobs)
CREATE TABLE JobHistory (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    job_id INTEGER NOT NULL,
    worker_id INTEGER NOT NULL,
    status TEXT NOT NULL, -- 'completed', 'cancelled'
    completion_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (job_id) REFERENCES Jobs(id),
    FOREIGN KEY (worker_id) REFERENCES Users(id)
);

-- Insert sample categories
INSERT INTO Categories (name, description, icon) VALUES
('IT Services', 'Lập trình, sửa máy tính, cài đặt phần mềm', 'fa-laptop'),
('Photography', 'Chụp ảnh, chỉnh sửa ảnh, video', 'fa-camera'),
('Design', 'Thiết kế đồ họa, poster, banner', 'fa-palette'),
('Writing', 'Viết bài, soạn thảo, biên tập', 'fa-pen'),
('Marketing', 'Quảng cáo, social media, content', 'fa-bullhorn'),
('Tutoring', 'Gia sư, dạy kèm, hướng dẫn', 'fa-chalkboard-teacher'),
('Running Errands', 'Chạy vặt, giao hàng, làm việc nhà', 'fa-running'),
('Translation', 'Dịch thuật, phiên dịch', 'fa-language');

-- Insert sample users with reputation data
INSERT INTO Users (full_name, email, phone_number, facebook_link, zalo_number, student_id, avatar, bio, is_verified, reputation_score, total_reviews) VALUES
('Nguyễn Văn A', 'nguyenvana@due.edu.vn', '0901234567', 'https://facebook.com/nguyenvana', '0901234567', 'SV001', 'https://ui-avatars.com/api/?name=Nguyen+Van+A&background=005A9C&color=fff', 'Sinh viên năm 3 chuyên ngành Quản Trị, kinh nghiệm 2 năm làm việc tự do', 1, 4.8, 12),
('Trần Thị B', 'tranthib@due.edu.vn', '0912345678', 'https://facebook.com/tranthib', '0912345678', 'SV002', 'https://ui-avatars.com/api/?name=Tran+Thi+B&background=F37021&color=fff', 'Sinh viên CNTT, chuyên về sửa chữa và cài đặt phần mềm', 1, 4.5, 8),
('Lê Văn C', 'levanc@due.edu.vn', '0923456789', 'https://facebook.com/levanc', '0923456789', 'SV003', 'https://ui-avatars.com/api/?name=Le+Van+C&background=009639&color=fff', 'Designer tự do, đam mê sáng tạo và nghệ thuật', 0, 4.2, 5),
('Phạm Thị D', 'phamthid@due.edu.vn', '0934567890', 'https://facebook.com/phamthid', '0934567890', 'SV004', 'https://ui-avatars.com/api/?name=Pham+Thi+D&background=005A9C&color=fff', 'Sinh viên năm 4, chuyên gia về social media marketing', 1, 4.9, 15);

-- Insert sample jobs with enhanced data
INSERT INTO Jobs (user_id, title, description, category, category_id, price, deadline, phone_number, facebook_link, zalo_number, skills, status) VALUES
(1, 'Chụp ảnh sự kiện', 'Cần tìm người chụp ảnh cho sự kiện sinh viên, có kinh nghiệm chụp ảnh sự kiện là lợi thế', 'Photography', 2, 500000, '2025-01-20', '0901234567', 'https://facebook.com/nguyenvana', '0901234567', 'Photography, Photoshop, Lightroom', 'open'),
(2, 'Sửa máy tính xách tay', 'Sửa lỗi máy tính, cài lại windows, nâng cấp phần cứng. Đảm bảo dữ liệu an toàn', 'IT Services', 1, 300000, '2025-01-15', '0912345678', 'https://facebook.com/tranthib', '0912345678', 'Windows, Hardware, Troubleshooting', 'open'),
(3, 'Design poster sự kiện', 'Thiết kế poster cho sự kiện văn nghệ, sáng tạo, màu sắc tươi sáng', 'Design', 3, 400000, '2025-01-18', '0923456789', 'https://facebook.com/levanc', '0923456789', 'Photoshop, Illustrator, Creative', 'open'),
(4, 'Viết bài quảng cáo Facebook', 'Viết 10 bài content marketing cho fanpage, ngắn gọn, hấp dẫn', 'Writing', 4, 250000, '2025-01-22', '0934567890', 'https://facebook.com/phamthid', '0934567890', 'Copywriting, Facebook, Marketing', 'open'),
(2, 'Cài đặt Office 365', 'Cài đặt và hướng dẫn sử dụng Office 365 cho sinh viên', 'IT Services', 1, 150000, '2025-01-16', '0912345678', 'https://facebook.com/tranthib', '0912345678', 'Office, Installation, Teaching', 'open'),
(3, 'Chỉnh sửa ảnh thẻ', 'Chỉnh sửa 50 ảnh thẻ, làm sáng, xóa mụn, chỉnh màu sắc', 'Photography', 2, 200000, '2025-01-17', '0923456789', 'https://facebook.com/levanc', '0923456789', 'Photoshop, Photo Editing, Retouching', 'in_progress');

-- Insert sample reviews
INSERT INTO Reviews (job_id, reviewer_id, worker_id, rating, comment) VALUES
(1, 2, 3, 5, 'Chụp ảnh rất đẹp, giao ảnh nhanh, giá cả hợp lý'),
(2, 1, 2, 4, 'Sửa máy tính nhanh nhưng hơi đắt chút'),
(3, 4, 3, 5, 'Thiết kế poster cực đẹp, sáng tạo, đúng ý mình'),
(4, 2, 4, 5, 'Content viết rất hay, tương tác cao'),
(5, 3, 2, 5, 'Hướng dẫn cài đặt rất nhiệt tình, dễ hiểu');

-- Insert sample job history
INSERT INTO JobHistory (job_id, worker_id, status, completion_date) VALUES
(1, 3, 'completed', '2025-01-10'),
(2, 2, 'completed', '2025-01-08'),
(3, 3, 'completed', '2025-01-09'),
(4, 4, 'completed', '2025-01-11');