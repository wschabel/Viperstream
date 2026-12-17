from PySide6.QtCore import (
    Qt,
    QTimer,
    QPropertyAnimation,
    Signal
)
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QGraphicsOpacityEffect,
    QPushButton,
    QMenu,
    QSizeGrip
)
from PySide6.QtGui import (
    QFont,
    QColor
)
import keyboard
from .testmessages import TestMessages


class ChatHUD(QWidget):
    settings_changed = Signal(dict)
    toggle_click_through_signal = Signal()
    closed = Signal()
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ViperBot HUD")
        self.setWindowFlags(
            Qt.FramelessWindowHint |
            Qt.WindowStaysOnTopHint |
            Qt.Tool
        )

        self.setAttribute(
            Qt.WA_TranslucentBackground
        )

        self.resize(400, 500)

        self.layout = QVBoxLayout()
        self.layout.setAlignment(Qt.AlignTop)
        self.setLayout(self.layout)
        self.drag_position = None
        self.message_labels = []
        self.max_messages = 5
        self.message_duration = 15
        self.fade_duration = 2
        self.font_style = QFont()
        self.font_style.setFamily("Arial")
        self.font_style.setPointSize(18)
        self.font_color = "white"
        self.background_color = "0, 0, 0"
        self.opacity = 100
        self.resizing = False
        self.resize_margin = 50
        self.locked = False
        self.click_through = False
        self.testing = False
        self.tester = TestMessages()
        self.test_timer = QTimer(self)
        self.test_timer.setInterval(500)
        self.test_timer.timeout.connect(self.send_test_message)
        self.toggle_click_through_signal.connect(
            self.toggle_click_through
        )
        keyboard.add_hotkey(
            "ctrl+shift+h",
            self.toggle_click_through_signal.emit
        )

        self.animations = []
        self.handle = QPushButton("V")
        self.resize_grip = QSizeGrip(self)
        self.resize_grip.setFixedSize(20, 20)

        self.handle.setStyleSheet("""
        QPushButton {
        color: white;
        background-color: rgba(0, 0, 0, 140);
        border: 1px solid rgba(255, 255, 255, 100);
        border-radius: 15px;
        font-weight: bold;
        padding: 6px
        }

        QPushButton:hover {
        background-color: rgba(0, 0, 0, 128);
        }
        """)

        self.layout.addWidget(
            self.handle,
            alignment=Qt.AlignRight
        )

        self.handle.clicked.connect(self.activateWindow)
        self.handle.clicked.connect(self.setFocus)

        self.menu = QMenu(self)

        self.lock_action = self.menu.addAction("Lock HUD")
        self.clear_action = self.menu.addAction("Clear Chat")
        self.menu.addSeparator()
        self.close_action = self.menu.addAction("Close HUD")
        self.menu.addSeparator()
        self.test_action = self.menu.addAction("Test Mode")

        self.lock_action.triggered.connect(self.toggle_lock)
        self.close_action.triggered.connect(self.close)
        self.clear_action.triggered.connect(self.clear_chat)
        self.test_action.triggered.connect(self.test_hud)

        self.handle.setMenu(self.menu)


    def add_message(self, sender, message):
        label = QLabel(f"{sender}: {message}")

        self.style_message(label)

        label.setWordWrap(True)

        self.layout.addWidget(label)
        self.message_labels.append(label)

        if len(self.message_labels) > self.max_messages:
            old_label = self.message_labels.pop(0)
            self.remove_message(old_label)

        QTimer.singleShot(
            self.message_duration * 1000,
            lambda: self.fade_message(label)
        )


    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Escape:
            self.close()
        if event.key() == Qt.Key_Return:
            self.add_message(
                "TestUser",
                "This is a new test message."
            )


    def mousePressEvent(self, event):

        if self.locked:
            return

        if event.button() == Qt.LeftButton:
            pos = event.position().toPoint()

            if (
                pos.x() >= self.width() - self.resize_margin
                and pos.y() >= self.height() - self.resize_margin
            ):
                self.resizing = True
                return
            self.drag_position = (
                event.globalPosition().toPoint()
                - self.frameGeometry().topLeft()
            )


    def mouseMoveEvent(self, event):
        pos = event.position().toPoint()

        if not self.resizing:
            if (
                pos.x() >= self.width() - self.resize_margin
                and pos.y() >= self.height() - self.resize_margin
            ):
                self.setCursor(Qt.SizeFDiagCursor)
            else:
                self.unsetCursor()
        if self.resizing:
            pos = event.position().toPoint()

            new_width = max(200, pos.x())
            new_height = max(150, pos.y())

            self.resize(
                new_width,
                new_height
            )

            return

        if (
            event.buttons() & Qt.LeftButton
            and self.drag_position is not None
        ):
            self.move(
                event.globalPosition().toPoint()
                - self.drag_position
            )


    def mouseReleaseEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.drag_position = None
            self.resizing = False


    def fade_message(self, label):
        if label not in self.message_labels:
            return

        opacity = QGraphicsOpacityEffect(label)
        label.setGraphicsEffect(opacity)

        animation = QPropertyAnimation(opacity, b"opacity")
        animation.setDuration(self.fade_duration * 1000)
        animation.setStartValue(1.0)
        animation.setEndValue(0.0)

        self.animations.append(animation)

        animation.finished.connect(
            lambda: self.finish_fade(label, animation)
        )

        animation.start()


    def finish_fade(self, label, animation):
        self.remove_message(label)

        if animation in self.animations:
            self.animations.remove(animation)


    def remove_message(self, label):
        if label in self.message_labels:
            self.message_labels.remove(label)

        self.layout.removeWidget(label)
        label.deleteLater()


    def clear_chat(self):
        for label in self.message_labels[:]:
            self.remove_message(label)


    def style_message(self, label):
        color = QColor(self.background_color)
        alpha = int(self.opacity / 100 * 255)
        label.setFont(self.font_style)
        label.setStyleSheet(f"""
        color: {self.font_color};
        background-color: rgba(
        {color.red()},
        {color.green()},
        {color.blue()},
        {alpha});
        padding: 6px;
        """)


    def resizeEvent(self, event):
        self.resize_grip.move(
            self.width() - self.resize_grip.width(),
            self.height() - self.resize_grip.height()
        )

        super().resizeEvent(event)


    def toggle_lock(self):
        self.locked = not self.locked
        self.drag_position = None
        self.update_lock_display()


    def toggle_click_through(self):
        self.click_through = not self.click_through

        self.setWindowFlag(
            Qt.WindowTransparentForInput,
            self.click_through
        )

        self.show()

        print(f"Click-through: {self.click_through}")


    def update_lock_display(self):
        if self.locked:
            self.lock_action.setText("Unlock HUD")
            self.resize_grip.hide()
        else:
            self.lock_action.setText("Lock HUD")
            self.resize_grip.show()


    def test_hud(self):
        self.testing = not self.testing

        if self.testing:
            self.test_action.setText("Stop Test Mode")
            self.test_timer.start()
        else:
            self.test_action.setText("Test Mode")
            self.test_timer.stop()


    def send_test_message(self):
        sender, message = self.tester.send_message()
        self.add_message(sender, message)


    def update_settings(self, settings):
        x = settings["HUD_Position_Lock"].get("x", self.x())
        y = settings["HUD_Position_Lock"].get("y", self.y())
        width = settings["HUD_Position_Lock"].get("width", self.width())
        height = settings["HUD_Position_Lock"].get("height", self.height())
        self.move(x, y)
        self.resize(width, height)
        self.locked = settings["HUD_Position_Lock"].get("locked", False)
        self.update_lock_display()
        self.message_duration = settings.get("Message_Duration", self.message_duration)
        self.fade_duration = settings.get("Fade_Duration", self.fade_duration)
        self.max_messages = settings.get("Message_Quantity", self.max_messages)
        font = settings.get("Font", None)
        if font:
            self.font_style = self.create_font(
                font
            )
        self.font_color = settings.get("Font_Color", self.font_color)
        self.background_color = settings.get("Background_Color", self.background_color)
        self.opacity = settings.get("Opacity", self.opacity)

        for label in self.message_labels:
            self.style_message(label)


    def create_font(self, font_settings):
        font = QFont()
        font.setFamily(font_settings["Family"])
        font.setPointSize(font_settings["Size"])
        font.setWeight(
            QFont.Weight(font_settings["Weight"])
            )
        font.setItalic(font_settings["Italic"])
        font.setUnderline(font_settings["Underline"])
        return font

    def create_settings_dict(self):
        settings = {
            "x": self.x(),
            "y": self.y(),
            "width": self.width(),
            "height": self.height(),
            "locked": self.locked
        }

        return settings


    def closeEvent(self, event):
        self.settings_changed.emit(self.create_settings_dict())
        self.closed.emit()
        event.accept()
