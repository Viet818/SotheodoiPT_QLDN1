# Sổ Theo Dõi Phiếu Trình - Streamlit App

Ứng dụng quản lý và theo dõi phiếu trình dành cho cơ quan thuế, được xây dựng bằng Python và Streamlit.

## Tính năng

- **Quản lý dữ liệu (CRUD)**: Thêm mới, Sửa, Xóa và Reset dữ liệu nhập liệu.
- **Xác nhận RESET**: Cơ chế xác nhận 2 bước để tránh mất dữ liệu ngoài ý muốn.
- **Giao diện chuyên nghiệp**: Thiết kế theo yêu cầu với font chữ Times New Roman, logo căn giữa và bố cục chuẩn.
- **Xuất dữ liệu**: Xuất báo cáo trực tiếp ra file Excel (.xlsx).
- **Lưu trữ cục bộ**: Tự động lưu dữ liệu vào file `data.csv`.

## Yêu cầu hệ thống

- Python 3.8 trở lên.

## Hướng dẫn cài đặt và chạy

1. **Cài đặt thư viện cần thiết**:
   Mở terminal và chạy lệnh:
   ```bash
   pip install -r requirements.txt
   ```

2. **Chạy ứng dụng**:
   Sử dụng lệnh sau để khởi chạy server Streamlit:
   ```bash
   streamlit run app.py
   ```

3. **Sử dụng**:
   Trình duyệt sẽ tự động mở trang web ứng dụng. Nếu không, hãy truy cập link `http://localhost:8501`.

## Cấu trúc thư mục

- `app.py`: Mã nguồn chính của ứng dụng.
- `logo.png`: Hình ảnh logo ngành thuế.
- `data.csv`: File lưu trữ dữ liệu (tự động tạo).
- `requirements.txt`: Danh sách các thư viện cần cài đặt.
- `README.md`: Hướng dẫn sử dụng này.
