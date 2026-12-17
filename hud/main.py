from PySide6.QtCore import QObject, Signal
from .chat_hud import ChatHUD


class ViperHUD(QObject):
    closed = Signal()
    settings_changed = Signal(dict)

    def __init__(self, caster_id):
        super().__init__()

        self.broadcaster_id = caster_id

        self.hud = ChatHUD()

        self.hud.settings_changed.connect(
            self.send_hud_related_settings
        )

        self.hud.closed.connect(
            self.hud_closed
        )

        self.hud.show()


    def receive_chat(self, username, message):
        self.hud.add_message(username, message)



    def update_settings(self, settings):
        self.hud.update_settings(settings)


    def send_hud_related_settings(self, settings):
        self.settings_changed.emit(settings)


    def hud_closed(self):
        self.closed.emit()


    def close(self):
        self.hud.close()
