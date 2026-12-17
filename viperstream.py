import sys

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QStackedWidget,
    QLabel
)

from .hud.main import ViperHUD
from .tts.tts import TTS
from .panes.hud_pane import HudPane
from .panes.tts_pane import TtsPane
from .panes.settings_pane import SettingsPane
from .managers.viperstream_event_manager import EventManager


class ViperStream(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Viper Stream")
        self.resize(1500, 800)

        self.broadcaster_id = None
        self.event_manager = None

        self.hud_pane = HudPane()
        self.tts_pane = TtsPane()
        self.settings_pane = SettingsPane()
        self.settings_pane.hud_settings_changed.connect(
            self.update_hud_settings
        )

        self.settings_pane.tts_settings_changed.connect(
            self.update_tts_settings
        )

        self.settings_pane.general_settings_changed.connect(
            self.change_broadcaster
        )

        self.hud = None
        self.tts = None

        self.build_ui()


    def build_ui(self):
        self.main_layout = QVBoxLayout(self)

        # -------------------------
        # Broadcaster selector
        # -------------------------

        self.content_layout = QHBoxLayout()
        self.navigation_layout = QVBoxLayout()

        self.hud_page_button = QPushButton(
            "HUD"
        )

        self.hud_page_button.clicked.connect(
            self.reveal_hud_pane
        )

        self.tts_page_button = QPushButton(
            "TTS"
        )

        self.tts_page_button.clicked.connect(
            self.reveal_tts_pane
        )

        self.settings_page_button = QPushButton(
            "Settings"
        )

        self.settings_page_button.clicked.connect(
            self.reveal_settings_pane
        )

        self.navigation_layout.addWidget(
            self.hud_page_button
        )

        self.navigation_layout.addWidget(
            self.tts_page_button
        )

        self.navigation_layout.addWidget(
            self.settings_page_button
        )

        self.navigation_layout.addStretch()

        self.content_stack = QStackedWidget()

        self.content_layout.addLayout(
            self.navigation_layout
        )

        self.content_layout.addWidget(
            self.content_stack
        )

        self.main_layout.addLayout(
            self.content_layout
        )

        self.content_stack.addWidget(
            self.hud_pane
        )

        self.hud_pane.hud_button.clicked.connect(
            self.create_chat_hud
        )

        self.content_stack.addWidget(
            self.tts_pane
        )

        self.tts_pane.tts_button.clicked.connect(
            self.create_tts
        )

        self.content_stack.addWidget(
            self.settings_pane
        )

        self.label = QLabel("")

        self.main_layout.addWidget(
            self.label
        )

        self.change_broadcaster(self.settings_pane.settings["General_Settings"])


    def change_broadcaster(self, settings):
        self.broadcaster_id = settings.get(
            "Broadcaster_ID"
        )

        if self.broadcaster_id in ["0", "1"]:
            self.label.setText("Demonstration Mode")
        else:
            self.label.clear()

        if self.event_manager is not None:
            self.event_manager.stop()

        if self.broadcaster_id is None:
            self.event_manager = None
            return

        self.event_manager = EventManager(self.broadcaster_id)

        self.event_manager.event_received.connect(
            self.process_events
        )

        self.event_manager.start()


    def process_events(self, events):
        events_dict = {
            "chat_events": events.get("Chat", [])
        }

        for chat in events_dict["chat_events"]:
            username = chat["username"]
            message = chat["message"]

            if self.hud is not None:
                self.hud.receive_chat(
                    username,
                    message
                )

            if self.tts is not None:
                self.tts.receive_chat(
                    username,
                    message
                )


    def create_chat_hud(self):
        if self.broadcaster_id is None:
            return

        if self.hud is not None:
            return

        self.hud = ViperHUD(
            self.broadcaster_id
        )

        self.hud.closed.connect(
            self.hud_closed
        )

        self.update_hud_settings(self.settings_pane.settings["HUD_Settings"])

        self.hud.settings_changed.connect(
            self.update_settings_from_hud
        )


    def hud_closed(self):
        self.hud = None


    def create_tts(self):
        if self.broadcaster_id is None:
            return

        if self.tts is not None:
            return

        self.tts = TTS(
            self.broadcaster_id
        )

        self.tts.closed.connect(
            self.tts_closed
        )

        self.update_tts_settings(self.settings_pane.settings["TTS_Settings"])

        self.tts.show()


    def tts_closed(self):
        self.tts = None


    def reveal_tts_pane(self):
        self.content_stack.setCurrentWidget(
            self.tts_pane
        )


    def reveal_hud_pane(self):
        self.content_stack.setCurrentWidget(
            self.hud_pane
        )

    def reveal_settings_pane(self):
        self.content_stack.setCurrentWidget(
            self.settings_pane
        )


    def update_hud_settings(self, settings):
        if self.hud is None:
            return
        self.hud.update_settings(settings)


    def update_settings_from_hud(self, settings):
        self.settings_pane.settings["HUD_Settings"]["HUD_Position_Lock"] = settings


    def update_tts_settings(self, settings):
        if self.tts is None:
            return
        self.tts.change_voice(settings)


    def closeEvent(self, event):
        if self.event_manager is not None:
            self.event_manager.stop()
        if self.hud is not None:
            self.hud.close()
        if self.tts is not None:
            self.tts.close()
        self.settings_pane.save_settings()
        event.accept()



def main():
    try:
        app = QApplication(sys.argv)

        ui = ViperStream()
        ui.show()

        sys.exit(app.exec())

    except Exception: #pylint: disable=broad-exception-caught
        import traceback

        traceback.print_exc()

        input("\nPress Enter to close...")


if __name__ == "__main__":
    main()
