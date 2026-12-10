from pathlib import Path

from PySide6 import QtGui
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QWidget

from BuiltUI.GeneralUserArgUI import Ui_GeneralUserArgForm
from Modules.CollapsibleBaseWidget import CollapsibleBaseWidget
from UILogic.ArgItem import ArgItem


class GeneralUserInputUI(CollapsibleBaseWidget):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.widget = Ui_GeneralUserArgForm()
        self.name = "General User Input"
        self.widget_type = "args"

        self.arg_items: list[ArgItem] = []

        self.setup_widget()
        self.setup_connections()

    def setup_widget(self) -> None:
        super().setup_widget()
        self.widget.setupUi(self.content)
        layout = self.widget.GeneralScrollAreaWidget.layout()
        if layout is not None:
            layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.collapsableWidget.set_title("General User Input")
        self.widget.ClearArgsButton.setIcon(QtGui.QIcon(str(Path("Icons/trash.svg"))))

    def setup_connections(self) -> None:
        self.widget.AddArgButton.clicked.connect(self.add_arg)
        self.widget.ClearArgsButton.clicked.connect(self.clear_args)

    def remove_arg(self, arg_item: ArgItem) -> None:
        layout = self.widget.GeneralScrollAreaWidget.layout()
        if layout is not None:
            layout.removeWidget(arg_item)
        self.arg_items.remove(arg_item)
        arg_item.deleteLater()

    def add_arg(self) -> None:
        self.arg_items.append(ArgItem(parent=None, arg_name="", arg_value=""))
        layout = self.widget.GeneralScrollAreaWidget.layout()
        if layout is not None:
            layout.addWidget(self.arg_items[-1])
        self.arg_items[-1].setParent(self.widget.GeneralScrollAreaWidget)
        self.arg_items[-1].delete_item.connect(self.remove_arg)

    def clear_args(self) -> None:
        while self.arg_items:
            self.remove_arg(self.arg_items[0])

    def save_args(self, args: dict) -> dict:
        args["general_user_input_args"] = {}
        for arg_item in self.arg_items:
            arg_name, arg_value = arg_item.get_arg()
            args["general_user_input_args"][arg_name] = arg_value
        return args

    def load_args(self, args: dict) -> None:
        self.clear_args()
        general_user_input_args: dict = args.get("general_user_input_args", {})
        for arg_name, arg_value in general_user_input_args.items():
            self.add_arg()
            self.arg_items[-1].set_arg(arg_name, str(arg_value))
