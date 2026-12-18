# Đề 03 - Ứng dụng quản lý bảng `user(id, name)`

Ứng dụng web nhỏ xây dựng bằng **Python Flask** kết nối cơ sở dữ liệu **PostgreSQL**, được đóng gói bằng **Docker / Docker Compose**, phân phối image lên **Docker Hub** và thiết lập quy trình **CI/CD tự động** bằng **GitHub Actions** triển khai lên **Render**.

## 1. Công nghệ sử dụng
- **Backend:** Python 3.12, Flask 3.1.0, Gunicorn
- **Database:** PostgreSQL 17 (`postgres:17-alpine`) với bảng `"user"(id, name)`
- **Containerization:** Docker, Docker Compose (sử dụng named volume `pgdata` để lưu trữ dữ liệu bền vững)
- **Registry:** Docker Hub (`nguyenmanhphong/de03-app:1.0`)
- **CI/CD & Hosting:** GitHub Actions (`.github/workflows/deploy.yml`) -> Render (`[https://de03-5d27.onrender.com/](https://de03-5d27.onrender.com/)`)

## 2. Cấu trúc thư mục dự án
```text
de03/
├── .github/
│   └── workflows/
│       └── deploy.yml      # Workflow CI/CD tự động khi push/merge vào main
├── app.py                  # Mã nguồn ứng dụng Flask (GET /, POST /add)
├── requirements.txt        # Danh sách thư viện Python
├── init.sql                # Script khởi tạo bảng "user" và dữ liệu mẫu
├── Dockerfile              # Đóng gói ứng dụng Flask thành Docker image
├── docker-compose.yml      # Chạy đồng thời Flask + PostgreSQL + named volume
├── .gitignore
└── README.md
```

## 3. Hướng dẫn chạy local

### Yêu cầu
- Đã cài đặt **Docker Desktop** và đang mở.

### Các bước chạy bằng Docker Compose
1. Clone repository về máy và vào thư mục dự án:
   ```powershell
   git clone https://github.com/phongnm-data/de03.git
   cd de03
   ```
2. Build image và khởi chạy các container (Flask + PostgreSQL):
   ```powershell
   docker compose up -d --build
   ```
3. Kiểm tra trạng thái container:
   ```powershell
   docker compose ps
   ```
4. Mở trình duyệt truy cập **`http://localhost:5001`** để xem danh sách bảng `"user"` và thêm user mới.

### Dừng container (vẫn giữ dữ liệu trong volume `pgdata`)
```powershell
docker compose down
```

### Kéo image từ Docker Hub và chạy container độc lập
```powershell
docker pull nguyenmanhphong/de03-app:1.0
docker run -d --name test-de03 --network de03_default -p 5002:5000 -e DB_HOST=db -e DB_NAME=appdb -e DB_USER=postgres -e DB_PASSWORD=123456 nguyenmanhphong/de03-app:1.0
```
Truy cập kiểm tra tại: **`http://localhost:5002`**

## 4. Hướng dẫn CI/CD và Deploy

### Cách hoạt động
1. Phát triển thay đổi trên nhánh tính năng (ví dụ: `feature/add-users`), push lên GitHub và tạo **Pull Request** vào nhánh `main`.
2. Khi có `push` trực tiếp hoặc **Pull Request được merge vào `main`**, workflow **GitHub Actions** (`.github/workflows/deploy.yml`) sẽ tự động:
   - Checkout mã nguồn từ nhánh `main`.
   - Cài đặt Python 3.12 và các thư viện trong `requirements.txt` (bước CI).
   - Gọi **Deploy Hook URL** của Render qua GitHub Secret `RENDER_DEPLOY_HOOK_URL` để tự động build và deploy bản mới (bước CD).

### Cấu hình Secret trên GitHub
- Vào **Settings -> Secrets and variables -> Actions -> New repository secret**:
  - **Name:** `RENDER_DEPLOY_HOOK_URL`
  - **Secret:** Deploy Hook URL lấy trong **Settings** của Web Service trên Render.

## 5. Đường dẫn dự án
- **Ứng dụng trên Render:** [https://de03-5d27.onrender.com/](https://de03-5d27.onrender.com/)
- **Docker Hub:** [https://hub.docker.com/r/nguyenmanhphong/de03-app](https://hub.docker.com/r/nguyenmanhphong/de03-app)
