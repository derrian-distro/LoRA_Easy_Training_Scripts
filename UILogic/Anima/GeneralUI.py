from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QWidget

from BuiltUI.Anima.GeneralUI import Ui_GeneralForm
from Modules.CollapsibleBaseWidget import CollapsibleBaseWidget


class GeneralUI(CollapsibleBaseWidget):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.widget = Ui_GeneralForm()
        self.name = "General"
        self.widget_type = "args"

        self.args = {
            "pretrained_model_name_or_path": "",
            "qwen3": "",
            "vae": "",
            "seed": 0,
            "max_train_epochs": 1,
        }

        self.setup_widget()
        self.setup_connections()

    def setup_widget(self) -> None:
        super().setup_widget()
        self.widget.setupUi(self.content)
        self.collapsableWidget.set_title("General Args")
        self.widget.BaseModelInput.setMode("file", extensions=[".safetensors"])
        self.widget.BaseModelSelector.setIcon(QIcon("Icons/folder.svg"))
        self.widget.QwenModelInput.setMode("file", extensions=[".safetensors"])
        self.widget.QwenModelSelector.setIcon(QIcon("Icons/folder.svg"))
        self.widget.VAEInput.setMode("file", extensions=[".safetensors"])
        self.widget.VAESelector.setIcon(QIcon("Icons/folder.svg"))

    def setup_connections(self) -> None:
        self.widget.BaseModelInput.textChanged.connect(
            lambda text: self.edit_arg(
                "pretrained_model_name_or_path", text, optional=False
            )
        )
        self.widget.BaseModelSelector.clicked.connect(
            lambda: self.set_file_from_dialog(
                self.widget.BaseModelInput,
                title="Select Base Model",
                filter="Model Files",
            )
        )

        self.widget.QwenModelInput.textChanged.connect(
            lambda text: self.edit_arg("qwen3", text, optional=False)
        )
        self.widget.QwenModelSelector.clicked.connect(
            lambda: self.set_file_from_dialog(
                self.widget.QwenModelInput,
                title="Select Qwen3 Model",
                filter="Model Files",
            )
        )

        self.widget.VAEInput.textChanged.connect(
            lambda text: self.edit_arg("vae", text, optional=True)
        )
        self.widget.VAESelector.clicked.connect(
            lambda: self.set_file_from_dialog(
                self.widget.VAEInput, title="Select VAE", filter="VAE Files"
            )
        )

        self.widget.NoHalfVaeToggle.checkStateChanged.connect(
            lambda state: self.edit_arg(
                "no_half_vae", state == Qt.CheckState.Checked, optional=True
            )
        )
        self.widget.SeedInput.valueChanged.connect(
            lambda value: self.edit_arg("seed", value, optional=False)
        )
        self.widget.MaxTrainSelector.currentIndexChanged.connect(
            self.update_max_train_args
        )
        self.widget.MaxTrainInput.valueChanged.connect(
            lambda: self.update_max_train_args(
                self.widget.MaxTrainSelector.currentIndex()
            )
        )

    def update_max_train_args(self, index: int) -> None:
        input = self.widget.MaxTrainInput.value()
        self.edit_arg("max_train_epochs", input if index == 0 else False, optional=True)
        self.edit_arg("max_train_steps", input if index == 1 else False, optional=True)

    # Special Functions Section End

    def save_args(self, args: dict) -> dict:
        args["general_args"] = self.args
        return args

    def load_args(self, args: dict) -> None:
        temp_args: dict = args.get("general_args", {})

        self.widget.BaseModelInput.setText(
            temp_args.get("pretrained_model_name_or_path", "")
        )
        self.widget.QwenModelInput.setText(temp_args.get("qwen3", ""))
        self.widget.VAEInput.setText(temp_args.get("vae", ""))
        self.widget.NoHalfVaeToggle.setChecked(temp_args.get("no_half_vae", False))
        self.widget.SeedInput.setValue(temp_args.get("seed", 0))

        index = 0
        if "max_train_steps" in temp_args:
            index = 1
            self.widget.MaxTrainInput.setValue(temp_args["max_train_steps"])
        else:
            self.widget.MaxTrainInput.setValue(temp_args.get("max_train_epochs", 1))
        self.widget.MaxTrainSelector.setCurrentIndex(index)
