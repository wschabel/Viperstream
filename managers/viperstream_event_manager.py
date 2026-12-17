import requests
from PySide6.QtCore import QObject, Signal, QTimer
from .handlers.chat_handler import ChatHandler
from ..config.credentials_example import SAMPLE_CREDS
from ..hud.testmessages import TestMessages


class EventManager(QObject):
    event_received = Signal(dict)
    def __init__(self, broadcaster_id):
        super().__init__()
        self.broadcaster_id = broadcaster_id
        self.handlers = [
            ChatHandler(),
            ]
        self.event_url = "https://www.williamschabel.com/kick_v2/events.php"

        self.timer = QTimer(self)

        if self.broadcaster_id in ["0", "1"]:
            self.timer.setInterval(10000)
        else:
            self.timer.setInterval(2000)
        self.timer.timeout.connect(self.process_events)
        self.test_messages = TestMessages()


    def start(self):
        self.timer.start()


    def stop(self):
        self.timer.stop()


    def get_events(self):
        if self.broadcaster_id not in ["0", "1"]:
            headers = {
                "Authorization": f"Bearer {SAMPLE_CREDS['BOT_SECRET']}"
            }

            response = requests.get(
                self.event_url,
                headers=headers,
                params={
                    "broadcaster_id": self.broadcaster_id
                },
                timeout=10
            )

            response.raise_for_status()

            return response.json()
        else:
            username, message = self.test_messages.send_message()

            return [
                {
                    "id": 0,
                    "event": {
                        "event_type": "chat.message.sent",
                        "data": {
                            "sender": {
                                "username": username
                            },
                            "content": message
                        }
                    }
                }
            ]


    def ack_events(self, event_ids):
        if self.broadcaster_id in ["0", "1"] or not event_ids:
            return

        headers = {
            "Authorization": f"Bearer {SAMPLE_CREDS['BOT_SECRET']}"
        }

        response = requests.post(
            self.event_url,
            headers=headers,
            json={
                "broadcaster_id": self.broadcaster_id,
                "event_ids": event_ids
            },
            timeout=10
        )

        response.raise_for_status()


    def process_events(self):
        results = {}
        event_ids = []
        events = self.get_events()
        if events:
            for queued_event in events:
                event = queued_event["event"]
                for handler in self.handlers:
                    result = handler.handle(event)
                    if result is not None:
                        if handler.name in results:
                            results[handler.name].append(result)
                        else:
                            results[handler.name] = [result]
                event_ids.append(queued_event["id"])

            if results:
                self.event_received.emit(results)

            self.ack_events(event_ids)


if __name__ == "__main__":
    event_manager = EventManager("1845512")
    event_manager.process_events()
