from pathlib import Path

from PySide6.QtCore import Qt, Signal, Slot
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QWidget

from BuiltUI.SD1.DatasetSubUI import Ui_DatasetSubForm
from Modules.CollapsibleBaseWidget import CollapsibleBaseWidget
from UILogic.ArgItem import ArgItem


class DatasetSubUI(CollapsibleBaseWidget):
    delete_item = Signal(object)

    def __init__(
        self, parent: QWidget | None = None, title: str = "Sub Dataset"
    ) -> None:
        super().__init__(parent)
        self.widget = Ui_DatasetSubForm()
        self.name = title
        self.widget_type = "dataset"

        self.args = {
            "image_dir": "",
            "num_repeats": 1,
            "caption_extension": ".txt",
            "resize_interpolation": "area",
            "title": title,
        }

        self.arg_items: list[ArgItem] = []

        self.setup_widget()
        self.setup_connections()

    def setup_widget(self) -> None:
        super().setup_widget()
        self.widget.setupUi(self.content)
        self.widget.TrainFolderSelector.setIcon(QIcon("Icons/folder.svg"))
        self.collapsableWidget.set_title(self.name)
        self.collapsableWidget.set_extra("remove")
        self.widget.TrainFolderInput.setMode("folder")
        layout = self.widget.DatasetArgScrollAreaWidget.layout()
        if layout is not None:
            layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.widget.ClearDatasetArgsButton.setIcon(QIcon(str(Path("Icons/trash.svg"))))

    def setup_connections(self) -> None:
        if self.collapsableWidget.extra_elem is not None:
            self.collapsableWidget.extra_elem.clicked.connect(self.delete_clicked)
        self.widget.TrainFolderInput.textChanged.connect(
            lambda text: self.edit_arg("image_dir", text, optional=False)
        )
        self.widget.TrainFolderSelector.clicked.connect(
            lambda: self.set_folder_from_dialog(self.widget.TrainFolderInput)
        )
        self.widget.NumRepeatsInput.valueChanged.connect(
            lambda value: self.edit_arg("num_repeats", value, optional=False)
        )
        self.widget.KeepTokensEnable.checkStateChanged.connect(self.toggle_keep_tokens)
        self.widget.KeepTokensInput.valueChanged.connect(
            lambda: self.toggle_keep_tokens(self.widget.KeepTokensEnable.checkState())
        )
        self.widget.CaptionExtensionSelector.currentTextChanged.connect(
            lambda text: self.edit_arg("caption_extension", text, optional=False)
        )
        self.widget.CaptionPrefixEnable.checkStateChanged.connect(
            self.toggle_caption_prefix
        )
        self.widget.CaptionPrefixInput.textChanged.connect(
            lambda: self.toggle_caption_prefix(
                self.widget.CaptionPrefixEnable.checkState()
            )
        )
        self.widget.CaptionSuffixEnable.checkStateChanged.connect(
            self.toggle_caption_suffix
        )
        self.widget.CaptionSuffixInput.textChanged.connect(
            lambda: self.toggle_caption_suffix(
                self.widget.CaptionSuffixEnable.checkState()
            )
        )
        self.widget.ShuffleCaptionsEnable.checkStateChanged.connect(
            lambda state: self.edit_arg(
                "shuffle_caption", state == Qt.CheckState.Checked, optional=True
            )
        )
        self.widget.WildcardEnable.checkStateChanged.connect(
            lambda state: self.edit_arg(
                "enable_wildcard", state == Qt.CheckState.Checked, optional=True
            )
        )
        self.widget.KeepTokensSeparatorEnable.checkStateChanged.connect(
            self.toggle_keep_tokens_separator
        )
        self.widget.KeepTokensSeparatorInput.textChanged.connect(
            lambda: self.toggle_keep_tokens_separator(
                self.widget.KeepTokensSeparatorEnable.checkState()
            )
        )
        self.widget.RandomCropEnable.checkStateChanged.connect(
            lambda state: self.edit_arg(
                "random_crop", state == Qt.CheckState.Checked, optional=True
            )
        )
        self.widget.ColorAugmentEnable.checkStateChanged.connect(
            lambda state: self.edit_arg(
                "color_aug", state == Qt.CheckState.Checked, optional=True
            )
        )
        self.widget.FlipAugmentEnable.checkStateChanged.connect(
            lambda state: self.edit_arg(
                "flip_aug", state == Qt.CheckState.Checked, optional=True
            )
        )
        self.widget.RegulationImagesEnable.checkStateChanged.connect(
            lambda state: self.edit_arg(
                "is_reg", state == Qt.CheckState.Checked, optional=True
            )
        )
        self.widget.CaptionDropoutRateEnable.checkStateChanged.connect(
            self.toggle_caption_dropout
        )
        self.widget.CaptionDropoutRateInput.valueChanged.connect(
            lambda: self.toggle_caption_dropout(
                self.widget.CaptionDropoutRateEnable.checkState()
            )
        )
        self.widget.CaptionTagDropoutRateEnable.checkStateChanged.connect(
            self.toggle_caption_tag_dropout
        )
        self.widget.CaptionTagDropoutRateInput.valueChanged.connect(
            lambda: self.toggle_caption_tag_dropout(
                self.widget.CaptionTagDropoutRateEnable.checkState()
            )
        )
        self.widget.CaptionDropoutEveryEnable.checkStateChanged.connect(
            self.toggle_caption_dropout_every
        )
        self.widget.CaptionDropoutEveryInput.valueChanged.connect(
            lambda: self.toggle_caption_dropout_every(
                self.widget.CaptionDropoutEveryEnable.checkState()
            )
        )
        self.widget.ResizeInterpolationSelector.currentIndexChanged.connect(
            self.update_resize_interpolation
        )
        self.widget.AddDatasetArgButton.clicked.connect(
            self.add_user_defined_dataset_arg
        )
        self.widget.ClearDatasetArgsButton.clicked.connect(
            self.remove_all_user_defined_dataset_args
        )

    # Special Functions Section Start
    def toggle_keep_tokens(self, state: Qt.CheckState) -> None:
        self.widget.KeepTokensInput.setEnabled(state == Qt.CheckState.Checked)
        self.edit_arg(
            "keep_tokens",
            (
                self.widget.KeepTokensInput.value()
                if state == Qt.CheckState.Checked
                else False
            ),
            optional=True,
        )

    def toggle_caption_prefix(self, state: Qt.CheckState) -> None:
        self.widget.CaptionPrefixInput.setEnabled(state == Qt.CheckState.Checked)
        self.edit_arg(
            "caption_prefix",
            (
                self.widget.CaptionPrefixInput.text()
                if state == Qt.CheckState.Checked
                else False
            ),
            optional=True,
        )

    def toggle_caption_suffix(self, state: Qt.CheckState) -> None:
        self.widget.CaptionSuffixInput.setEnabled(state == Qt.CheckState.Checked)
        self.edit_arg(
            "caption_suffix",
            (
                self.widget.CaptionSuffixInput.text()
                if state == Qt.CheckState.Checked
                else False
            ),
            optional=True,
        )

    def toggle_keep_tokens_separator(self, state: Qt.CheckState) -> None:
        self.widget.KeepTokensSeparatorInput.setEnabled(state == Qt.CheckState.Checked)
        self.edit_arg(
            "keep_tokens_separator",
            (
                self.widget.KeepTokensSeparatorInput.text()
                if state == Qt.CheckState.Checked
                else False
            ),
            optional=True,
        )

    def toggle_caption_dropout(self, state: Qt.CheckState) -> None:
        self.widget.CaptionDropoutRateInput.setEnabled(state == Qt.CheckState.Checked)
        self.edit_arg(
            "caption_dropout_rate",
            (
                self.widget.CaptionDropoutRateInput.value()
                if state == Qt.CheckState.Checked
                else False
            ),
            optional=True,
        )

    def toggle_caption_tag_dropout(self, state: Qt.CheckState) -> None:
        self.widget.CaptionTagDropoutRateInput.setEnabled(
            state == Qt.CheckState.Checked
        )
        self.edit_arg(
            "caption_tag_dropout_rate",
            (
                self.widget.CaptionTagDropoutRateInput.value()
                if state == Qt.CheckState.Checked
                else False
            ),
            optional=True,
        )

    def toggle_caption_dropout_every(self, state: Qt.CheckState) -> None:
        self.widget.CaptionDropoutEveryInput.setEnabled(state == Qt.CheckState.Checked)
        self.edit_arg(
            "caption_dropout_every_n_epochs",
            (
                self.widget.CaptionDropoutEveryInput.value()
                if state == Qt.CheckState.Checked
                else False
            ),
            optional=True,
        )

    def update_resize_interpolation(self, index: int) -> None:
        values = [
            "area",
            "lanczos",
            "nearest",
            "bilinear",
            "linear",
            "bicubic",
            "cubic",
        ]
        self.edit_arg("resize_interpolation", values[index], optional=False)

    # Special Functions Section End
    # User Defined Dataset Args Section Start
    def remove_user_defined_dataset_arg(self, arg_item: ArgItem) -> None:
        layout = self.widget.DatasetArgScrollAreaWidget.layout()
        if layout is not None:
            layout.removeWidget(arg_item)
        self.arg_items.remove(arg_item)
        arg_item.deleteLater()

    def add_user_defined_dataset_arg(self) -> None:
        self.arg_items.append(ArgItem(parent=None, arg_name="", arg_value=""))
        layout = self.widget.DatasetArgScrollAreaWidget.layout()
        if layout is not None:
            layout.addWidget(self.arg_items[-1])
        self.arg_items[-1].setParent(self.widget.DatasetArgScrollAreaWidget)
        self.arg_items[-1].delete_item.connect(self.remove_user_defined_dataset_arg)

    def remove_all_user_defined_dataset_args(self) -> None:
        while self.arg_items:
            self.remove_user_defined_dataset_arg(self.arg_items[0])

    # User Defined Dataset Args Section End

    def save_args(self, args: dict) -> dict:
        if "datasets" not in args:
            args["datasets"] = []
        user_args: dict = {}
        for arg_item in self.arg_items:
            arg_name, arg_value = arg_item.get_arg()
            user_args[arg_name] = arg_value
        temp_args = self.args.copy()
        temp_args["user_defined_dataset_args"] = user_args
        args["datasets"].append(temp_args)
        return args

    # the args here will be the args for this dataset
    def load_args(self, args: dict) -> None:
        self.widget.TrainFolderInput.setText(args.get("image_dir", ""))

        self.widget.NumRepeatsInput.setValue(args.get("num_repeats", 1))

        self.widget.KeepTokensInput.setValue(args.get("keep_tokens", 1))
        self.widget.KeepTokensEnable.setChecked(bool(args.get("keep_tokens", False)))

        index = 0
        if args.get("caption_extension", ".txt") != ".txt":
            index = 1
        self.widget.CaptionExtensionSelector.setCurrentIndex(index)

        self.widget.CaptionPrefixInput.setText(args.get("caption_prefix", ""))
        self.widget.CaptionPrefixEnable.setChecked(
            bool(args.get("caption_prefix", False))
        )

        self.widget.CaptionSuffixInput.setText(args.get("caption_suffix", ""))
        self.widget.CaptionSuffixEnable.setChecked(
            bool(args.get("caption_suffix", False))
        )

        self.widget.ShuffleCaptionsEnable.setChecked(args.get("shuffle_caption", False))
        self.widget.WildcardEnable.setChecked(args.get("enable_wildcard", False))

        self.widget.KeepTokensSeparatorInput.setText(
            args.get("keep_tokens_separator", "")
        )
        self.widget.KeepTokensSeparatorEnable.setChecked(
            bool(args.get("keep_tokens_separator", False))
        )

        self.widget.RandomCropEnable.setChecked(args.get("random_crop", False))
        self.widget.ColorAugmentEnable.setChecked(args.get("color_aug", False))
        self.widget.FlipAugmentEnable.setChecked(args.get("flip_aug", False))
        self.widget.RegulationImagesEnable.setChecked(args.get("is_reg", False))

        self.widget.CaptionDropoutRateInput.setValue(
            args.get("caption_dropout_rate", 0)
        )
        self.widget.CaptionDropoutRateEnable.setChecked(
            bool(args.get("caption_dropout_rate", False))
        )

        self.widget.CaptionDropoutEveryInput.setValue(
            args.get("caption_dropout_every_n_epochs", 0)
        )
        self.widget.CaptionDropoutEveryEnable.setChecked(
            bool(args.get("caption_dropout_every_n_epochs", False))
        )

        self.widget.CaptionTagDropoutRateInput.setValue(
            args.get("caption_tag_dropout_rate", 0)
        )
        self.widget.CaptionTagDropoutRateEnable.setChecked(
            bool(args.get("caption_tag_dropout_rate", False))
        )

        index = 0
        modes = ["area", "lanczos", "nearest", "bilinear", "linear", "bicubic", "cubic"]
        for i, mode in enumerate[str](modes):
            if mode == args.get("resize_interpolation", "area"):
                index = i
                break
        self.widget.ResizeInterpolationSelector.setCurrentIndex(index)

        self.remove_all_user_defined_dataset_args()
        user_args: dict = args.get("user_defined_dataset_args", {})
        for arg_name, arg_value in user_args.items():
            self.add_user_defined_dataset_arg()
            self.arg_items[-1].set_arg(arg_name, str(arg_value))

    def set_title(self, title: str) -> None:
        self.name = title
        self.args["title"] = title
        self.collapsableWidget.set_title(title)

    @Slot()
    def delete_clicked(self) -> None:
        self.delete_item.emit(self)
