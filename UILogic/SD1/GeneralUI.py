from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QWidget

from BuiltUI.SD1.GeneralUI import Ui_GeneralForm
from Modules.CollapsibleBaseWidget import CollapsibleBaseWidget


class GeneralUI(CollapsibleBaseWidget):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.widget = Ui_GeneralForm()
        self.name = "General"
        self.widget_type = "args"

        self.args = {
            "pretrained_model_name_or_path": "",
            "resolution": "512,512",
            "seed": 0,
            "max_train_epochs": 1,
            "clip_skip": 2,
        }

        self.setup_widget()
        self.setup_connections()

    def setup_widget(self) -> None:
        super().setup_widget()
        self.widget.setupUi(self.content)
        self.collapsableWidget.set_title("General Args")
        self.widget.BaseModelInput.setMode("file", extensions=[".safetensors"])
        self.widget.BaseModelSelector.setIcon(QIcon("Icons/folder.svg"))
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
        self.widget.VAEEnable.checkStateChanged.connect(self.toggle_vae)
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
        self.widget.VParamSelector.currentIndexChanged.connect(self.update_v_param)
        self.widget.ResolutionInput.valueChanged.connect(
            lambda value: self.edit_arg(
                "resolution", f"{value},{value}", optional=False
            )
        )
        self.widget.MaxTrainSelector.currentIndexChanged.connect(
            self.update_max_train_args
        )
        self.widget.MaxTrainInput.valueChanged.connect(
            lambda: self.update_max_train_args(
                self.widget.MaxTrainSelector.currentIndex()
            )
        )
        self.widget.SeedInput.valueChanged.connect(
            lambda value: self.edit_arg("seed", value, optional=False)
        )
        self.widget.ClipSkipInput.valueChanged.connect(
            lambda value: self.edit_arg("clip_skip", value, optional=False)
        )

    # Special Functions Section Start
    def toggle_vae(self, state: Qt.CheckState) -> None:
        self.widget.VAEInput.setEnabled(state == Qt.CheckState.Checked)
        self.widget.VAESelector.setEnabled(state == Qt.CheckState.Checked)
        if state == Qt.CheckState.Checked:
            self.edit_arg("vae", self.widget.VAEInput.text(), optional=True)
            return
        self.edit_arg("vae", "", optional=True)

    def update_v_param(self, index: int) -> None:
        self.edit_arg("v_parameterization", index != 0, optional=True)
        self.edit_arg(
            "scale_v_pred_loss_like_noise_pred",
            not index < 2,
            optional=True,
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
        temp_args: dict | None = args.get("general_args", None)
        if temp_args is None:
            return
        # reset to defaults just in case

        self.widget.BaseModelInput.setText(
            temp_args.get("pretrained_model_name_or_path", "")
        )
        self.widget.VAEInput.setText(temp_args.get("vae", ""))
        self.widget.VAEEnable.setChecked(temp_args.get("vae", None) is not None)
        self.widget.NoHalfVaeToggle.setChecked(temp_args.get("no_half_vae", False))

        index = 0
        if "scale_v_pred_loss_like_noise_pred" in temp_args:
            index = 2
        elif "v_parameterization" in temp_args:
            index = 1
        self.widget.VParamSelector.setCurrentIndex(index)

        resolution = temp_args.get("resolution", "512,512").split(",")
        self.widget.ResolutionInput.setValue(int(resolution[0]))

        index = 0
        if "max_train_steps" in temp_args:
            index = 1
            self.widget.MaxTrainInput.setValue(temp_args["max_train_steps"])
        else:
            self.widget.MaxTrainInput.setValue(temp_args.get("max_train_epochs", 1))
        self.widget.MaxTrainSelector.setCurrentIndex(index)

        self.widget.SeedInput.setValue(temp_args.get("seed", 0))
        self.widget.ClipSkipInput.setValue(temp_args.get("clip_skip", 2))
