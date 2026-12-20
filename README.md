# 🖼️ HEIC Image Converter (`heic-to-png`)

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![PySide6](https://img.shields.io/badge/UI-PySide6%20(Qt6)-41CD52?logo=qt&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D6?logo=windows&logoColor=white)

Công cụ Desktop cho Windows giúp chuyển đổi hàng loạt ảnh **HEIC / HEIF** (từ iPhone/iPad) sang **PNG, JPG, WebP** tốc độ cao, tích hợp giao diện trực quan, xem trước ảnh trực tiếp và đóng gói độc lập thành file `.exe`.

---

## ✨ Tính năng nổi bật

### 🔄 Chuyển đổi & Xử lý ảnh mạnh mẽ
* **Đa định dạng đầu ra:** Hỗ trợ chuyển đổi `.heic`, `.heif`, `.hif` sang **PNG**, **JPG** hoặc **WebP**.
* **Tùy chỉnh chất lượng:** Thanh trượt chất lượng (10% – 100%) dành cho định dạng JPG và WebP.
* **Resize kích thước ảnh sắc nét (LANCZOS):** Hỗ trợ 4 chế độ linh hoạt:
  * Theo tỷ lệ phần trăm (`%`).
  * Chiều rộng tối đa (tự động giữ tỷ lệ ảnh).
  * Chiều cao tối đa (tự động giữ tỷ lệ ảnh).
  * Tùy chỉnh kích thước cụ thể (`Rộng × Cao`).
* **Bảo toàn chất lượng gốc:** Tự động xoay đúng hướng ảnh theo EXIF của iPhone, hỗ trợ giữ lại thông tin ảnh (**EXIF / ngày chụp**) và dải màu (**ICC Profile**).
* **Xử lý trùng tên thông minh:** Tùy chọn *Tự động đổi tên*, *Ghi đè file cũ*, hoặc *Bỏ qua*.

### 👁️ Xem trước & Lọc ảnh nhanh (Không cần cài codec Windows)
* **Giao diện chia đôi (Split View):** Kéo giãn linh hoạt giữa bảng danh sách và khung xem trước; hiển thị ngay ảnh thu nhỏ, độ phân giải gốc (`WxH px`), dung lượng và ngày chụp.
* **Cửa sổ Phóng to & Lọc ảnh đẹp:** Nhấp đúp vào ảnh (hoặc bấm **🔍 Phóng to**) để duyệt ảnh lớn độ phân giải cao, tích hợp bộ nhớ đệm (**LRU Cache**) giúp lướt qua lại giữa các ảnh tức thì và đồng bộ 2 chiều với danh sách chính.

### ⚡ Hiệu năng & Trải nghiệm Windows
* **Kéo & Thả (Drag & Drop):** Kéo nhiều file lẻ hoặc cả thư mục thả thẳng vào cửa sổ ứng dụng (có tùy chọn quét cả thư mục con).
* **Đa luồng tốc độ cao:** Sử dụng `QThread` kết hợp `ThreadPoolExecutor` tận dụng đa nhân CPU, giữ giao diện luôn mượt mà, kèm thanh tiến trình chi tiết và nút **Hủy** an toàn.
* **Ghi nhớ cấu hình tự động:** Lưu lại thư mục đầu ra lần trước và giao diện **Light / Dark Mode** cho lần mở sau.
* **Tiện ích đi kèm:** Chạy ngầm không hiện cửa sổ CMD đen (`main.pyw`), hỗ trợ tự động mở thư mục đầu ra khi hoàn tất.

---

## ⌨️ Phím tắt (Trong cửa sổ Phóng to xem ảnh lớn)

| Phím tắt | Chức năng |
| :--- | :--- |
| `↑` hoặc `←` | Chuyển về ảnh trước đó |
| `↓` hoặc `→` | Chuyển sang ảnh tiếp theo |
| `Delete` | Loại bỏ ảnh hiện tại khỏi danh sách chuyển đổi |
| `Esc` | Đóng cửa sổ xem ảnh lớn |

---

## 🚀 Cài đặt & Chạy từ mã nguồn

### Yêu cầu hệ thống
* Hệ điều hành **Windows 10 / 11**
* **Python 3.10** trở lên

### Các bước thực hiện

```powershell
# 1. Clone dự án về máy
git clone [https://github.com/tungever/heic-to-png.git](https://github.com/tungever/heic-to-png.git)
cd heic-to-png

# 2. (Khuyên dùng) Tạo môi trường ảo
python -m venv venv

# 3. Cài đặt các thư viện cần thiết
.\venv\Scripts\python.exe -m pip install -r requirements.txt

# 4. Chạy ứng dụng (không hiện cửa sổ CMD)
.\venv\Scripts\pythonw.exe main.pyw
```

> **Mẹo:** Bạn cũng có thể cài trực tiếp vào Python hệ thống bằng `pip install -r requirements.txt`, sau đó nhấp đúp trực tiếp vào file **`main.pyw`** để mở ứng dụng.

---

## 📦 Đóng gói thành file `.exe` độc lập

Bạn có thể đóng gói toàn bộ dự án thành 1 file `.exe` duy nhất (portable) để chạy trên máy Windows khác không cần cài Python:

```powershell
# 1. Cài đặt PyInstaller
pip install pyinstaller

# 2. (Tùy chọn) Tạo file app.ico đa kích thước từ ảnh icon.png
python -c "from PIL import Image; img = Image.open('icon.png').convert('RGBA'); img.save('app.ico', format='ICO', sizes=[(16,16),(24,24),(32,32),(48,48),(64,64),(128,128),(256,256)])"

# 3. Đóng gói file .exe kèm icon và ẩn hoàn toàn cửa sổ CMD
python -m PyInstaller --noconfirm --onefile --windowed --icon="app.ico" --add-data="app.ico;." --name "HEIC_Converter" main.pyw
```

File thực thi **`HEIC_Converter.exe`** sau khi đóng gói sẽ nằm trong thư mục **`dist/`**.

---

## 📁 Cấu trúc dự án

```text
heic-to-png/
├── main.pyw                # Điểm khởi chạy chính (ẩn cửa sổ CMD, gắn icon & AppUserModelID)
├── requirements.txt        # Danh sách thư viện phụ thuộc
├── app.ico                 # Icon ứng dụng (đa kích thước cho Desktop & Taskbar)
├── core/
│   ├── __init__.py
│   └── converter.py        # Lõi đọc HEIC, xoay EXIF, Resize LANCZOS, lưu PNG/JPG/WebP
├── workers/
│   ├── __init__.py
│   └── convert_worker.py   # Điều phối đa luồng (QThread + ThreadPoolExecutor) & xử lý Hủy
└── ui/
    ├── __init__.py
    ├── styles.py           # Giao diện Light Mode & Dark Mode chuẩn Windows 11
    └── main_window.py      # Cửa sổ chính, Split View, xem trước ảnh & hộp thoại phóng to
```

---

## 🛠️ Công nghệ sử dụng

* **[PySide6 (Qt6)](https://doc.qt.io/qtforpython-6/):** Xây dựng giao diện Desktop hiện đại, hỗ trợ Drag & Drop và đa luồng ổn định.
* **[pillow-heif](https://github.com/bigcat88/pillow_heif) & [Pillow](https://python-pillow.org/):** Giải mã định dạng HEIC/HEIF chuẩn `libheif`, xử lý ảnh, Resize và bảo toàn EXIF/ICC.
* **[PyInstaller](https://pyinstaller.org/):** Đóng gói ứng dụng thành file thực thi `.exe` độc lập.

---

## 🤝 Đóng góp & Phản hồi

Mọi ý kiến đóng góp, báo lỗi hoặc đề xuất tính năng mới xin vui lòng tạo **Issue** hoặc gửi **Pull Request** tại:  
👉 [https://github.com/tungever/heic-to-png](https://github.com/tungever/heic-to-png)
