from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton
)

class TtsPane(QWidget):
    def __init__(self):
        super().__init__()

        self.layout = QVBoxLayout(self)

        self.tts_title = QLabel(
            "TTS"
        )

        self.tts_button = QPushButton(
            "Start TTS"
        )

        self.layout.addWidget(
            self.tts_title
        )

        self.layout.addWidget(
            self.tts_button
        )

        self.layout.addStretch()
