from pathlib import Path
from typing import Literal

from PySide6.QtCore import QTimer
from PySide6.QtGui import QDragEnterEvent, QDropEvent, QFocusEvent, Qt
from PySide6.QtWidgets import QLineEdit, QWidget


class DragDropLineEdit(QLineEdit):
    def __init__(
        self,
        parent: QWidget | None = None,
        name: str = "",
        mode: Literal["file", "folder", "none"] = "file",
        extensions: list[str] | None = None,
        auto_highlight: bool = False,
        allow_empty: bool = False,
    ) -> None:
        super().__init__(parent)
        self.mode = mode
        self.highlight = auto_highlight
        self.name = name
        self.allow_empty = allow_empty
        self.dirty = False
        self.setPlaceholderText(name)
        self.extensions = extensions
        self.setAcceptDrops(True)
        self.validation_thread = None
        self.skip_validation_check = False

    def dragEnterEvent(self, event: QDragEnterEvent) -> None:
        if event.mimeData().hasUrls() and self.mode != "none":
            event.acceptProposedAction()

    def dropEvent(self, event: QDropEvent) -> None:
        if self.mode == "none":
            return
        event.setDropAction(Qt.DropAction.CopyAction)
        event.acceptProposedAction()
        url = event.mimeData().urls()[0]
        if not url.isLocalFile():
            return
        path = Path(url.toLocalFile())
        if (
            path.is_dir()
            and self.mode != "folder"
            or path.is_file()
            and self.mode != "file"
        ):
            return
        if self.mode == "file":
            ext = path.suffix
            if not ext or (self.extensions and ext not in self.extensions):
                return
        self.setText(path.as_posix())

    def setName(self, name: str) -> None:
        self.name = name

    def setMode(
        self,
        mode: Literal["file", "folder", "none"],
        extensions: list[str] | None = None,
    ) -> None:
        self.mode = mode
        if extensions:
            self.extensions = extensions

    def setText(self, text: str | None) -> None:
        self.dirty = True
        return super().setText(text)

    def focusInEvent(self, event: QFocusEvent) -> None:
        if not self.highlight or len(self.text()) == 0:
            super().focusInEvent(event)
        else:
            QTimer.singleShot(0, self.selectAll)
