from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QWidget

from BuiltUI.SDXL.OutputUI import Ui_OutputForm
from Modules.CollapsibleBaseWidget import CollapsibleBaseWidget


class OutputUI(CollapsibleBaseWidget):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.widget = Ui_OutputForm()
        self.name = "Output"
        self.widget_type = "args"

        self.args = {
            "output_dir": "",
            "output_name": "",
            "save_every_n_epochs": 1,
        }

        self.setup_widget()
        self.setup_connections()

    def setup_widget(self) -> None:
        super().setup_widget()
        self.widget.setupUi(self.content)
        self.collapsableWidget.set_title("Output Args")
        self.widget.ModelOutputPathInput.setMode("folder")
        self.widget.ModelOutputPathSelector.setIcon(QIcon("Icons/folder.svg"))
        self.widget.SamplePromptFileInput.setMode("file", extensions=[".txt"])
        self.widget.SamplePromptFileSelector.setIcon(QIcon("Icons/folder.svg"))
        self.widget.LoggingOutputFolderInput.setMode("folder")
        self.widget.LoggingOutputFolderSelector.setIcon(QIcon("Icons/folder.svg"))

    def setup_connections(self) -> None:
        self.widget.ModelOutputPathInput.textChanged.connect(
            lambda text: self.edit_arg("output_dir", text, optional=False)
        )
        self.widget.ModelOutputPathSelector.clicked.connect(
            lambda: self.set_folder_from_dialog(self.widget.ModelOutputPathInput)
        )
        self.widget.OutputBaseNameInput.textChanged.connect(
            lambda text: self.edit_arg("output_name", text, optional=False)
        )
        self.widget.SaveEachInput.valueChanged.connect(
            lambda: self.update_save_each(self.widget.SaveEachSelector.currentIndex())
        )
        self.widget.SaveEachSelector.currentIndexChanged.connect(self.update_save_each)
        self.widget.SaveStateSelector.currentIndexChanged.connect(
            self.update_save_state
        )
        self.widget.SampleGroupBox.toggled.connect(self.toggle_sample)
        self.widget.SamplePromptFileInput.textChanged.connect(
            lambda text: self.edit_arg("sample_prompts", text, optional=False)
        )
        self.widget.SamplePromptFileSelector.clicked.connect(
            lambda: self.set_file_from_dialog(self.widget.SamplePromptFileInput)
        )
        self.widget.SamplerSelector.currentIndexChanged.connect(self.update_sampler)
        self.widget.SampleFirstStepEnable.toggled.connect(
            lambda state: self.edit_arg("sample_at_first", state, optional=True)
        )
        self.widget.SampleEveryInput.valueChanged.connect(
            lambda: self.update_sample_every(
                self.widget.SampleEverySelector.currentIndex()
            )
        )
        self.widget.SampleEverySelector.currentIndexChanged.connect(
            self.update_sample_every
        )
        self.widget.ValidationGroupBox.toggled.connect(self.toggle_validate)
        self.widget.ValidateEveryInput.valueChanged.connect(
            lambda: self.update_validate_every(
                self.widget.ValidateEverySelector.currentIndex()
            )
        )
        self.widget.ValidateEverySelector.currentIndexChanged.connect(
            self.update_validate_every
        )
        self.widget.ValidationStepsInput.valueChanged.connect(
            lambda: self.edit_arg(
                "max_validation_steps",
                self.widget.ValidationStepsInput.value(),
                optional=False,
            )
        )
        self.widget.ValidationSeedInput.valueChanged.connect(
            lambda: self.edit_arg(
                "validation_seed",
                self.widget.ValidationSeedInput.value(),
                optional=False,
            )
        )
        self.widget.LoggingGroupBox.toggled.connect(self.toggle_logging)
        self.widget.LoggingOutputFolderInput.textChanged.connect(
            lambda text: self.edit_arg("logging_dir", text, optional=False)
        )
        self.widget.LoggingOutputFolderSelector.clicked.connect(
            lambda: self.set_folder_from_dialog(self.widget.LoggingOutputFolderInput)
        )
        self.widget.LogNamePrefixInput.textChanged.connect(
            lambda text: self.edit_arg("log_prefix", text, optional=False)
        )
        self.widget.LogToolSelector.currentIndexChanged.connect(self.update_log_tool)
        self.widget.WandbRunNameInput.textChanged.connect(
            lambda text: self.edit_arg("wandb_run_name", text, optional=False)
        )
        self.widget.WandbAPIKeyInput.textChanged.connect(
            lambda text: self.edit_arg("wandb_api_key", text, optional=False)
        )

    # Special Functions Section Start
    def update_save_each(self, index: int) -> None:
        input = self.widget.SaveEachInput.value()
        self.edit_arg(
            "save_every_n_epochs", input if index == 0 else False, optional=True
        )
        self.edit_arg(
            "save_every_n_steps", input if index == 1 else False, optional=True
        )

    def update_save_state(self, index: int) -> None:
        self.edit_arg("save_state", index > 0, optional=True)
        self.edit_arg("save_state_on_train_end", index == 2, optional=True)

    def update_sampler(self, index: int) -> None:
        samplers = [
            "ddim",
            "pndm",
            "lms",
            "euler",
            "euler_a",
            "heun",
            "dpm_2",
            "dpm_2_a",
            "dpmsolver",
            "dpmsolver++",
            "dpmsingle",
            "k_lms",
            "k_euler",
            "k_euler_a",
            "k_dpm_2",
            "k_dpm_2_a",
        ]
        self.edit_arg("sample_sampler", samplers[index], optional=False)

    def update_sample_every(self, index: int) -> None:
        input = self.widget.SampleEveryInput.value()
        self.edit_arg(
            "sample_every_n_epochs", input if index == 0 else False, optional=True
        )
        self.edit_arg(
            "sample_every_n_steps", input if index == 1 else False, optional=True
        )

    def toggle_sample(self, state: bool) -> None:
        if state:
            self.edit_arg(
                "sample_prompts",
                self.widget.SamplePromptFileInput.text(),
                optional=False,
            )
            self.update_sampler(self.widget.SamplerSelector.currentIndex())
            self.edit_arg(
                "sample_at_first",
                self.widget.SampleFirstStepEnable.isChecked(),
                optional=True,
            )
            self.update_sample_every(self.widget.SampleEverySelector.currentIndex())
        else:
            self.edit_arg("sample_prompts", False, optional=True)
            self.edit_arg("sample_sampler", False, optional=True)
            self.edit_arg("sample_at_first", False, optional=True)
            self.edit_arg("sample_every_n_epochs", False, optional=True)
            self.edit_arg("sample_every_n_steps", False, optional=True)

    def update_validate_every(self, index: int) -> None:
        input = self.widget.ValidateEveryInput.value()
        self.edit_arg(
            "validate_every_n_epochs", input if index == 0 else False, optional=True
        )
        self.edit_arg(
            "validate_every_n_steps", input if index == 1 else False, optional=True
        )

    def toggle_validate(self, state: bool) -> None:
        if state:
            self.update_validate_every(self.widget.ValidateEverySelector.currentIndex())
            self.edit_arg(
                "max_validation_steps",
                self.widget.ValidationStepsInput.value(),
                optional=False,
            )
            self.edit_arg(
                "validation_seed",
                self.widget.ValidationSeedInput.value(),
                optional=False,
            )
        else:
            self.edit_arg("validate_every_n_epochs", False, optional=True)
            self.edit_arg("validate_every_n_steps", False, optional=True)
            self.edit_arg("max_validation_steps", False, optional=True)
            self.edit_arg("validation_seed", False, optional=True)

    def update_log_tool(self, index: int) -> None:
        tools = ["tensorboard", "wandb", "all"]
        self.edit_arg("log_with", tools[index], optional=False)
        self.widget.WandbRunNameInput.setEnabled(index > 0)
        self.edit_arg(
            "wandb_run_name",
            self.widget.WandbRunNameInput.text() if index > 0 else False,
            optional=True,
        )
        self.widget.WandbAPIKeyInput.setEnabled(index > 0)
        self.edit_arg(
            "wandb_api_key",
            self.widget.WandbAPIKeyInput.text() if index > 0 else False,
            optional=True,
        )

    def toggle_logging(self, state: bool) -> None:
        if state:
            self.edit_arg(
                "logging_dir",
                self.widget.LoggingOutputFolderInput.text(),
                optional=False,
            )
            self.edit_arg(
                "log_prefix", self.widget.LogNamePrefixInput.text(), optional=False
            )
            self.update_log_tool(self.widget.LogToolSelector.currentIndex())
        else:
            self.edit_arg("logging_dir", False, optional=True)
            self.edit_arg("log_prefix", False, optional=True)
            self.edit_arg("log_with", False, optional=True)
            self.edit_arg("wandb_run_name", False, optional=True)
            self.edit_arg("wandb_api_key", False, optional=True)

    # Special Functions Section End

    def save_args(self, args: dict) -> dict:
        args["output_args"] = self.args
        return args

    def load_args(self, args: dict) -> None:
        temp_args: dict = args.get("output_args", {})
        if temp_args is None:
            return

        self.widget.ModelOutputPathInput.setText(temp_args.get("output_dir", ""))
        self.widget.OutputBaseNameInput.setText(temp_args.get("output_name", ""))

        index = 0
        if "save_every_n_steps" in temp_args:
            index = 1
            self.widget.SaveEachInput.setValue(temp_args["save_every_n_steps"])
        else:
            self.widget.SaveEachInput.setValue(temp_args.get("save_every_n_epochs", 1))
        self.widget.SaveEachSelector.setCurrentIndex(index)

        index = 0
        if "save_state_on_train_end" in temp_args:
            index = 2
        elif "save_state" in temp_args:
            index = 1
        self.widget.SaveStateSelector.setCurrentIndex(index)

        # sample group
        samples = False
        if "sample_prompts" in temp_args:
            samples = True
            self.widget.SamplePromptFileInput.setText(temp_args["sample_prompts"])
        else:
            self.widget.SamplePromptFileInput.setText("")

        samplers = [
            "ddim",
            "pndm",
            "lms",
            "euler",
            "euler_a",
            "heun",
            "dpm_2",
            "dpm_2_a",
            "dpmsolver",
            "dpmsolver++",
            "dpmsingle",
            "k_lms",
            "k_euler",
            "k_euler_a",
            "k_dpm_2",
            "k_dpm_2_a",
        ]
        self.widget.SamplerSelector.setCurrentIndex(
            samplers.index(temp_args.get("sample_sampler", "ddim"))
        )

        self.widget.SampleFirstStepEnable.setChecked(
            temp_args.get("sample_at_first", False)
        )

        index = 0
        if "sample_every_n_steps" in temp_args:
            index = 1
            self.widget.SampleEveryInput.setValue(temp_args["sample_every_n_steps"])
        else:
            self.widget.SampleEveryInput.setValue(
                temp_args.get("sample_every_n_epochs", 1)
            )
        self.widget.SampleEverySelector.setCurrentIndex(index)

        # sets false, then true, then the value to ensure the correct state is set
        self.widget.SampleGroupBox.setChecked(False)
        self.widget.SampleGroupBox.setChecked(True)
        self.widget.SampleGroupBox.setChecked(samples)

        # validation group
        validation = False

        index = 0
        if "validate_every_n_steps" in temp_args:
            index = 1
            validation = True
            self.widget.ValidateEveryInput.setValue(temp_args["validate_every_n_steps"])
        elif "validate_every_n_epochs" in temp_args:
            index = 0
            validation = True
            self.widget.ValidateEveryInput.setValue(
                temp_args["validate_every_n_epochs"]
            )
        else:
            self.widget.ValidateEveryInput.setValue(1)
        self.widget.ValidateEverySelector.setCurrentIndex(index)

        self.widget.ValidationStepsInput.setValue(
            temp_args.get("max_validation_steps", 0)
        )
        self.widget.ValidationSeedInput.setValue(temp_args.get("validation_seed", 0))

        # sets false, then true, then the value to ensure the correct state is set
        self.widget.ValidationGroupBox.setChecked(False)
        self.widget.ValidationGroupBox.setChecked(True)
        self.widget.ValidationGroupBox.setChecked(validation)

        # logging group
        logging = False
        if "logging_dir" in temp_args:
            logging = True
            self.widget.LoggingOutputFolderInput.setText(temp_args["logging_dir"])
        else:
            self.widget.LoggingOutputFolderInput.setText("")

        self.widget.LogNamePrefixInput.setText(temp_args.get("log_prefix", ""))

        self.widget.WandbRunNameInput.setText(temp_args.get("wandb_run_name", ""))
        self.widget.WandbAPIKeyInput.setText(temp_args.get("wandb_api_key", ""))

        index = 0
        if temp_args.get("log_with", "tensorboard") == "all":
            index = 2
        elif temp_args.get("log_with", "tensorboard") == "wandb":
            index = 1
        self.widget.LogToolSelector.setCurrentIndex(index)

        # sets false, then true, then the value to ensure the correct state is set
        self.widget.LoggingGroupBox.setChecked(False)
        self.widget.LoggingGroupBox.setChecked(True)
        self.widget.LoggingGroupBox.setChecked(logging)
