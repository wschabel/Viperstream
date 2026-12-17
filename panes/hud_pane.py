from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton
)

class HudPane(QWidget):
    def __init__(self):
        super().__init__()

        self.layout = QVBoxLayout(self)

        self.hud_title = QLabel(
            "HUD"
        )

        self.hud_button = QPushButton(
            "Start HUD"
        )

        self.layout.addWidget(
            self.hud_title
        )

        self.layout.addWidget(
            self.hud_button
        )

        self.layout.addStretch()
