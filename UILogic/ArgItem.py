from pathlib import Path
from typing import Any

from PySide6 import QtGui
from PySide6.QtCore import Signal, Slot
from PySide6.QtWidgets import QWidget

from BuiltUI.ArgItem import Ui_ArgItemForm


class ArgItem(QWidget):
    delete_item = Signal(object)

    def __init__(
        self, parent: QWidget | None = None, arg_name: str = "", arg_value: str = ""
    ):
        super().__init__(parent)
        self.widget = Ui_ArgItemForm()
        self.arg_name = arg_name
        self.arg_value = arg_value
        self.setup_widget()
        self.setup_connections()

    def setup_widget(self) -> None:
        self.widget.setupUi(self)
        self.widget.ArgItemName.setText(self.arg_name)
        self.widget.ArgItemName.setPlaceholderText("Enter Arg Name")
        self.widget.ArgItemName.setToolTip("There is no error checking on this.")
        self.widget.ArgItemName.setMode("none")
        self.widget.ArgItemValue.setText(self.arg_value)
        self.widget.ArgItemValue.setPlaceholderText("Enter Arg Value")
        self.widget.ArgItemValue.setToolTip("There is no error checking on this.")
        self.widget.ArgItemValue.setMode("none")
        self.widget.ArgItemDeleteButton.setIcon(
            QtGui.QIcon(str(Path("Icons/trash.svg")))
        )

    def setup_connections(self) -> None:
        self.widget.ArgItemName.textChanged.connect(self.update_arg_name)
        self.widget.ArgItemValue.textChanged.connect(self.update_arg_value)
        self.widget.ArgItemDeleteButton.clicked.connect(self.delete_clicked)

    def update_arg_name(self, text: str) -> None:
        self.arg_name = text
        print(self.arg_name)

    def update_arg_value(self, text: str) -> None:
        self.arg_value = text
        print(self.arg_value)

    def get_arg(self) -> tuple[str, Any]:
        temp_value: Any = self.arg_value
        try:
            if self.arg_value.lower() == "true":
                temp_value = True
            elif self.arg_value.lower() == "false":
                temp_value = False
            elif int(self.arg_value):
                temp_value = int(self.arg_value)
        except ValueError:
            try:
                temp_value = float(self.arg_value)
            except ValueError:
                pass
        return self.arg_name, temp_value

    def set_arg(self, arg_name: str, arg_value: Any) -> None:
        self.arg_name = arg_name
        self.arg_value = str(arg_value)
        self.widget.ArgItemName.setText(self.arg_name)
        self.widget.ArgItemValue.setText(self.arg_value)

    @Slot()
    def delete_clicked(self) -> None:
        self.delete_item.emit(self)
