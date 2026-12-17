import os
import sys
import queue
import threading

if sys.stdout is None:
    sys.stdout = open(os.devnull, "w")

if sys.stderr is None:
    sys.stderr = open(os.devnull, "w")


import sounddevice as sd

from PySide6.QtCore import QTimer, Signal
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QProgressBar,
)

class TTS(QWidget):
    closed = Signal()
    def __init__(self, caster_id):
        super().__init__()

        self.running = False
        self.broadcaster_id = caster_id

        # =========================================================
        # FETCHER / TTS STATE
        # =========================================================

        self.pipelines = {}

        self.voice_region = "a"
        self.voice_region_name = "American"

        self.voice = "af_heart"
        self.speed = 1.0

        self.american_voices = [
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
        ]

        self.british_voices = [
            "bf_alice",
            "bf_emma",
            "bf_isabella",
            "bf_lily",
            "bm_daniel",
            "bm_fable",
            "bm_george",
            "bm_lewis",
        ]

        # =========================================================
        # SPEECH THREAD
        # =========================================================

        self.speech_queue = queue.Queue()
        self.speech_thread = None

        # =========================================================
        # LOADING STATE
        # =========================================================

        self.loading_complete = threading.Event()
        self.loading_error = None
        self.loading_status = "Starting TTS..."

        # =========================================================
        # WINDOW
        # =========================================================

        self.setWindowTitle("Viper TTS")
        self.resize(300, 130)

        self.layout = QVBoxLayout(self)

        self.build_loading_ui()

        # Check loading status from Qt's event loop.
        self.loading_timer = QTimer(self)

        self.loading_timer.timeout.connect(
            self.check_loading
        )

        self.loading_timer.start(100)

        # Kokoro still initializes in another thread
        # because it takes too long for the GUI thread.
        self.loading_thread = threading.Thread(
            target=self.initialize_tts,
            daemon=True
        )

        self.loading_thread.start()


    # =============================================================
    # LOADING
    # =============================================================

    def build_loading_ui(self):
        self.loading_label = QLabel(
            "Loading TTS..."
        )

        self.layout.addWidget(
            self.loading_label
        )

        self.loading_bar = QProgressBar()

        # 0, 0 gives Qt an indeterminate/busy progress bar.
        self.loading_bar.setRange(0, 0)

        self.layout.addWidget(
            self.loading_bar
        )


    def initialize_tts(self):
        try:
            self.loading_status = (
                "Loading Kokoro..."
            )

            # Keep this import here.
            # It lets the Qt window appear before
            # the enormous Kokoro import happens.
            from kokoro import KPipeline

            self.loading_status = (
                "Loading American voice engine..."
            )

            self.pipelines["a"] = KPipeline(
                lang_code="a",
                repo_id="hexgrad/Kokoro-82M"
            )

            self.loading_status = (
                "Loading British voice engine..."
            )

            self.pipelines["b"] = KPipeline(
                lang_code="b",
                repo_id="hexgrad/Kokoro-82M"
            )

            self.loading_status = "TTS ready."

        except Exception as error:
            self.loading_error = error

        finally:
            self.loading_complete.set()


    def check_loading(self):
        self.loading_label.setText(
            self.loading_status
        )

        if not self.loading_complete.is_set():
            return

        self.loading_timer.stop()

        if self.loading_error is not None:
            self.loading_failed(
                self.loading_error
            )

            return

        self.finish_loading()


    def finish_loading(self):
        self.loading_label.deleteLater()
        self.loading_bar.deleteLater()

        self.build_main_ui()


    def loading_failed(self, error):
        self.loading_bar.deleteLater()

        self.resize(450, 180)

        self.loading_label.setText(
            "TTS failed to load.\n\n"
            f"{error}"
        )

        self.loading_label.setWordWrap(True)


    # =============================================================
    # MAIN UI
    # =============================================================

    def build_main_ui(self):
        self.resize(200, 200)

        self.button = QPushButton(
            "Start"
        )

        self.button.clicked.connect(
            self.run
        )

        self.layout.addWidget(
            self.button
        )


    # =============================================================
    # MESSAGE READING
    # =============================================================

    def receive_chat(self, username, message):
        if not self.running:
            return

        tts_message = f"{username} said {message}"

        print(tts_message)

        self.speech_queue.put(
            tts_message
        )


    # =============================================================
    # START / STOP
    # =============================================================

    def run(self):
        if self.running:
            return

        self.running = True

        self.button.setText(
            "Stop"
        )

        # Disconnect Start.
        self.button.clicked.disconnect()

        # Connect Stop.
        self.button.clicked.connect(
            self.stop
        )

        self.speech_thread = threading.Thread(
            target=self.speech_worker,
            daemon=True
        )

        self.speech_thread.start()


    def stop(self):
        self.running = False

        sd.stop()

        self.clear_speech_queue()

        self.button.setText(
            "Start"
        )

        self.button.clicked.disconnect()

        self.button.clicked.connect(
            self.run
        )


    # =============================================================
    # WINDOW CLOSE
    # =============================================================

    def closeEvent(self, event):
        self.running = False

        sd.stop()
        self.clear_speech_queue()

        self.closed.emit()

        event.accept()


    # =============================================================
    # SPEECH
    # =============================================================

    def speak(self, text):
        pipeline = self.pipelines[
            self.voice_region
        ]

        generator = pipeline(
            text,
            voice=self.voice,
            speed=self.speed
        )

        for _, _, audio in generator:
            if not self.running:
                break

            sd.play(
                audio,
                samplerate=24000
            )

            sd.wait()


    def speech_worker(self):
        while self.running:
            try:
                message = (
                    self.speech_queue.get(
                        timeout=0.5
                    )
                )

            except queue.Empty:
                continue

            try:
                if not self.running:
                    break

                print(
                    f"Speaking: {message}"
                )

                self.speak(
                    message
                )

            except Exception as error:
                print(
                    f"TTS error: {error}"
                )

            finally:
                self.speech_queue.task_done()


    def clear_speech_queue(self):
        while not self.speech_queue.empty():
            try:
                self.speech_queue.get_nowait()

                self.speech_queue.task_done()

            except queue.Empty:
                break


    # =============================================================
    # VOICE SETTINGS
    # =============================================================

    def change_voice(self, settings):
        self.voice_region_name = settings.get("Accent", "American")
        self.voice_region = settings.get("Pipeline", "a")
        self.voice = settings.get("Voice", "af_heart")


# =============================================================
# OPTIONAL STANDALONE TESTING
# =============================================================

if __name__ == "__main__":
    app = QApplication(sys.argv)

    tts = TTS(None)
    tts.show()

    sys.exit(app.exec())
