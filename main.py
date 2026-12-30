import sys
import random
from PyQt6.QtWidgets import QApplication, QMainWindow, QVBoxLayout
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import QTimer

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

# Import từ file giao diện vừa chuyển đổi ở Bước 2
from smart_home_ui import Ui_MainWindow


class MplCanvas(FigureCanvas):
    def __init__(self):
        self.fig = Figure(figsize=(4, 2.5), dpi=100)
        self.ax = self.fig.add_subplot(111)
        super().__init__(self.fig)


class SmartHomeApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.set_device_img(self.ui.lbl_maygiat, "maygiat_off.jpg")

        # Kết nối sự kiện nút bấm cho 4 thiết bị 
        
        self.ui.btn_den_on.clicked.connect(lambda: self.set_device_img(self.ui.lbl_den, "den_on.jpg"))
        self.ui.btn_den_off.clicked.connect(lambda: self.set_device_img(self.ui.lbl_den, "den_off.jpg"))

        self.ui.btn_quat_on.clicked.connect(lambda: self.set_device_img(self.ui.lbl_quat, "quat_on.jpg"))
        self.ui.btn_quat_off.clicked.connect(lambda: self.set_device_img(self.ui.lbl_quat, "quat_off.jpg"))

        self.ui.btn_rem_on.clicked.connect(lambda: self.set_device_img(self.ui.lbl_rem, "rem_on.jpg"))
        self.ui.btn_rem_off.clicked.connect(lambda: self.set_device_img(self.ui.lbl_rem, "rem_off.jpg"))

        self.ui.btn_maygiat_on.clicked.connect(lambda: self.set_device_img(self.ui.lbl_maygiat, "maygiat_on.jpg"))
        self.ui.btn_maygiat_off.clicked.connect(lambda: self.set_device_img(self.ui.lbl_maygiat, "maygiat_off.jpg"))

        # Nhúng 2 biểu đồ vào widget_temp và widget_light
        self.temp_canvas = MplCanvas()
        QVBoxLayout(self.ui.widget_temp).addWidget(self.temp_canvas)

        self.light_canvas = MplCanvas()
        QVBoxLayout(self.ui.widget_light).addWidget(self.light_canvas)

        # Dữ liệu mẫu ban đầu
        self.time_data = list(range(10))
        self.temp_data = [29.0] * 10
        self.light_data = [100] * 10
        self.counter = 10

        # Cập nhật biểu đồ mỗi 1 giây
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_charts)
        self.timer.start(1000)

    def set_device_img(self, label_widget, image_path):
        label_widget.setPixmap(QPixmap(image_path))

    def update_charts(self):
        new_temp = round(random.uniform(26.5, 30.5), 1)
        new_light = random.randint(90, 520)

        self.counter += 1
        self.time_data = self.time_data[1:] + [self.counter]
        self.temp_data = self.temp_data[1:] + [new_temp]
        self.light_data = self.light_data[1:] + [new_light]

        # Biểu đồ Nhiệt độ
        self.temp_canvas.ax.clear()
        self.temp_canvas.ax.plot(self.time_data, self.temp_data, color="red", linewidth=1.5)
        self.temp_canvas.ax.set_title(f"Temperature: {new_temp} °C", fontsize=9)
        self.temp_canvas.ax.set_ylabel("°C", fontsize=8)
        self.temp_canvas.ax.set_xlabel("Time (s)", fontsize=8)
        self.temp_canvas.ax.set_ylim(20, 35)
        self.temp_canvas.ax.grid(True, linestyle="-", alpha=0.5)
        self.temp_canvas.fig.tight_layout()
        self.temp_canvas.draw()

        # Biểu đồ Ánh sáng
        self.light_canvas.ax.clear()
        self.light_canvas.ax.plot(self.time_data, self.light_data, color="orange", linewidth=1.5)
        self.light_canvas.ax.set_title(f"Light: {new_light} lux", fontsize=9)
        self.light_canvas.ax.set_ylabel("lux", fontsize=8)
        self.light_canvas.ax.set_xlabel("Time (s)", fontsize=8)
        self.light_canvas.ax.set_ylim(0, 600)
        self.light_canvas.ax.grid(True, linestyle="-", alpha=0.5)
        self.light_canvas.fig.tight_layout()
        self.light_canvas.draw()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = SmartHomeApp()
    window.show()
    sys.exit(app.exec())