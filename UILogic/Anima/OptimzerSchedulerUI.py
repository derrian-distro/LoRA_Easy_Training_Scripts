from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QWidget

from BuiltUI.Anima.OptimizerSchedulerUI import Ui_OptimizerSchedulerForm
from Modules.CollapsibleBaseWidget import CollapsibleBaseWidget
from UILogic.ArgItem import ArgItem


class OptimizerSchedulerUI(CollapsibleBaseWidget):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.widget = Ui_OptimizerSchedulerForm()
        self.name = "Optimizer/Scheduler"
        self.widget_type = "args"

        self.args = {
            "optimizer_type": "AdamW8bit",
            "lr_scheduler": "cosine_with_restarts",
            "unet_lr": "1e-4",
            "text_encoder_lr": "1e-4",
            "lr_scheduler_num_cycles": 1,
        }

        self.optimizer_arg_items: list[ArgItem] = []
        self.scheduler_arg_items: list[ArgItem] = []

        self.setup_widget()
        self.setup_connections()

    def setup_widget(self) -> None:
        super().setup_widget()
        self.widget.setupUi(self.content)
        self.collapsableWidget.set_title("Optimizer/Scheduler Args")
        self.widget.ClearOptimizerArgsButton.setIcon(QIcon("Icons/trash.svg"))
        layout = self.widget.OptimizerArgsScrollAreaWidget.layout()
        if layout is not None:
            layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.widget.ClearSchedulerArgsButton.setIcon(QIcon("Icons/trash.svg"))
        layout = self.widget.SchedulerArgsScrollAreaWidget.layout()
        if layout is not None:
            layout.setAlignment(Qt.AlignmentFlag.AlignTop)

    def setup_connections(self) -> None:
        self.widget.OptimizerTypeSelector.currentTextChanged.connect(
            lambda text: self.edit_arg("optimizer_type", text, optional=False)
        )
        self.widget.UserDefinedOptimizerEnable.checkStateChanged.connect(
            self.toggle_user_optimizer_type
        )
        self.widget.UserDefinedOptimizerInput.textChanged.connect(
            lambda text: self.edit_arg("optimizer_type", text, optional=False)
        )

        self.widget.LearningRateSchedulerSelector.currentIndexChanged.connect(
            self.update_lr_scheduler
        )
        self.widget.UserDefinedLearningRateSchedulerEnable.checkStateChanged.connect(
            self.toggle_user_lr_scheduler
        )
        self.widget.UserDefinedLearningRateSchedulerInput.textChanged.connect(
            lambda text: self.edit_arg("lr_scheduler_type", text, optional=False)
        )

        self.widget.UnetLearningRateInput.textChanged.connect(self.update_unet_lr)
        self.widget.TextEncoderLearningRateInput.textChanged.connect(
            self.update_text_encoder_lr
        )

        self.widget.CyclesInput.valueChanged.connect(
            lambda value: self.edit_arg(
                "lr_scheduler_num_cycles", value, optional=False
            )
        )
        self.widget.WarmupRatioInput.valueChanged.connect(
            lambda value: self.edit_arg("lr_warmup_steps", value, optional=False)
        )
        self.widget.PolynomialPowerInput.valueChanged.connect(
            lambda value: self.edit_arg("lr_scheduler_power", value, optional=False)
        )
        self.widget.AddOptimizerArgButton.clicked.connect(self.add_optimizer_arg)
        self.widget.ClearOptimizerArgsButton.clicked.connect(
            self.remove_all_optimizer_args
        )
        self.widget.AddSchedulerArgButton.clicked.connect(self.add_scheduler_arg)
        self.widget.ClearSchedulerArgsButton.clicked.connect(
            self.remove_all_scheduler_args
        )

    # Special Functions Section Start
    def toggle_user_optimizer_type(self, state: Qt.CheckState) -> None:
        self.widget.OptimizerTypeSelector.setEnabled(state != Qt.CheckState.Checked)
        self.widget.UserDefinedOptimizerInput.setEnabled(state == Qt.CheckState.Checked)
        self.edit_arg(
            "optimizer_type",
            (
                self.widget.UserDefinedOptimizerInput.text()
                if state == Qt.CheckState.Checked
                else self.widget.OptimizerTypeSelector.currentText()
            ),
            optional=False,
        )

    def update_lr_scheduler(self, index: int) -> None:
        types = [
            "cosine_with_restarts",
            "cosine",
            "polynomial",
            "constant",
            "constant_with_warmup",
            "linear",
            "adafactor",
        ]
        self.edit_arg("lr_scheduler", types[index], optional=False)

        # enable cycles if cosine_with_restarts is selected otherwise disable and remove arg data
        self.widget.CyclesInput.setEnabled(types[index] == "cosine_with_restarts")
        self.edit_arg(
            "lr_scheduler_num_cycles",
            (
                self.widget.CyclesInput.value()
                if types[index] == "cosine_with_restarts"
                else False
            ),
            optional=True,
        )

        # enable warmup ratio if costant_with_warmup is selected otherwise disable and remove arg data
        self.widget.WarmupRatioInput.setEnabled(types[index] == "constant_with_warmup")
        self.edit_arg(
            "lr_warmup_steps",
            (
                self.widget.WarmupRatioInput.value()
                if types[index] == "constant_with_warmup"
                else False
            ),
            optional=True,
        )

        # enable polynomial power if polynomial is selected otherwise disable and remove arg data
        self.widget.PolynomialPowerInput.setEnabled(types[index] == "polynomial")
        self.edit_arg(
            "lr_scheduler_power",
            (
                self.widget.PolynomialPowerInput.value()
                if types[index] == "polynomial"
                else False
            ),
            optional=True,
        )

    def toggle_user_lr_scheduler(self, state: Qt.CheckState) -> None:
        self.widget.LearningRateSchedulerSelector.setEnabled(
            state != Qt.CheckState.Checked
        )
        self.widget.UserDefinedLearningRateSchedulerInput.setEnabled(
            state == Qt.CheckState.Checked
        )
        if state == Qt.CheckState.Checked:
            self.edit_arg("lr_scheduler", False, optional=True)
            self.edit_arg(
                "lr_scheduler_type",
                self.widget.UserDefinedLearningRateSchedulerInput.text(),
                optional=False,
            )
            self.widget.CyclesInput.setEnabled(False)
            self.widget.WarmupRatioInput.setEnabled(False)
            self.widget.PolynomialPowerInput.setEnabled(False)
            self.edit_arg("lr_scheduler_num_cycles", False, optional=True)
            self.edit_arg("lr_warmup_steps", False, optional=True)
            self.edit_arg("lr_scheduler_power", False, optional=True)
        else:
            self.update_lr_scheduler(
                self.widget.LearningRateSchedulerSelector.currentIndex()
            )
            self.edit_arg("lr_scheduler_type", False, optional=True)

    def update_unet_lr(self, text: str) -> None:
        try:
            lr = float(text)
        except ValueError:
            lr = 1e-4
        self.edit_arg("unet_lr", lr, optional=False)

    def update_text_encoder_lr(self, text: str) -> None:
        try:
            lr = float(text)
        except ValueError:
            lr = 1e-4
        self.edit_arg("text_encoder_lr", lr, optional=False)

    # Optimizer Args Section Start
    def remove_optimizer_arg(self, arg_item: ArgItem) -> None:
        layout = self.widget.OptimizerArgsScrollAreaWidget.layout()
        if layout is not None:
            layout.removeWidget(arg_item)
        self.optimizer_arg_items.remove(arg_item)
        arg_item.deleteLater()

    def add_optimizer_arg(self) -> None:
        self.optimizer_arg_items.append(ArgItem(parent=None, arg_name="", arg_value=""))
        layout = self.widget.OptimizerArgsScrollAreaWidget.layout()
        if layout is not None:
            layout.addWidget(self.optimizer_arg_items[-1])
        self.optimizer_arg_items[-1].setParent(
            self.widget.OptimizerArgsScrollAreaWidget
        )
        self.optimizer_arg_items[-1].delete_item.connect(self.remove_optimizer_arg)

    def remove_all_optimizer_args(self) -> None:
        while self.optimizer_arg_items:
            self.remove_optimizer_arg(self.optimizer_arg_items[0])

    # Optimizer Args Section End

    # Scheduler Args Section Start
    def remove_scheduler_arg(self, arg_item: ArgItem) -> None:
        layout = self.widget.SchedulerArgsScrollAreaWidget.layout()
        if layout is not None:
            layout.removeWidget(arg_item)
        self.scheduler_arg_items.remove(arg_item)
        arg_item.deleteLater()

    def add_scheduler_arg(self) -> None:
        self.scheduler_arg_items.append(ArgItem(parent=None, arg_name="", arg_value=""))
        layout = self.widget.SchedulerArgsScrollAreaWidget.layout()
        if layout is not None:
            layout.addWidget(self.scheduler_arg_items[-1])
        self.scheduler_arg_items[-1].setParent(
            self.widget.SchedulerArgsScrollAreaWidget
        )
        self.scheduler_arg_items[-1].delete_item.connect(self.remove_scheduler_arg)

    def remove_all_scheduler_args(self) -> None:
        while self.scheduler_arg_items:
            self.remove_scheduler_arg(self.scheduler_arg_items[0])

    # Scheduler Args Section End

    def save_args(self, args: dict) -> dict:
        optimizer_args: dict = {}
        scheduler_args: dict = {}
        for arg_item in self.optimizer_arg_items:
            arg_name, arg_value = arg_item.get_arg()
            optimizer_args[arg_name] = arg_value
        for arg_item in self.scheduler_arg_items:
            arg_name, arg_value = arg_item.get_arg()
            scheduler_args[arg_name] = arg_value
        temp_args: dict = self.args
        temp_args["optimizer_args"] = optimizer_args
        temp_args["lr_scheduler_args"] = scheduler_args
        args["optimizer_scheduler_args"] = temp_args
        return args

    def load_args(self, args: dict) -> None:
        temp_args: dict = args.get("optimizer_scheduler_args", {})
        optimizer_args: dict = temp_args.get("optimizer_args", {})
        scheduler_args: dict = temp_args.get("lr_scheduler_args", {})

        index = 0
        if temp_args.get("optimizer_type", None) == "AdamW8bit":
            index = 0
        elif temp_args.get("optimizer_type", None) == "PagedAdamW8bit":
            index = 1
        elif temp_args.get("optimizer_type", None) == "Lion8bit":
            index = 2
        elif temp_args.get("optimizer_type", None) == "DAdaptAdam":
            index = 3
        elif temp_args.get("optimizer_type", None) == "AdaFactor":
            index = 4
        elif temp_args.get("optimizer_type", None) is not None:
            index = 5
        else:
            index = 0
        self.widget.OptimizerTypeSelector.setCurrentIndex(index % 5)
        if index == 5:
            self.widget.UserDefinedOptimizerEnable.setChecked(True)
            self.widget.UserDefinedOptimizerInput.setText(
                temp_args.get("optimizer_type", "")
            )
        else:
            self.widget.UserDefinedOptimizerInput.setText("")
            self.widget.UserDefinedOptimizerEnable.setChecked(False)

        self.widget.CyclesInput.setValue(temp_args.get("lr_scheduler_num_cycles", 1))
        self.widget.WarmupRatioInput.setValue(temp_args.get("lr_warmup_steps", 0.0001))
        self.widget.PolynomialPowerInput.setValue(
            temp_args.get("lr_scheduler_power", 1.0)
        )

        index = 0
        if temp_args.get("lr_scheduler", None) == "cosine_with_restarts":
            index = 0
        elif temp_args.get("lr_scheduler", None) == "cosine":
            index = 1
        elif temp_args.get("lr_scheduler", None) == "polynomial":
            index = 2
        elif temp_args.get("lr_scheduler", None) == "constant":
            index = 3
        elif temp_args.get("lr_scheduler", None) == "constant_with_warmup":
            index = 4
        elif temp_args.get("lr_scheduler", None) == "linear":
            index = 5
        elif temp_args.get("lr_scheduler", None) == "adafactor":
            index = 6
        elif temp_args.get("lr_scheduler_type", None) is not None:
            index = 7
        else:
            index = 0
        self.widget.LearningRateSchedulerSelector.setCurrentIndex(index % 7)
        if index == 7:
            self.widget.UserDefinedLearningRateSchedulerInput.setText(
                temp_args.get("lr_scheduler_type", "")
            )
            self.widget.UserDefinedLearningRateSchedulerEnable.setChecked(True)
        else:
            self.widget.UserDefinedLearningRateSchedulerInput.setText("")
            self.widget.UserDefinedLearningRateSchedulerEnable.setChecked(False)

        self.widget.UnetLearningRateInput.setText(str(temp_args.get("unet_lr", "1e-4")))
        self.widget.TextEncoderLearningRateInput.setText(
            str(temp_args.get("text_encoder_lr", "1e-4"))
        )

        # optimizer args
        self.remove_all_optimizer_args()
        for arg_name, arg_value in optimizer_args.items():
            self.add_optimizer_arg()
            self.optimizer_arg_items[-1].set_arg(arg_name, str(arg_value))

        # scheduler args
        self.remove_all_scheduler_args()
        for arg_name, arg_value in scheduler_args.items():
            self.add_scheduler_arg()
            self.scheduler_arg_items[-1].set_arg(arg_name, str(arg_value))
