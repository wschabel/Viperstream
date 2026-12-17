from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QComboBox
)
from PySide6.QtCore import Signal


class TTSSettingsTab(QWidget):
    settings_changed = Signal(dict)
    def __init__(self):
        super().__init__()

        self.voices = {
            "a": [
                "af_heart",
                "af_bella",
                "af_nicole",
                "af_aoede",
                "af_kore",
                "af_sarah",
                "af_nova",
                "af_sky",
                "af_alloy",
                "af_jessica",
                "af_river",
                "am_adam",
                "am_echo",
                "am_eric",
                "am_fenrir",
                "am_liam",
                "am_michael",
                "am_onyx",
                "am_puck",
                "am_santa",
            ],

            "b": [
                "bf_alice",
                "bf_emma",
                "bf_isabella",
                "bf_lily",
                "bm_daniel",
                "bm_fable",
                "bm_george",
                "bm_lewis",
            ]
        }

        self.accents = {
            "American": self.voices["a"],
            "British": self.voices["b"]
        }

        self.layout = QVBoxLayout(self)

        self.layout.setSpacing(10)

        self.title = QLabel(
            "TTS Settings"
        )

        self.title.setStyleSheet(
            "font-size: 20px; font-weight: bold;"
        )

        self.layout.addWidget(
            self.title
        )

        self.voice_settings_title = QLabel(
            "Voice Settings"
        )

        self.voice_settings_title.setStyleSheet(
            "font-size: 16; font-weight: bold;"
        )

        self.layout.addWidget(
            self.voice_settings_title
        )

        self.voice_settings_layout = QHBoxLayout()

        self.voice_settings_layout.setSpacing(10)

        self.layout.addLayout(
            self.voice_settings_layout
        )

        self.region_label = QLabel(
            "Accent"
        )

        self.voice_settings_layout.addWidget(
            self.region_label
        )

        self.region_combobox = QComboBox()

        self.region_combobox.addItems(
            [key for key in self.accents]
        )

        self.region_combobox.setCurrentText(
            "American"
        )

        self.region_combobox.currentTextChanged.connect(
            self.set_region
        )

        self.voice_settings_layout.addWidget(
            self.region_combobox
        )

        self.voice_label = QLabel(
            "Voice"
        )

        self.voice_settings_layout.addWidget(
            self.voice_label
        )

        self.voice_combobox = QComboBox()

        self.voice_combobox.addItems(
            self.voices["a"]
        )

        self.voice_combobox.setCurrentText(
            self.voices["a"][0]
        )

        self.voice_combobox.currentTextChanged.connect(
            self.set_voice
        )

        self.voice_settings_layout.addWidget(
            self.voice_combobox
        )
        self.layout.addStretch()


    def set_region(self, region):
        current_voice = (
            self.voice_combobox.currentText()
        )
        self.voice_combobox.blockSignals(True)

        self.voice_combobox.clear()

        self.voice_combobox.addItems(self.accents[region])

        self.voice_combobox.setEditable(True)

        self.voice_combobox.setCurrentText(
            current_voice
        )

        self.voice_combobox.setEditable(False)

        self.voice_combobox.blockSignals(False)


    def set_voice(self, value):
        pipeline = None
        for key, voices in self.voices.items():
            if value in voices:
                pipeline = key
                break

        settings_dict = {
            "Accent": self.region_combobox.currentText(),
            "Pipeline": pipeline,
            "Voice": value
        }

        self.settings_changed.emit(settings_dict)


    def adjust_settings(self, settings):
        self.region_combobox.setCurrentText(
            f"{settings.get("Accent", self.region_combobox.currentText())}"
        )

        self.voice_combobox.setCurrentText(
            f"{settings.get("Voice", self.voice_combobox.currentText())}"
        )
