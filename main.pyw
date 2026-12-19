import ctypes
import os
import sys
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication
from ui.main_window import MainWindow


def resource_path(relative_path: str) -> str:
    """Lấy đúng đường dẫn file tài nguyên khi chạy trực tiếp hoặc sau khi đóng gói PyInstaller."""
    base_path = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_path, relative_path)


def main():
    # Giúp Windows Taskbar hiển thị đúng icon riêng thay vì icon Python mặc định
    if sys.platform == "win32":
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(
            "heic.converter.app.1.0"
        )

    app = QApplication(sys.argv)
    app.setApplicationName("HEIC Image Converter")

    icon_file = resource_path("app.ico")
    if os.path.exists(icon_file):
        app.setWindowIcon(QIcon(icon_file))

    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()