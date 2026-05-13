import os
import sys

from PySide6.QtCore import Qt, QPoint, QSize
from PySide6.QtGui import QMovie, QPainter, QPen, QIcon
from PySide6.QtWidgets import QApplication, QWidget, QLabel

from PIL import Image


# ---------------- 路徑處理 ----------------
def resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)


# ---------------- 自動產生 ICON（抓 GIF 第一幀）----------------
def generate_icon_from_gif(gif_path, output_path):
    try:
        img = Image.open(gif_path)
        img.seek(0)          # 明確指定第一幀
        img = img.convert("RGBA")

        # 補成正方形，置中
        size = max(img.size)
        bg = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        offset = ((size - img.size[0]) // 2, (size - img.size[1]) // 2)
        bg.paste(img, offset)

        bg.save(output_path, format="ICO", sizes=[(256, 256)])
        print(f"[OK] icon generated: {output_path}")
        return output_path

    except Exception as e:
        print(f"[ICON ERROR] {e}")
        return None


# ---------------- 主程式 ----------------
class DesktopPet(QWidget):
    def __init__(self):
        super().__init__()

        self.label = QLabel(self)
        self.locked = True
        self.drag_position = QPoint()
        self.pet_size = QSize(200, 200)

        self.init_ui()

    # ---------------- 初始化 ----------------
    def init_ui(self):
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
        self.setAttribute(Qt.WA_TranslucentBackground, True)

        gif_path = resource_path("./image/pet.gif")
        if not os.path.exists(gif_path):
            raise FileNotFoundError(f"找不到 GIF：{gif_path}")

        # icon 存到絕對路徑，避免讀寫路徑不一致
        icon_path = os.path.join(os.path.abspath("."), "icon.ico")
        generate_icon_from_gif(gif_path, icon_path)

        # 同時設定 QApplication 層級（工具列）和視窗層級
        if os.path.exists(icon_path):
            icon = QIcon(icon_path)
            QApplication.instance().setWindowIcon(icon)
            self.setWindowIcon(icon)

        # GIF 播放
        self.movie = QMovie(gif_path)
        self.movie.start()
        self.movie.frameChanged.connect(self.update_frame_scaled)
        self.label.setMovie(self.movie)

        self.apply_size()
        self.show()

    # ---------------- 等比例縮放 ----------------
    def update_frame_scaled(self):
        pix = self.movie.currentPixmap()
        scaled = pix.scaled(
            self.pet_size,
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation,
        )
        self.label.setPixmap(scaled)

    # ---------------- 尺寸 ----------------
    def apply_size(self):
        self.setFixedSize(self.pet_size)
        self.label.setFixedSize(self.pet_size)

    # ---------------- 鎖定切換 ----------------
    def toggle_lock(self):
        self.locked = not self.locked
        flags = Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint
        if not self.locked:
            flags |= Qt.Window
        self.setWindowFlags(flags)
        self.show()

    # ---------------- 綠框（解鎖時顯示）----------------
    def paintEvent(self, event):
        if not self.locked:
            painter = QPainter(self)
            pen = QPen(Qt.green, 2)
            painter.setPen(pen)
            painter.drawRect(self.rect().adjusted(1, 1, -2, -2))

    # ---------------- 拖曳 ----------------
    def mousePressEvent(self, event):
        if event.button() == Qt.RightButton:
            self.toggle_lock()
            return
        if self.locked:
            return
        if event.button() == Qt.LeftButton:
            self.drag_position = (
                event.globalPosition().toPoint() - self.frameGeometry().topLeft()
            )

    def mouseMoveEvent(self, event):
        if self.locked:
            return
        if event.buttons() == Qt.LeftButton:
            self.move(event.globalPosition().toPoint() - self.drag_position)

    def mouseReleaseEvent(self, event):
        pass

    # ---------------- 滾輪縮放 ----------------
    def wheelEvent(self, event):
        if self.locked:
            return
        step = 20
        delta = event.angleDelta().y()
        new_size = self.pet_size + QSize(step, step) if delta > 0 else self.pet_size - QSize(step, step)
        self.pet_size = QSize(
            max(50, min(1200, new_size.width())),
            max(50, min(1200, new_size.height())),
        )
        self.apply_size()


# ---------------- MAIN ----------------
if __name__ == '__main__':
    app = QApplication(sys.argv)

    # Windows：設定 AppUserModelID，讓工具列顯示自己的 icon 而非 Python 的
    try:
        import ctypes
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(
            "mypet.desktop.app"
        )
    except Exception:
        pass  # 非 Windows 平台直接跳過

    pet = DesktopPet()
    sys.exit(app.exec())