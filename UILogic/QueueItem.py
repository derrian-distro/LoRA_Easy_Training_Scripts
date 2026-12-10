from pathlib import Path

from PySide6.QtCore import QSize, Qt, Signal, Slot
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QHBoxLayout, QLabel, QPushButton, QWidget

ICON_SIZE = 16


class QueueItem(QPushButton):
    load_item = Signal(object)

    def __init__(
        self, parent: QWidget | None = None, toml_path: Path = Path(""), name: str = ""
    ) -> None:
        super().__init__(parent)
        self.toml_path = toml_path
        self.name = name
        super().clicked.connect(self._on_clicked)

        # Don't use QPushButton.setIcon()/setText() here. Qt treats those as one
        # content block, so the icon and label cannot be aligned independently.
        icon_size = QSize(ICON_SIZE, ICON_SIZE)

        self._icon_pixmap = QIcon("Icons/chevron-right.svg").pixmap(icon_size)
        self.icon_label = QLabel(self)
        self.icon_label.setPixmap(self._icon_pixmap)
        self.icon_label.setFixedSize(icon_size)
        self.icon_label.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)

        self.text_label = QLabel(name, self)
        self.text_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.text_label.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)

        # Same width as the icon so the name stays centered in the full button,
        # not in the leftover space after the icon.
        spacer = QWidget(self)
        spacer.setFixedWidth(ICON_SIZE)
        spacer.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(4, 0, 4, 0)
        layout.setSpacing(0)
        layout.addWidget(self.icon_label)
        layout.addWidget(self.text_label, 1)
        layout.addWidget(spacer)

    def set_icon_visible(self, visible: bool) -> None:
        # Keep the label in the layout so the name stays centered; only the pixmap is toggled.
        if visible:
            self.icon_label.setPixmap(self._icon_pixmap)
        else:
            self.icon_label.clear()

    @Slot()
    def _on_clicked(self) -> None:
        self.load_item.emit(self)

    def __str__(self) -> str:
        return self.name

    def set_name(self, name: str) -> None:
        self.name = name
        self.text_label.setText(name)

    def set_toml_path(self, toml_path: Path) -> None:
        self.toml_path = toml_path
