import json
from pathlib import Path
import sys
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QTabWidget
)
from PySide6.QtCore import Signal
from .setting_tabs.hud_settings_tab import HUDSettingsTab
from .setting_tabs.tts_settings_tab import TTSSettingsTab
from .setting_tabs.general_settings_tab import GeneralSettingsTab

class SettingsPane(QWidget):
    hud_settings_changed = Signal(dict)
    tts_settings_changed = Signal(dict)
    general_settings_changed = Signal(dict)
    def __init__(self):
        super().__init__()

        self.settings = {
            "HUD_Settings": {
                "HUD_Position_Lock": {}
            },
            "TTS_Settings": {},
            "General_Settings": {},
        }

        if getattr(sys, "frozen", False):
            app_path = Path(sys.executable).parent
        else:
            app_path = Path(__file__).resolve().parent

        data_path = app_path / "data"

        self.settings_save_file = data_path / "viper_settings.json"

        data_path.mkdir(parents=True, exist_ok=True)

        self.layout = QVBoxLayout(self)
        self.tab_widget = QTabWidget(self)

        self.layout.addWidget(
            self.tab_widget
        )

        self.general_settings = GeneralSettingsTab()

        self.general_settings.settings_changed.connect(
            self.update_general_settings
        )

        self.tab_widget.addTab(
            self.general_settings,
            "General"
        )

        self.hud_settings = HUDSettingsTab()

        self.hud_settings.settings_changed.connect(
            self.update_hud_settings
        )

        self.tab_widget.addTab(
            self.hud_settings,
            "HUD"
        )

        self.tts_settings = TTSSettingsTab()

        self.tts_settings.settings_changed.connect(
            self.update_tts_settings
        )

        self.tab_widget.addTab(
            self.tts_settings,
            "TTS"
        )


        self.load_settings()


    def update_hud_settings(self, setting, value):
        if setting is None:
            return
        if setting not in ["Font", "Font_Color", "Background_Color"]:
            self.settings["HUD_Settings"][setting] = value

        elif setting in ["Font_Color", "Background_Color"]:
            self.settings["HUD_Settings"][setting] = value.name()

        elif setting == "Font":
            font = {
                "Family": value.family(),
                "Size": value.pointSize(),
                "Weight": value.weight().value,
                "Italic": value.italic(),
                "Underline": value.underline()
            }
            self.settings["HUD_Settings"][setting] = font

        self.hud_settings_changed.emit(
            self.settings["HUD_Settings"]
        )


    def update_tts_settings(self, settings):
        self.settings["TTS_Settings"] = settings
        self.tts_settings_changed.emit(
            self.settings["TTS_Settings"]
        )

    def update_general_settings(self, settings):
        self.settings["General_Settings"] = settings
        self.general_settings_changed.emit(
            self.settings["General_Settings"]
        )


    def save_settings(self):
        with open(self.settings_save_file, "w", encoding="utf-8") as f:
            json.dump(self.settings, f, indent=4)


    def load_settings(self):
        try:
            with open(self.settings_save_file, "r", encoding="utf-8") as f:
                self.settings = json.load(f)
                self.hud_settings.adjust_settings(self.settings["HUD_Settings"])
                self.tts_settings.adjust_settings(self.settings["TTS_Settings"])
                self.general_settings.adjust_settings(self.settings["General_Settings"])

        except FileNotFoundError:
            self.save_settings()
