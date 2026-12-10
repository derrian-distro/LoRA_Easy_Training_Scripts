import copy

from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QMessageBox, QWidget

from BuiltUI.Anima.DatasetGeneralUI import Ui_DatasetForm
from Modules.BaseWidget import BaseWidget
from UILogic.Anima.DatasetUI import DatasetUI
from UILogic.ArgItem import ArgItem


class DatasetGeneralUI(BaseWidget):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.widget = Ui_DatasetForm()
        self.name = "Dataset General"
        self.widget_type = "dataset"

        self.args = {
            "enable_bucket": True,
            "min_bucket_reso": 512,
            "max_bucket_reso": 2048,
            "bucket_reso_steps": 64,
        }

        self.dataset_general_arg_items: list[ArgItem] = []
        self.datasets: list[DatasetUI] = []

        self.setup_widget()
        self.setup_connections()

    def setup_widget(self) -> None:
        super().setup_widget()
        self.widget.setupUi(self.content)
        layout = self.layout()
        if layout is not None:
            layout.addWidget(self.content)
        self.widget.splitter.setCollapsible(1, False)
        layout = self.widget.DatasetScrollAreaWidget.layout()
        if layout is not None:
            layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.widget.ClearDatasetsButton.setIcon(QIcon("Icons/trash.svg"))
        layout = self.widget.GeneralDatasetScrollAreaWidget.layout()
        if layout is not None:
            layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.widget.ClearGeneralDatasetButton.setIcon(QIcon("Icons/trash.svg"))

    def setup_connections(self) -> None:
        self.widget.MinimumImageResolutionEnable.checkStateChanged.connect(
            self.toggle_minimum_image_resolution
        )
        self.widget.MinimumWidthResolutionInput.valueChanged.connect(
            self.update_minimum_image_resolution
        )
        self.widget.MinimumHeightResolutionInput.valueChanged.connect(
            self.update_minimum_image_resolution
        )
        self.widget.BucketResolutionMinInput.valueChanged.connect(
            lambda value: self.edit_arg("min_bucket_reso", value)
        )
        self.widget.BucketResolutionMaxInput.valueChanged.connect(
            lambda value: self.edit_arg("max_bucket_reso", value)
        )
        self.widget.NoUpscaleEnable.checkStateChanged.connect(
            lambda state: self.edit_arg(
                "bucket_no_upscale", state == Qt.CheckState.Checked, optional=True
            )
        )
        self.widget.BucketResolutionStepInput.valueChanged.connect(
            lambda value: self.edit_arg("bucket_reso_steps", value, optional=False)
        )
        self.widget.CreateDatasetButton.clicked.connect(
            lambda: self.add_dataset(-1, -1)
        )
        self.widget.ClearDatasetsButton.clicked.connect(self.remove_all_datasets)
        self.widget.AddGeneralDatasetButton.clicked.connect(
            self.add_dataset_general_arg
        )
        self.widget.ClearGeneralDatasetButton.clicked.connect(
            self.remove_all_dataset_general_args
        )

    # Special Function Section Start
    def toggle_minimum_image_resolution(self, state: Qt.CheckState) -> None:
        self.widget.MinimumWidthResolutionInput.setEnabled(
            state == Qt.CheckState.Checked
        )
        self.widget.MinimumHeightResolutionInput.setEnabled(
            state == Qt.CheckState.Checked
        )
        self.edit_arg(
            "skip_image_resolution",
            (
                ",".join(
                    [
                        str(self.widget.MinimumWidthResolutionInput.value()),
                        str(self.widget.MinimumHeightResolutionInput.value()),
                    ]
                )
                if state == Qt.CheckState.Checked
                else False
            ),
            optional=True,
        )

    def update_minimum_image_resolution(self) -> None:
        self.edit_arg(
            "skip_image_resolution",
            (
                ",".join(
                    [
                        str(self.widget.MinimumWidthResolutionInput.value()),
                        str(self.widget.MinimumHeightResolutionInput.value()),
                    ]
                )
            ),
        )

    # Special Functions Section End
    # Dataset Args Section Start
    def remove_dataset(self, dataset: DatasetUI) -> None:
        layout = self.widget.DatasetScrollAreaWidget.layout()
        if layout is not None:
            layout.removeWidget(dataset)
        self.datasets.remove(dataset)
        dataset.deleteLater()

    def add_dataset(self, resolution: int = -1, batch_size: int = -1) -> None:
        if resolution == -1:
            resolution = self.widget.ResolutionInput.value()
        if batch_size == -1:
            batch_size = self.widget.BatchSizeInput.value()
        for dataset in self.datasets:
            if (
                dataset.args["resolution"] == resolution
                and dataset.args["batch_size"] == batch_size
            ):
                QMessageBox.warning(
                    self,
                    "Dataset Already Exists",
                    "A dataset with the same resolution and batch size already exists.",
                )
                return
        self.datasets.append(
            DatasetUI(
                parent=self.widget.DatasetScrollAreaWidget,
                resolution=resolution,
                batch_size=batch_size,
            )
        )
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
    def remove_dataset_general_arg(self, arg_item: ArgItem) -> None:
        layout = self.widget.GeneralDatasetScrollAreaWidget.layout()
        if layout is not None:
            layout.removeWidget(arg_item)
        self.dataset_general_arg_items.remove(arg_item)
        arg_item.deleteLater()

    def add_dataset_general_arg(self) -> None:
        self.dataset_general_arg_items.append(
            ArgItem(parent=None, arg_name="", arg_value="")
        )
        layout = self.widget.GeneralDatasetScrollAreaWidget.layout()
        if layout is not None:
            layout.addWidget(self.dataset_general_arg_items[-1])
        self.dataset_general_arg_items[-1].setParent(
            self.widget.GeneralDatasetScrollAreaWidget
        )
        self.dataset_general_arg_items[-1].delete_item.connect(
            self.remove_dataset_general_arg
        )

    def remove_all_dataset_general_args(self) -> None:
        while self.dataset_general_arg_items:
            self.remove_dataset_general_arg(self.dataset_general_arg_items[0])

    # General User Defined Dataset Args Section End

    def save_args(self, args: dict) -> dict:
        temp_args = copy.deepcopy(self.args)
        temp_args.pop("dataset_args", None)
        temp_args["datasets"] = []
        for dataset in self.datasets:
            dataset.save_args(temp_args)

        user_args = {}
        for arg_item in self.dataset_general_arg_items:
            arg_name, arg_value = arg_item.get_arg()
            user_args[arg_name] = arg_value
        temp_args["user_defined_dataset_args"] = user_args

        args["dataset_args"] = temp_args
        return args

    def load_args(self, args: dict) -> None:
        temp_args: dict = args.get("dataset_args", {})
        if temp_args is None:
            return

        if temp_args.get("skip_image_resolution", False):
            dimensions = temp_args.get("skip_image_resolution", "").split(",")
            self.widget.MinimumWidthResolutionInput.setValue(int(dimensions[0]))
            self.widget.MinimumHeightResolutionInput.setValue(int(dimensions[1]))
            self.widget.MinimumImageResolutionEnable.setChecked(True)
        else:
            self.widget.MinimumWidthResolutionInput.setValue(1024)
            self.widget.MinimumHeightResolutionInput.setValue(1024)
            self.widget.MinimumImageResolutionEnable.setChecked(False)

        self.widget.BucketResolutionMinInput.setValue(
            temp_args.get("min_bucket_reso", 512)
        )
        self.widget.BucketResolutionMaxInput.setValue(
            temp_args.get("max_bucket_reso", 2048)
        )
        self.widget.NoUpscaleEnable.setChecked(
            temp_args.get("bucket_no_upscale", False)
        )

        self.widget.BucketResolutionStepInput.setValue(
            temp_args.get("bucket_reso_steps", 64)
        )

        self.remove_all_datasets()
        for dataset in temp_args.get("datasets", []):
            self.add_dataset(
                resolution=dataset.get("resolution", 1024),
                batch_size=dataset.get("batch_size", 1),
            )
            self.datasets[-1].load_args(dataset)

        self.remove_all_dataset_general_args()
        user_args: dict = temp_args.get("user_defined_dataset_args", {})
        for arg_name, arg_value in user_args.items():
            self.add_dataset_general_arg()
            self.dataset_general_arg_items[-1].set_arg(arg_name, arg_value)
