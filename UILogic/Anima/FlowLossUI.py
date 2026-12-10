from PySide6.QtWidgets import QWidget

from BuiltUI.Anima.FlowLossUI import Ui_FlowLossForm
from Modules.CollapsibleBaseWidget import CollapsibleBaseWidget


class FlowLossUI(CollapsibleBaseWidget):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.widget = Ui_FlowLossForm()
        self.name = "Flow Loss"
        self.widget_type = "args"

        self.args = {
            "timestep_sampling": "sigma",
            "weighting_scheme": "sigma_sqrt",
            "discrete_flow_shift": 1.0,
        }

        self.setup_widget()
        self.setup_connections()

    def setup_widget(self) -> None:
        super().setup_widget()
        self.widget.setupUi(self.content)
        self.collapsableWidget.set_title("Flow Loss Args")

    def setup_connections(self) -> None:
        self.widget.TimestepSamplingSelector.currentIndexChanged.connect(
            self.update_timestep_sampling
        )
        self.widget.WeightingSchemeSelector.currentIndexChanged.connect(
            self.update_weighting_scheme
        )
        self.widget.DiscreteFlowShiftInput.valueChanged.connect(
            lambda x: self.edit_arg("discrete_flow_shift", x, optional=False)
        )
        self.widget.LogitMeanInput.valueChanged.connect(
            lambda x: self.edit_arg("logit_mean", x, optional=False)
        )
        self.widget.SigmoidScaleInput.valueChanged.connect(
            lambda x: self.edit_arg("sigmoid_scale", x, optional=False)
        )
        self.widget.LogitStandardInput.valueChanged.connect(
            lambda x: self.edit_arg("logit_std", x, optional=False)
        )
        self.widget.ModeScaleInput.valueChanged.connect(
            lambda x: self.edit_arg("mode_scale", x, optional=False)
        )

    def update_timestep_sampling(self, index: int) -> None:
        values = ["sigma", "uniform", "sigmoid", "shift", "flux_shift"]
        self.edit_arg("timestep_sampling", values[index], optional=False)
        self.widget.DiscreteFlowShiftInput.setEnabled(index in [0, 3])
        self.edit_arg(
            "discrete_flow_shift",
            self.widget.DiscreteFlowShiftInput.value() if index in [0, 3] else False,
            optional=True,
        )
        self.widget.SigmoidScaleInput.setEnabled(index in [2, 3, 4])
        self.edit_arg(
            "sigmoid_scale",
            self.widget.SigmoidScaleInput.value() if index in [2, 3, 4] else False,
            optional=True,
        )

    def update_weighting_scheme(self, index: int) -> None:
        values = ["sigma_sqrt", "logit_normal", "mode", "cosmap", "uniform", "none"]
        self.edit_arg("weighting_scheme", values[index], optional=False)
        self.widget.LogitMeanInput.setEnabled(index == 1)
        self.edit_arg(
            "logit_mean",
            self.widget.LogitMeanInput.value() if index == 1 else False,
            optional=index != 1,
        )
        self.widget.LogitStandardInput.setEnabled(index == 1)
        self.edit_arg(
            "logit_std",
            self.widget.LogitStandardInput.value() if index == 1 else False,
            optional=True,
        )
        self.widget.ModeScaleInput.setEnabled(index == 2)
        self.edit_arg(
            "mode_scale",
            self.widget.ModeScaleInput.value() if index == 2 else False,
            optional=True,
        )

    # Special Functions Section End

    def save_args(self, args: dict) -> dict:
        args["flow_loss"] = self.args
        return args

    def load_args(self, args: dict) -> None:
        temp_args: dict = args.get("flow_loss", {})

        self.widget.DiscreteFlowShiftInput.setValue(
            temp_args.get("discrete_flow_shift", 1.0)
        )
        self.widget.LogitMeanInput.setValue(temp_args.get("logit_mean", 0.0))
        self.widget.SigmoidScaleInput.setValue(temp_args.get("sigmoid_scale", 1.0))
        self.widget.LogitStandardInput.setValue(temp_args.get("logit_std", 1.0))
        self.widget.ModeScaleInput.setValue(temp_args.get("mode_scale", 1.29))

        values = ["sigma", "uniform", "sigmoid", "shift", "flux_shift"]
        self.widget.TimestepSamplingSelector.setCurrentIndex(
            values.index(temp_args.get("timestep_sampling", "sigma"))
        )

        values = ["sigma_sqrt", "logit_normal", "mode", "cosmap", "uniform", "none"]
        self.widget.WeightingSchemeSelector.setCurrentIndex(
            values.index(temp_args.get("weighting_scheme", "sigma_sqrt"))
        )
