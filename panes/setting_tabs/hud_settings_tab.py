from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QSlider,
    QColorDialog,
    QFontDialog,
    QScrollArea
)
from PySide6.QtCore import Qt, Signal

from PySide6.QtGui import QColor, QFont

class HUDSettingsTab(QWidget):
    settings_changed = Signal(str, object)
    def __init__(self):
        super().__init__()

        self.main_layout = QVBoxLayout(self)

        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)

        self.scroll_content = QWidget()

        self.layout = QVBoxLayout(self.scroll_content)
        self.layout.setSpacing(10)

        self.scroll_area.setWidget(self.scroll_content)

        self.main_layout.addWidget(self.scroll_area)

        self.title = QLabel(
            "HUD Settings"
        )

        self.title.setStyleSheet(
            "font-size: 20px; font-weight: bold;"
        )

        self.layout.addWidget(
            self.title
        )

        self.duration_settings_title = QLabel(
            "Duration/Quantity Settings"
        )

        self.duration_settings_title.setStyleSheet(
            "font-size: 16px; font-weight: bold;"
        )

        self.layout.addWidget(
            self.duration_settings_title
        )

        self.duration_settings_layout = QVBoxLayout()

        self.layout.addLayout(
            self.duration_settings_layout
        )

        self.message_duration_label = QLabel(
            "Message Duration"
        )

        self.message_duration_slider = QSlider(
            Qt.Orientation.Horizontal
        )

        self.message_duration_slider.setRange(1, 60)

        self.message_duration_slider.setValue(30)

        self.message_duration_value = QLabel("30s")

        self.message_duration_slider.valueChanged.connect(
            self.update_message_duration
        )

        self.duration_settings_layout.addWidget(
            self.message_duration_label
        )

        self.duration_settings_layout.addWidget(
            self.message_duration_slider
        )

        self.duration_settings_layout.addWidget(
            self.message_duration_value
        )

        self.fade_duration_label = QLabel(
            "Fade Duration"
        )

        self.fade_duration_slider = QSlider(
            Qt.Orientation.Horizontal
        )

        self.fade_duration_slider.setRange(0, 10)

        self.fade_duration_slider.setValue(1)

        self.fade_duration_value = QLabel("1s")

        self.fade_duration_slider.valueChanged.connect(
            self.update_fade_duration
        )

        self.duration_settings_layout.addWidget(
            self.fade_duration_label
        )

        self.duration_settings_layout.addWidget(
            self.fade_duration_slider
        )

        self.duration_settings_layout.addWidget(
            self.fade_duration_value
        )

        self.message_quantity_label = QLabel(
            "Message Qty"
        )

        self.message_quantity_slider = QSlider(
            Qt.Orientation.Horizontal
        )

        self.message_quantity_slider.setRange(1, 30)

        self.message_quantity_slider.setValue(5)

        self.message_quantity_slider.valueChanged.connect(
            self.update_quantity
        )

        self.message_quantity_value = QLabel(
            "5"
        )

        self.duration_settings_layout.addWidget(
            self.message_quantity_label
        )

        self.duration_settings_layout.addWidget(
            self.message_quantity_slider
        )

        self.duration_settings_layout.addWidget(
            self.message_quantity_value
        )

        self.appearance_settings_label = QLabel(
            "Appearance Settings"
        )

        self.appearance_settings_label.setStyleSheet(
            "font-size: 16px; font-weight: bold"
        )

        self.appearance_settings_layout = QVBoxLayout()

        self.layout.addWidget(
            self.appearance_settings_label
        )

        self.layout.addLayout(
            self.appearance_settings_layout
        )

        self.font_settings = QFontDialog()

        self.font_settings.currentFontChanged.connect(
            self.font_changed
        )

        self.font_settings.setOption(
            QFontDialog.FontDialogOption.NoButtons,
            True
        )

        self.appearance_settings_layout.addWidget(
            self.font_settings
        )

        self.opacity_label = QLabel(
            "Opacity"
        )

        self.appearance_settings_layout.addWidget(
            self.opacity_label
        )

        self.opacity_slider = QSlider(
            Qt.Orientation.Horizontal
        )

        self.opacity_slider.setRange(0, 100)
        self.opacity_slider.setValue(100)

        self.opacity_slider.valueChanged.connect(
            self.update_opacity
        )

        self.appearance_settings_layout.addWidget(
            self.opacity_slider
        )

        self.opacity_value = QLabel(
            "100%"
        )

        self.appearance_settings_layout.addWidget(
            self.opacity_value
        )

        self.color_label = QLabel(
            "Color"
        )

        self.appearance_settings_layout.addWidget(
            self.color_label
        )

        self.color_layout = QHBoxLayout()

        self.appearance_settings_layout.addLayout(
            self.color_layout
        )

        self.font_color_layout = QVBoxLayout()

        self.color_layout.addLayout(
            self.font_color_layout
        )

        self.font_color_label = QLabel(
            "Font Color"
        )

        self.font_color_layout.addWidget(
            self.font_color_label
        )

        self.font_color_dialog = QColorDialog()

        self.font_color_dialog.currentColorChanged.connect(
            self.font_color_changed
        )

        self.font_color_dialog.setOption(
            QColorDialog.ColorDialogOption.NoButtons,
            True
        )

        self.font_color_layout.addWidget(
            self.font_color_dialog
        )

        self.background_color_layout = QVBoxLayout()

        self.color_layout.addLayout(
            self.background_color_layout
        )

        self.background_color_label = QLabel(
            "Background Color"
        )

        self.background_color_layout.addWidget(
            self.background_color_label
        )

        self.background_color_dialog = QColorDialog()

        self.background_color_dialog.currentColorChanged.connect(
            self.background_color_changed
        )

        self.background_color_dialog.setOption(
            QColorDialog.ColorDialogOption.NoButtons,
            True
        )

        self.background_color_layout.addWidget(
            self.background_color_dialog
        )

        self.layout.addStretch()


    def update_message_duration(self, value):
        self.message_duration_value.setText(
            f"{value}s"
        )
        self.settings_changed.emit("Message_Duration", value)


    def update_fade_duration(self, value):
        self.fade_duration_value.setText(
            f"{value}s"
        )

        self.settings_changed.emit("Fade_Duration", value)


    def update_quantity(self, value):
        self.message_quantity_value.setText(
            f"{value}"
        )

        self.settings_changed.emit("Message_Quantity", value)


    def update_opacity(self, value):
        self.opacity_value.setText(
            f"{value}%"
        )

        self.settings_changed.emit("Opacity", value)


    def font_color_changed(self, color):
        self.settings_changed.emit("Font_Color", color)


    def background_color_changed(self, color):
        self.settings_changed.emit("Background_Color", color)


    def font_changed(self, font):
        self.settings_changed.emit("Font", font)


    def adjust_settings(self, settings):
        self.message_duration_slider.setValue(
            settings.get("Message_Duration",self.message_duration_slider.value())
            )
        self.message_duration_value.setText(
            f"{settings.get('Message_Duration', self.message_duration_slider.value())}s"
            )

        self.fade_duration_slider.setValue(
            settings.get("Fade_Duration", self.fade_duration_slider.value())
            )
        self.fade_duration_value.setText(
            f"{settings.get('Fade_Duration', self.fade_duration_slider.value())}s"
            )

        self.message_quantity_slider.setValue(
            settings.get(
                "Message_Quantity", self.message_quantity_slider.value()
                )
        )

        self.message_quantity_value.setText(
            f"{settings.get(
                'Message_Quantity', self.message_quantity_slider.value()
            )}"
        )

        font_settings = settings.get("Font")

        if font_settings is not None:
            self.font_settings.setCurrentFont(
                self.create_font(font_settings)
            )

        self.opacity_slider.setValue(
            settings.get("Opacity", self.opacity_slider.value())
            )
        self.opacity_value.setText(
            f"{settings.get('Opacity', self.opacity_slider.value())}%"
            )

        font_color_setting = settings.get("Font_Color")

        if font_color_setting is not None:

            self.font_color_dialog.setCurrentColor(
                QColor(
                    font_color_setting
                    )
            )

        background_color_setting = settings.get("Background_Color")
        if background_color_setting is not None:
            self.background_color_dialog.setCurrentColor(
                QColor(
                    background_color_setting
                )
            )


    def create_font(self, font_settings):
        font = QFont()
        font.setFamily(font_settings["Family"])
        font.setPointSize(font_settings["Size"])
        font.setWeight(QFont.Weight(font_settings["Weight"]))
        font.setItalic(font_settings["Italic"])
        font.setUnderline(font_settings["Underline"])

        return font
