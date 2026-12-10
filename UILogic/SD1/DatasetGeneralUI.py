from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QWidget

from BuiltUI.SD1.DatasetGeneralUI import Ui_DatasetForm
from Modules.BaseWidget import BaseWidget
from UILogic.ArgItem import ArgItem
from UILogic.SD1.DatasetSubUI import DatasetSubUI


class DatasetGeneralUI(BaseWidget):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.widget = Ui_DatasetForm()
        self.name = "Dataset General"
        self.widget_type = "dataset"

        self.args = {
            "enable_bucket": True,
            "batch_size": 1,
            "min_bucket_reso": 256,
            "max_bucket_reso": 1024,
        }

        self.dataset_args: list[ArgItem] = []
        self.datasets: list[DatasetSubUI] = []

        self.setup_widget()
        self.setup_connections()

    def setup_widget(self) -> None:
        super().setup_widget()
        self.widget.setupUi(self.content)
        layout = self.layout()
        if layout is not None:
            layout.addWidget(self.content)
        self.widget.DatasetGeneralSplitter.setCollapsible(1, False)
        self.widget.ClearAllDatasetsButton.setIcon(QIcon("Icons/trash.svg"))
        layout = self.widget.DatasetScrollAreaWidget.layout()
        if layout is not None:
            layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.widget.ClearGeneralDatasetButton.setIcon(
            QIcon(str(Path("Icons/trash.svg")))
        )
        layout = self.widget.GeneralDatasetScrollAreaWidget.layout()
        if layout is not None:
            layout.setAlignment(Qt.AlignmentFlag.AlignTop)

    def setup_connections(self) -> None:
        self.widget.BatchSizeInput.valueChanged.connect(
            lambda value: self.edit_arg("batch_size", value, optional=False)
        )
        self.widget.MinimumImageResolutionEnable.checkStateChanged.connect(
            self.toggle_minimum_image_resolution
        )
        self.widget.WidthResolutionInput.valueChanged.connect(
            lambda: self.toggle_minimum_image_resolution(
                self.widget.MinimumImageResolutionEnable.checkState()
            )
        )
        self.widget.HeightResolutionInput.valueChanged.connect(
            lambda: self.toggle_minimum_image_resolution(
                self.widget.MinimumImageResolutionEnable.checkState()
            )
        )
        self.widget.NoUpscaleEnable.toggled.connect(
            lambda state: self.edit_arg("bucket_no_upscale", state, optional=True)
        )
        self.widget.BucketResolutionMinInput.valueChanged.connect(
            lambda value: self.edit_arg("min_bucket_reso", value, optional=False)
        )
        self.widget.BucketResolutionMaxInput.valueChanged.connect(
            lambda value: self.edit_arg("max_bucket_reso", value, optional=False)
        )
        self.widget.AddNewDatasetButton.clicked.connect(self.add_dataset)
        self.widget.ClearAllDatasetsButton.clicked.connect(self.remove_all_datasets)
        self.widget.AddGeneralDatasetButton.clicked.connect(
            self.add_general_dataset_arg
        )
        self.widget.ClearGeneralDatasetButton.clicked.connect(
            self.remove_all_general_dataset_args
        )

    # Special Functions Section Start
    def toggle_minimum_image_resolution(self, state: Qt.CheckState) -> None:
        self.widget.WidthResolutionInput.setEnabled(state == Qt.CheckState.Checked)
        self.widget.HeightResolutionInput.setEnabled(state == Qt.CheckState.Checked)
        self.edit_arg(
            "skip_image_resolution",
            (
                ",".join(
                    [
                        str(self.widget.WidthResolutionInput.value()),
                        str(self.widget.HeightResolutionInput.value()),
                    ]
                )
                if state == Qt.CheckState.Checked
                else False
            ),
            optional=True,
        )

    # Special Functions Section End
    # Dataset Args Section Start
    def remove_dataset(self, dataset: DatasetSubUI) -> None:
        layout = self.widget.DatasetScrollAreaWidget.layout()
        if layout is not None:
            layout.removeWidget(dataset)
        self.datasets.remove(dataset)
        dataset.deleteLater()

    def add_dataset(self) -> None:
        title = ""
        if self.widget.DatasetNameInput.text() == "":
            title = "New Dataset"
        else:
            title = self.widget.DatasetNameInput.text()
        self.datasets.append(DatasetSubUI(title=title))
        layout = self.widget.DatasetScrollAreaWidget.layout()
        if layout is not None:
            layout.addWidget(self.datasets[-1])
        self.datasets[-1].setParent(self.widget.DatasetScrollAreaWidget)
        self.datasets[-1].delete_item.connect(self.remove_dataset)

    def remove_all_datasets(self) -> None:
        while self.datasets:
            self.remove_dataset(self.datasets[0])

    # Dataset Args Section End
    # General User Defined Dataset Args Section Start
    def remove_general_dataset_arg(self, arg_item: ArgItem) -> None:
        layout = self.widget.GeneralDatasetScrollAreaWidget.layout()
        if layout is not None:
            layout.removeWidget(arg_item)
        self.dataset_args.remove(arg_item)
        arg_item.deleteLater()

    def add_general_dataset_arg(self) -> None:
        self.dataset_args.append(ArgItem(parent=None, arg_name="", arg_value=""))
        layout = self.widget.GeneralDatasetScrollAreaWidget.layout()
        if layout is not None:
            layout.addWidget(self.dataset_args[-1])
        self.dataset_args[-1].setParent(self.widget.GeneralDatasetScrollAreaWidget)
        self.dataset_args[-1].delete_item.connect(self.remove_general_dataset_arg)

    def remove_all_general_dataset_args(self) -> None:
        while self.dataset_args:
            self.remove_general_dataset_arg(self.dataset_args[0])

    # General User Defined Dataset Args Section End

    def save_args(self, args: dict) -> dict:
        # Drop leftover keys from previous saves so subsets are not appended twice
        self.args.pop("datasets", None)
        self.args.pop("user_defined_dataset_args", None)
        temp_args: dict = self.args.copy()
        temp_args["datasets"] = []
        for dataset in self.datasets:
            dataset.save_args(temp_args)
        args["dataset_args"] = temp_args

        user_args: dict = {}
        for arg_item in self.dataset_args:
            arg_name, arg_value = arg_item.get_arg()
            user_args[arg_name] = arg_value
        temp_args["user_defined_dataset_args"] = user_args
        return args

    def load_args(self, args: dict) -> None:
        temp_args: dict = args.get("dataset_args", {})
        if temp_args is None:
            return

        self.widget.BatchSizeInput.setValue(temp_args.get("batch_size", 1))

        if temp_args.get("skip_image_resolution", False):
            dimensions = temp_args.get("skip_image_resolution", "").split(",")
            self.widget.WidthResolutionInput.setValue(int(dimensions[0]))
            self.widget.HeightResolutionInput.setValue(int(dimensions[1]))
            self.widget.MinimumImageResolutionEnable.setChecked(True)
        else:
            self.widget.WidthResolutionInput.setValue(512)
            self.widget.HeightResolutionInput.setValue(512)
            self.widget.MinimumImageResolutionEnable.setChecked(False)

        self.widget.NoUpscaleEnable.setChecked(
            temp_args.get("bucket_no_upscale", False)
        )

        self.widget.BucketResolutionMinInput.setValue(
            temp_args.get("min_bucket_reso", 256)
        )
        self.widget.BucketResolutionMaxInput.setValue(
            temp_args.get("max_bucket_reso", 1024)
        )

        self.remove_all_datasets()
        for dataset in temp_args.get("datasets", []):
            self.add_dataset()
            self.datasets[-1].set_title(dataset.get("title", "New Dataset"))
            self.datasets[-1].load_args(dataset)

        self.remove_all_general_dataset_args()
        user_args: dict = temp_args.get("user_defined_dataset_args", {})
        for arg_name, arg_value in user_args.items():
            self.add_general_dataset_arg()
            self.dataset_args[-1].set_arg(arg_name, str(arg_value))
