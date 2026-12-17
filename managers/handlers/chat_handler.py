class ChatHandler():
    def __init__(self):
        self.name = "Chat"

    def handle(self, event):
        if event["event_type"] != "chat.message.sent":
            return None

        data = event["data"]

        return {
            "username": data["sender"]["username"],
            "message": data["content"]
        }
