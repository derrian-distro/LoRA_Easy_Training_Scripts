import copy

from PySide6.QtCore import Qt, Signal, Slot
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QWidget

from BuiltUI.Anima.DatasetUI import Ui_DatasetForm
from Modules.CollapsibleBaseWidget import CollapsibleBaseWidget
from UILogic.Anima.DatasetSubUI import DatasetSubUI


class DatasetUI(CollapsibleBaseWidget):
    delete_item = Signal(object)

    def __init__(
        self, parent: QWidget | None = None, resolution: int = 1024, batch_size: int = 1
    ) -> None:
        super().__init__(parent)
        self.widget = Ui_DatasetForm()
        self.name = f"resolution: {resolution} - batch size: {batch_size}"
        self.widget_type = "dataset"

        self.args: dict = {"resolution": resolution, "batch_size": batch_size}

        self.subsets: list[DatasetSubUI] = []

        self.setup_widget()
        self.setup_connections()

    def setup_widget(self) -> None:
        super().setup_widget()
        self.widget.setupUi(self.content)
        self.widget.ClearSubsetsButton.setIcon(QIcon("Icons/trash.svg"))
        self.collapsableWidget.set_title(self.name)
        self.collapsableWidget.set_extra("remove")
        layout = self.widget.SubsetScrollAreaWidget.layout()
        if layout is not None:
            layout.setAlignment(Qt.AlignmentFlag.AlignTop)

    def setup_connections(self) -> None:
        if self.collapsableWidget.extra_elem is not None:
            self.collapsableWidget.extra_elem.clicked.connect(self.delete_clicked)
        self.widget.AddNewSubsetButton.clicked.connect(self.add_subset)
        self.widget.ClearSubsetsButton.clicked.connect(self.remove_all_subsets)

    # Sub-Dataset Args Section Start
    def remove_subset(self, subset: DatasetSubUI) -> None:
        layout = self.widget.SubsetScrollAreaWidget.layout()
        if layout is not None:
            layout.removeWidget(subset)
        self.subsets.remove(subset)
        subset.deleteLater()

    def add_subset(self) -> None:
        title = ""
        if self.widget.SubsetNameInput.text() == "":
            title = "New Dataset"
        else:
            title = self.widget.SubsetNameInput.text()
        self.subsets.append(DatasetSubUI(title=title))
        layout = self.widget.SubsetScrollAreaWidget.layout()
        if layout is not None:
            layout.addWidget(self.subsets[-1])
        self.subsets[-1].setParent(self.widget.SubsetScrollAreaWidget)
        self.subsets[-1].delete_item.connect(self.remove_subset)

    def remove_all_subsets(self) -> None:
        while self.subsets:
            self.remove_subset(self.subsets[0])

    # Sub-Dataset Args Section End
    def save_args(self, args: dict) -> dict:
        print("dataset", self.args)
        temp_args = copy.deepcopy(self.args)
        temp_args["subsets"] = []
        for subset in self.subsets:
            subset.save_args(temp_args)
        args["datasets"].append(temp_args)
        return args

    def load_args(self, args: dict) -> None:
        self.remove_all_subsets()
        for subset in args["subsets"]:
            self.add_subset()
            self.subsets[-1].set_title(subset.get("title", "New Dataset"))
            self.subsets[-1].load_args(subset)

    # slots
    @Slot()
    def delete_clicked(self) -> None:
        # TODO: make sure to add a confirm popup, as this will delete all subsets underneath this
        self.delete_item.emit(self)
