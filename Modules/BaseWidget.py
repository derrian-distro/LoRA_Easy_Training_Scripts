from pathlib import Path
from typing import Any, Literal

from PySide6.QtWidgets import QFileDialog, QVBoxLayout, QWidget

from Replacers.DragDropLineEdit import DragDropLineEdit


class BaseWidget(QWidget):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.content = QWidget()
        self.widget = None
        self.name = ""
        self.args = {}
        self.widget_type: Literal["args", "dataset"] | None = None

    def setup_widget(self) -> None:
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        self.setLayout(layout)

    def setup_connections(self) -> None:
        raise NotImplementedError("setup_connections method must be implemented")

    def set_folder_from_dialog(
        self, widget: DragDropLineEdit, title: str = "Select Folder"
    ) -> None:
        default_folder = widget.text()
        folder = QFileDialog.getExistingDirectory(self, title, default_folder)
        if not folder:
            return
        widget.setText(Path(folder).as_posix())

    def set_file_from_dialog(
        self,
        widget: DragDropLineEdit,
        title: str = "Select File",
        filter: str = "All Files",
    ) -> None:
        default_folder = Path(widget.text())
        if default_folder.suffix != "":
            default_folder = default_folder.parent
        extensions = (
            [f"*{ext}" for ext in widget.extensions]
            if widget.extensions is not None
            else []
        )
        file, _ = QFileDialog.getOpenFileName(
            self,
            title,
            dir=str(default_folder) if default_folder.exists() else "",
            filter=f"{filter} ({',,'.join(extensions)})",
        )
        if not file:
            return
        widget.setText(Path(file).as_posix())

    def edit_arg(self, arg_name: str, value: Any, optional: bool = False) -> None:
        if arg_name in self.args:
            del self.args[arg_name]
        if not optional:
            self.args[arg_name] = value
            print(self.args)
            return
        if value is False or value == 0 or value == "":
            print(self.args)
            return
        self.args[arg_name] = value
        print(self.args)

    # args just get added to the passed args dict then returned
    def save_args(self, args: dict) -> dict:
        raise NotImplementedError("save_args method must be implemented")

    def load_args(self, args: dict) -> None:
        raise NotImplementedError("load_args method must be implemented")
