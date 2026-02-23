# Hệ Thống Gợi Ý Phim(Movie Recommendation System)

##  Mục Lục

- [Tính Năng](#-tính-năng)
- [Cài Đặt](#-cài-đặt)
- [Chạy Ứng Dụng](#-chạy-ứng-dụng)
- [Cấu Trúc Dự Án](#-cấu-trúc-dự-án)
- [Hình Ảnh Demo](#-hình-ảnh-demo)


##  Tính Năng

-  **Tìm kiếm phim**: Tìm kiếm trong cơ sở dữ liệu 3,883 bộ phim
-  **Gợi ý thông minh**: Đề xuất phim tương tự dựa trên thể loại
-  **Thống kê chi tiết**: Hiển thị độ tương đồng, số lượng phim gợi ý

## Cài Đặt

1. **Clone hoặc tải dự án về:**
```bash
cd D:\Projects\Recommendation_system
```

2. **Tạo virtual environment (khuyến khích):**
```bash
python -m venv .venv
```

3. **Kích hoạt virtual environment:**
```bash
# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate
```

4. **Cài đặt các thư viện cần thiết:**
```bash
pip install flask pandas scikit-learn
```

---

## Chạy Ứng Dụng

1. **Đảm bảo virtual environment đã được kích hoạt**

2. **Chạy server Flask:**
```bash
python main.py
```

3. **Mở trình duyệt và truy cập:**
```
http://localhost:5000
```
##  Cấu Trúc Dự Án

```
Recommendation_system/
├── main.py                
├── index.html              
├── README.md              
├── .venv/                
├── movie_film/
│   └── movie_data/
│       ├── movies.csv      
│       ├── ratings.csv  
│       └── users.csv       
└── templates/
    └── index.html         
```

---

## Hình Ảnh Demo

![Giao Diện Chính](docs/images/img1.jpg)
*Hình ảnh giao diện chính của ứng dụng*

---
![Kết Quả Gợi Ý](docs/images/img2.jpg)


---
![Thống Kê](docs/images/img3.jpg)
*Các thống kê về độ tương đồng và số lượng phim*

---
![Demo Tìm Kiếm](docs/images/Recommendation.gif)

*Minh họa quá trình tìm kiếm và hiển thị kết quả*


