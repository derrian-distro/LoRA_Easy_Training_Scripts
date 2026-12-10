from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QWidget

from BuiltUI.SDXL.NetworkUI import Ui_NetworkForm
from Modules.CollapsibleBaseWidget import CollapsibleBaseWidget
from UILogic.ArgItem import ArgItem


class NetworkUI(CollapsibleBaseWidget):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.widget = Ui_NetworkForm()
        self.name = "Network"
        self.widget_type = "args"

        self.args = {
            "network_module": "networks.lora",
            "network_dim": 32,
            "network_alpha": 16,
            "loss_type": "l2",
        }

        self.arg_items: list[ArgItem] = []

        self.setup_widget()
        self.setup_connections()

    def setup_widget(self) -> None:
        super().setup_widget()
        self.widget.setupUi(self.content)
        layout = self.widget.NetworkArgScrollAreaWidget.layout()
        if layout is not None:
            layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.collapsableWidget.set_title("Network Args")
        self.widget.ClearNetworkArgButton.setIcon(QIcon("Icons/trash.svg"))
        self.add_network_arg()
        self.arg_items[0].set_arg("conv_dim", "32")
        self.add_network_arg()
        self.arg_items[1].set_arg("conv_alpha", "16")

    def setup_connections(self) -> None:
        self.widget.NetworkModuleSelector.currentIndexChanged.connect(
            self.update_network_module
        )
        self.widget.UserDefinedNetworkModuleEnable.checkStateChanged.connect(
            self.toggle_user_network_module
        )
        self.widget.UserDefinedNetworkModuleInput.textChanged.connect(
            lambda text: self.edit_arg("network_module", text, optional=False)
        )
        self.widget.NetworkDimInput.valueChanged.connect(
            lambda value: self.edit_arg("network_dim", value, optional=False)
        )
        self.widget.NetworkAlphaInput.valueChanged.connect(
            lambda value: self.edit_arg("network_alpha", value, optional=False)
        )
        self.widget.TrainOnSelector.currentIndexChanged.connect(self.update_train_on)
        self.widget.NoiseOffsetSelector.currentIndexChanged.connect(
            self.update_noise_offset
        )
        self.widget.NoiseOffsetInput.valueChanged.connect(
            lambda value: self.edit_arg("noise_offset", value, optional=False)
        )
        self.widget.MultiresNoiseEnable.checkStateChanged.connect(
            self.toggle_multires_noise
        )
        self.widget.MultiresIterationsInput.valueChanged.connect(
            lambda value: self.edit_arg(
                "multires_noise_iterations", value, optional=False
            )
        )
        self.widget.MultiresDiscountInput.valueChanged.connect(
            lambda value: self.edit_arg(
                "multires_noise_discount", value, optional=False
            )
        )
        self.widget.IPNoiseGammaSelector.currentIndexChanged.connect(
            self.update_ip_noise_gamma
        )
        self.widget.IPNoiseGammaInput.valueChanged.connect(
            lambda value: self.edit_arg("ip_noise_gamma", value, optional=False)
        )
        self.widget.ZeroTerminalSNREnable.checkStateChanged.connect(
            lambda state: self.edit_arg(
                "zero_terminal_snr", state == Qt.CheckState.Checked, optional=True
            )
        )
        self.widget.MinSNRGammaEnable.checkStateChanged.connect(
            self.toggle_min_snr_gamma
        )
        self.widget.MinSNRGammaInput.valueChanged.connect(
            lambda value: self.edit_arg("min_snr_gamma", value, optional=False)
        )
        self.widget.NetworkDropoutEnable.checkStateChanged.connect(
            self.toggle_network_dropout
        )
        self.widget.NetworkDropoutInput.valueChanged.connect(
            lambda value: self.edit_arg("network_dropout", value, optional=False)
        )
        self.widget.LossTypeSelector.currentIndexChanged.connect(self.update_loss_type)
        self.widget.HuberScheduleSelector.currentIndexChanged.connect(
            self.update_huber_schedule
        )
        self.widget.HuberCInput.valueChanged.connect(
            lambda value: self.edit_arg("huber_c", value, optional=False)
        )
        self.widget.HuberScaleInput.valueChanged.connect(
            lambda value: self.edit_arg("huber_scale", value, optional=False)
        )
        self.widget.AddNetworkArgButton.clicked.connect(self.add_network_arg)
        self.widget.ClearNetworkArgButton.clicked.connect(self.remove_all_network_args)

    # Special Functions Section Start
    def update_network_module(self, index: int) -> None:
        values = ["lora", "loha", "lokr"]
        self.edit_arg("network_module", f"networks.{values[index]}", optional=False)

    def toggle_user_network_module(self, state: Qt.CheckState) -> None:
        values = ["lora", "loha", "lokr"]
        self.widget.NetworkModuleSelector.setEnabled(
            state != Qt.CheckState.Checked
        )  # disable if checked
        self.widget.UserDefinedNetworkModuleInput.setEnabled(
            state == Qt.CheckState.Checked
        )  # enable if checked
        self.edit_arg(
            "network_module",
            (
                self.widget.UserDefinedNetworkModuleInput.text()
                if state == Qt.CheckState.Checked
                else f"networks.{values[self.widget.NetworkModuleSelector.currentIndex()]}"
            ),
            optional=False,
        )

    def update_train_on(self, index: int) -> None:
        self.edit_arg("network_train_unet_only", index == 1, optional=True)
        self.edit_arg("network_train_text_encoder_only", index == 2, optional=True)

    def update_noise_offset(self, index: int) -> None:
        value = self.widget.NoiseOffsetInput.value()
        self.widget.NoiseOffsetInput.setEnabled(index > 0)
        self.edit_arg("noise_offset", value if index > 0 else False, optional=True)
        self.edit_arg("noise_offset_random_strength", index == 2, optional=True)

    def toggle_multires_noise(self, state: Qt.CheckState) -> None:
        multires_iterations = self.widget.MultiresIterationsInput.value()
        multires_discount = self.widget.MultiresDiscountInput.value()
        self.widget.MultiresIterationsInput.setEnabled(state == Qt.CheckState.Checked)
        self.widget.MultiresDiscountInput.setEnabled(state == Qt.CheckState.Checked)
        self.edit_arg(
            "multires_noise_iterations",
            multires_iterations if state == Qt.CheckState.Checked else False,
            optional=True,
        )
        self.edit_arg(
            "multires_noise_discount",
            multires_discount if state == Qt.CheckState.Checked else False,
            optional=True,
        )

    def update_ip_noise_gamma(self, index: int) -> None:
        value = self.widget.IPNoiseGammaInput.value()
        self.widget.IPNoiseGammaInput.setEnabled(index > 0)
        self.edit_arg("ip_noise_gamma", value if index > 0 else False, optional=True)
        self.edit_arg("ip_noise_gamma_random_strength", index == 2, optional=True)

    def toggle_min_snr_gamma(self, state: Qt.CheckState) -> None:
        value = self.widget.MinSNRGammaInput.value()
        self.widget.MinSNRGammaInput.setEnabled(state == Qt.CheckState.Checked)
        self.edit_arg(
            "min_snr_gamma",
            value if state == Qt.CheckState.Checked else False,
            optional=True,
        )

    def toggle_network_dropout(self, state: Qt.CheckState) -> None:
        value = self.widget.NetworkDropoutInput.value()
        self.widget.NetworkDropoutInput.setEnabled(state == Qt.CheckState.Checked)
        self.edit_arg(
            "network_dropout",
            value if state == Qt.CheckState.Checked else False,
            optional=True,
        )

    def update_loss_type(self, index: int) -> None:
        loss_types = ["l2", "l1", "huber", "smooth_l1"]
        huber_schedule = ["snr", "exponential", "constant"]
        self.edit_arg("loss_type", loss_types[index], optional=False)
        self.widget.HuberArgumentsGroup.setEnabled(index == 2)
        self.edit_arg(
            "huber_schedule",
            (
                huber_schedule[self.widget.HuberScheduleSelector.currentIndex()]
                if index == 2
                else False
            ),
            optional=True,
        )
        self.edit_arg(
            "huber_c",
            self.widget.HuberCInput.value() if index == 2 else False,
            optional=True,
        )
        self.edit_arg(
            "huber_scale",
            self.widget.HuberScaleInput.value() if index == 2 else False,
            optional=True,
        )

    def update_huber_schedule(self, index: int) -> None:
        huber_schedule = ["snr", "exponential", "constant"]
        self.edit_arg("huber_schedule", huber_schedule[index], optional=True)

    # Special Functions Section End
    # Network Args Section Start
    def remove_network_arg(self, arg_item: ArgItem) -> None:
        layout = self.widget.NetworkArgScrollAreaWidget.layout()
        if layout is not None:
            layout.removeWidget(arg_item)
        self.arg_items.remove(arg_item)
        arg_item.deleteLater()

    def add_network_arg(self) -> None:
        self.arg_items.append(ArgItem(parent=None, arg_name="", arg_value=""))
        layout = self.widget.NetworkArgScrollAreaWidget.layout()
        if layout is not None:
            layout.addWidget(self.arg_items[-1])
        self.arg_items[-1].setParent(self.widget.NetworkArgScrollAreaWidget)
        self.arg_items[-1].delete_item.connect(self.remove_network_arg)

    def remove_all_network_args(self) -> None:
        while self.arg_items:
            self.remove_network_arg(self.arg_items[0])

    # Network Args Section End

    def save_args(self, args: dict) -> dict:
        network_args: dict = {}
        for arg_item in self.arg_items:
            arg_name, arg_value = arg_item.get_arg()
            network_args[arg_name] = arg_value
        temp_args: dict = self.args
        temp_args["network_args"] = network_args
        args["network_args"] = temp_args
        return args

    def load_args(self, args: dict) -> None:
        temp_args: dict = args.get("network_args", {})
        network_args: dict = temp_args.get("network_args", {})

        index = 0
        if temp_args.get("network_module", None) == "networks.lora":
            index = 0
        elif temp_args.get("network_module", None) == "networks.loha":
            index = 1
        elif temp_args.get("network_module", None) == "networks.lokr":
            index = 2
        elif temp_args.get("network_module", None) is not None:
            index = 3
        else:
            index = 0
        self.widget.NetworkModuleSelector.setCurrentIndex(
            index % 3
        )  # mod 3 to wrap to zero if index is 3 because that means user defined
        if index == 3:
            self.widget.UserDefinedNetworkModuleEnable.setChecked(True)
            self.widget.UserDefinedNetworkModuleInput.setText(
                temp_args.get("network_module", "")
            )
        else:
            self.widget.UserDefinedNetworkModuleInput.setText("")
            self.widget.UserDefinedNetworkModuleEnable.setChecked(False)

        self.widget.NetworkDimInput.setValue(temp_args.get("network_dim", 32))
        self.widget.NetworkAlphaInput.setValue(temp_args.get("network_alpha", 16))

        index = 0
        if temp_args.get("network_train_unet_only", None) is not None:
            index = 1
        elif temp_args.get("network_train_text_encoder_only", None) is not None:
            index = 2
        self.widget.TrainOnSelector.setCurrentIndex(index)

        index = 0
        if temp_args.get("noise_offset_random_strength", None) is not None:
            index = 2
        elif temp_args.get("noise_offset", None) is not None:
            index = 1
        self.widget.NoiseOffsetInput.setValue(temp_args.get("noise_offset", 0.0001))
        self.widget.NoiseOffsetSelector.setCurrentIndex(index)

        self.widget.MultiresIterationsInput.setValue(
            temp_args.get("multires_noise_iterations", 6)
        )
        self.widget.MultiresDiscountInput.setValue(
            temp_args.get("multires_noise_discount", 0.3)
        )
        self.widget.MultiresNoiseEnable.setChecked(
            temp_args.get("multires_noise_discount", None) is not None
        )

        index = 0
        if temp_args.get("ip_noise_gamma_random_strength", None) is not None:
            index = 2
        elif temp_args.get("ip_noise_gamma", None) is not None:
            index = 1
        self.widget.IPNoiseGammaInput.setValue(temp_args.get("ip_noise_gamma", 0.0001))
        self.widget.IPNoiseGammaSelector.setCurrentIndex(index)

        self.widget.ZeroTerminalSNREnable.setChecked(
            temp_args.get("zero_terminal_snr", False)
        )
        self.widget.MinSNRGammaInput.setValue(temp_args.get("min_snr_gamma", 5.0))
        self.widget.MinSNRGammaEnable.setChecked(
            temp_args.get("min_snr_gamma", None) is not None
        )
        self.widget.NetworkDropoutInput.setValue(
            temp_args.get("network_dropout", 0.0001)
        )
        self.widget.NetworkDropoutEnable.setChecked(
            temp_args.get("network_dropout", None) is not None
        )

        index = 0
        if temp_args.get("huber_schedule", None) == "exponential":
            index = 1
        elif temp_args.get("huber_schedule", None) == "constant":
            index = 2
        self.widget.HuberScheduleSelector.setCurrentIndex(index)
        self.widget.HuberCInput.setValue(temp_args.get("huber_c", 0.1))
        self.widget.HuberScaleInput.setValue(temp_args.get("huber_scale", 1.0))

        index = 0
        if temp_args.get("loss_type", None) == "l1":
            index = 1
        elif temp_args.get("loss_type", None) == "huber":
            index = 2
        elif temp_args.get("loss_type", None) == "smooth_l1":
            index = 3
        self.widget.LossTypeSelector.setCurrentIndex(index)

        # network args
        self.remove_all_network_args()
        for arg_name, arg_value in network_args.items():
            self.add_network_arg()
            self.arg_items[-1].set_arg(arg_name, str(arg_value))
