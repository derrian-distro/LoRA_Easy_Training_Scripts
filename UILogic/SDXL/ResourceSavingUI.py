from PySide6.QtWidgets import QWidget

from BuiltUI.SDXL.ResourceSavingUI import Ui_ResourceSavingForm
from Modules.CollapsibleBaseWidget import CollapsibleBaseWidget


class ResourceSavingUI(CollapsibleBaseWidget):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.widget = Ui_ResourceSavingForm()
        self.name = "Resource Saving"
        self.widget_type = "args"

        self.args = {
            "mixed_precision": "bf16",
            "gradient_accumulation_steps": 1,
            "sdpa": True,
        }

        self.setup_widget()
        self.setup_connections()

    def setup_widget(self) -> None:
        super().setup_widget()
        self.widget.setupUi(self.content)
        self.collapsableWidget.set_title("(V)ram Saving Args")

    def setup_connections(self) -> None:
        self.widget.CacheLatentsSelector.currentIndexChanged.connect(
            self.update_cache_latents
        )
        self.widget.CacheTextEncoderSelector.currentIndexChanged.connect(
            self.update_cache_text_encoder
        )
        self.widget.FusedBackwardsPassEnable.toggled.connect(
            lambda state: self.edit_arg("fused_backwards_pass", state, optional=True)
        )
        self.widget.SdpaEnable.toggled.connect(
            lambda state: self.edit_arg("sdpa", state, optional=True)
        )
        self.widget.MixedPrecisionSelector.currentIndexChanged.connect(
            self.update_mixed_precision
        )
        self.widget.MemoryEffectiveAttentionEnable.toggled.connect(
            lambda state: self.edit_arg(
                "memory_efficient_attention", state, optional=True
            )
        )
        self.widget.FullPrecisionSelector.currentIndexChanged.connect(
            self.update_full_precision
        )
        self.widget.GradientCheckpointingEnable.toggled.connect(
            lambda state: self.edit_arg("gradient_checkpointing", state, optional=True)
        )
        self.widget.FP8Selector.currentIndexChanged.connect(self.update_fp8)
        self.widget.GradientAccumulationStepsInput.valueChanged.connect(
            lambda value: self.edit_arg(
                "gradient_accumulation_steps", value, optional=False
            )
        )

    # Special Functions Section Start
    def update_cache_latents(self, index: int) -> None:
        self.edit_arg("cache_latents", index > 0, optional=True)
        self.edit_arg("cache_latents_to_disk", index == 2, optional=True)

    def update_cache_text_encoder(self, index: int) -> None:
        self.edit_arg("cache_text_encoder_outputs", index > 0, optional=True)
        self.edit_arg("cache_text_encoder_outputs_to_disk", index == 2, optional=True)

    def update_mixed_precision(self, index: int) -> None:
        precisions = ["bf16", "fp16", "no"]
        self.edit_arg("mixed_precision", precisions[index], optional=False)

    def update_full_precision(self, index: int) -> None:
        self.widget.MixedPrecisionSelector.setEnabled(index == 0)
        self.update_mixed_precision(
            self.widget.MixedPrecisionSelector.currentIndex()
            if index == 0
            else index - 1
        )
        self.edit_arg("full_bf16", index == 1, optional=True)
        self.edit_arg("full_fp16", index == 2, optional=True)

    def update_fp8(self, index: int) -> None:
        self.edit_arg("fp8_base", index == 1, optional=True)
        self.edit_arg("fp8_base_unet", index == 2, optional=True)

    # Special Functions Section End

    def save_args(self, args: dict) -> dict:
        args["resource_saving_args"] = self.args
        return args

    def load_args(self, args: dict) -> None:
        temp_args: dict | None = args.get("resource_saving_args", None)
        if temp_args is None:
            return

        index = 0
        if "cache_latents_to_disk" in temp_args:
            index = 2
        elif "cache_latents" in temp_args:
            index = 1
        self.widget.CacheLatentsSelector.setCurrentIndex(index)

        index = 0
        if "cache_text_encoder_outputs_to_disk" in temp_args:
            index = 2
        elif "cache_text_encoder_outputs" in temp_args:
            index = 1
        self.widget.CacheTextEncoderSelector.setCurrentIndex(index)

        self.widget.FusedBackwardsPassEnable.setChecked(
            temp_args.get("fused_backwards_pass", False)
        )
        self.widget.SdpaEnable.setChecked(temp_args.get("sdpa", False))

        index = 0
        if temp_args.get("mixed_precision", "bf16") == "fp16":
            index = 1
        elif temp_args.get("mixed_precision", "bf16") == "no":
            index = 2
        self.widget.MixedPrecisionSelector.setCurrentIndex(index)

        self.widget.MemoryEffectiveAttentionEnable.setChecked(
            temp_args.get("memory_efficient_attention", False)
        )

        index = 0
        if "full_bf16" in temp_args:
            index = 1
        elif "full_fp16" in temp_args:
            index = 2
        self.widget.FullPrecisionSelector.setCurrentIndex(index)

        self.widget.GradientCheckpointingEnable.setChecked(
            temp_args.get("gradient_checkpointing", False)
        )

        index = 0
        if "fp8_base" in temp_args:
            index = 1
        elif "fp8_base_unet" in temp_args:
            index = 2
        self.widget.FP8Selector.setCurrentIndex(index)

        self.widget.GradientAccumulationStepsInput.setValue(
            temp_args.get("gradient_accumulation_steps", 1)
        )
