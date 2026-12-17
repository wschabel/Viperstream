from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QComboBox
)
from PySide6.QtCore import Signal

class GeneralSettingsTab(QWidget):
    settings_changed = Signal(dict)
    def __init__(self):
        super().__init__()

        self.broadcaster_id = None

        self.broadcasters = {}

        self.layout = QVBoxLayout(self)
        self.layout.setSpacing(10)

        self.title = QLabel(
            "General Settings"
        )

        self.title.setStyleSheet(
            "font-size: 20px; font-weight: bold;"
        )

        self.layout.addWidget(
            self.title
        )

        self.broadcaster_settings_label = QLabel(
            "Streamer"
        )

        self.broadcaster_settings_label.setStyleSheet(
            "font-size: 16px; font-weight: bold;"
        )

        self.layout.addWidget(
            self.broadcaster_settings_label
        )

        self.broadcaster_layout = QVBoxLayout()

        self.layout.addLayout(
            self.broadcaster_layout
        )

        self.broadcaster_dropdown = QComboBox()

        self.broadcaster_dropdown.currentTextChanged.connect(
            self.change_broadcaster
        )

        self.broadcaster_layout.addWidget(
            self.broadcaster_dropdown
        )

        self.load_broadcasters()

        self.layout.addStretch()



    def get_broadcasters(self):
        return {
            "0": {
                "username": "SampleBroadcaster"
            },
            "1": {
                "username": "SampleBroadcaster1"
            }

        }


    def load_broadcasters(self):
        self.broadcasters = self.get_broadcasters()

        self.broadcaster_dropdown.clear()

        for broadcaster_id, info in self.broadcasters.items():
            username = info.get(
                "username",
                broadcaster_id
            )

            self.broadcaster_dropdown.addItem(
                username,
                broadcaster_id
            )

        if self.broadcaster_dropdown.count() > 0:
            self.broadcaster_dropdown.setCurrentIndex(0)

            self.change_broadcaster()


    def change_broadcaster(self):
        broadcaster_id = (
            self.broadcaster_dropdown.currentData()
        )

        if broadcaster_id is None:
            self.broadcaster_id = None
            return

        self.broadcaster_id = str(
            broadcaster_id
        )

        username = self.broadcaster_dropdown.currentText()

        settings = {
            "Username": username,
            "Broadcaster_ID": self.broadcaster_id
        }

        self.settings_changed.emit(settings)


    def adjust_settings(self, settings):
        self.broadcaster_dropdown.setCurrentText(
            settings.get(
                "Username", self.broadcaster_dropdown.currentText()
                )
        )
