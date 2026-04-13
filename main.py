from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QMainWindow, QLCDNumber, QLabel, QVBoxLayout, QHBoxLayout
from PyQt6.QtCore import Qt, QTimer, QTime, QUrl
from PyQt6.QtGui import QFont
from PyQt6.QtMultimedia import QSoundEffect
import sys

app = QApplication(sys.argv)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()


        self.time = QTime(0, 25, 0)
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_timer)
        self.break_time = True

        self.timer_sound = QSoundEffect()
        self.timer_sound.setSource(QUrl.fromLocalFile('/home/almond/Documents/pomodoro/cat_sound.wav'))
        self.timer_sound.setVolume(1.0)


        self.setWindowTitle("Pomodoro")
        self.setMinimumSize(700, 700)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        
        self.label = QLabel(self.time.toString("mm:ss"))
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label.setStyleSheet("font-size: 100px;")

        self.outer = QVBoxLayout()
        self.btnlayout = QHBoxLayout()
        
        start_btn = QPushButton("Start")
        stop_btn = QPushButton("Stop")
        
        start_btn.clicked.connect(self.start_timer)
        stop_btn.clicked.connect(self.stop_timer)

        self.btnlayout.addWidget(start_btn)
        self.btnlayout.addWidget(stop_btn)
        self.outer.addWidget(self.label)
        self.outer.addLayout(self.btnlayout)

        widget = QWidget()
        widget.setLayout(self.outer)
        self.setCentralWidget(widget)

    def start_timer(self):
        self.timer.start(1000)

    def stop_timer(self):
        self.timer.stop()

    def update_timer(self):
        self.time = self.time.addSecs(-1)
        self.label.setText(self.time.toString("mm:ss"))
        if self.time.toString('mm:ss') == '59:59':
            self.timer.stop()
            self.timer_sound.play()
            if self.break_time:
                self.time = QTime(0, 5, 0)
                self.label.setText(self.time.toString("mm:ss"))
                self.break_time = False
            elif not self.break_time:
                self.time = QTime(0, 25, 0)
                self.label.setText(self.time.toString("mm:ss"))
                self.break_time = True

window = MainWindow()
window.show()
sys.exit(app.exec())