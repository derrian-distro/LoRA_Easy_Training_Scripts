from PySide6.QtCore import Qt
from PySide6.QtWidgets import QWidget

from BuiltUI.Anima.ResourceSavingUI import Ui_ResourceSavingForm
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
            "attn_mode": "torch",
        }

        self.setup_widget()
        self.setup_connections()

    def setup_widget(self) -> None:
        super().setup_widget()
        self.widget.setupUi(self.content)
        self.collapsableWidget.set_title("(V)ram Saving Args")

    def setup_connections(self) -> None:
        self.widget.AttentionModeSelector.currentIndexChanged.connect(
            self.update_attention_mode
        )
        self.widget.SplitAttentionEnable.checkStateChanged.connect(
            lambda state: self.edit_arg(
                "split_attn", state == Qt.CheckState.Checked, optional=True
            )
        )

        self.widget.VaeChunkSizeEnable.checkStateChanged.connect(
            self.toggle_vae_chunk_size
        )
        self.widget.VaeChunkSizeInput.valueChanged.connect(
            lambda value: self.edit_arg("vae_chunk_size", value, optional=False)
        )
        self.widget.GradientCheckpointingEnable.checkStateChanged.connect(
            lambda state: self.edit_arg(
                "gradient_checkpointing", state == Qt.CheckState.Checked, optional=True
            )
        )

        self.widget.VaeDisableCacheEnable.checkStateChanged.connect(
            lambda state: self.edit_arg(
                "vae_disable_cache", state == Qt.CheckState.Checked, optional=True
            )
        )
        self.widget.FullBf16TrainingEnable.checkStateChanged.connect(
            lambda state: self.edit_arg(
                "full_bf16", state == Qt.CheckState.Checked, optional=True
            )
        )

        self.widget.QwenImageVae2dEnable.checkStateChanged.connect(
            lambda state: self.edit_arg(
                "qwen_image_vae_2d", state == Qt.CheckState.Checked, optional=True
            )
        )
        self.widget.CacheLatentsSelector.currentIndexChanged.connect(
            self.update_cache_latents
        )

        self.widget.BlocksToSwapEnable.checkStateChanged.connect(
            self.toggle_blocks_to_swap
        )
        self.widget.BlocksToSwapInput.valueChanged.connect(
            lambda value: self.edit_arg("blocks_to_swap", value, optional=False)
        )
        self.widget.CacheTextEncoderSelector.currentIndexChanged.connect(
            self.update_cache_text_encoder
        )

        self.widget.TextEncoderBatchSizeEnable.checkStateChanged.connect(
            self.toggle_text_encoder_batch_size
        )
        self.widget.TextEncoderBatchSizeInput.valueChanged.connect(
            lambda value: self.edit_arg(
                "text_encoder_batch_size", value, optional=False
            )
        )
        self.widget.GradientAccumulationStepsInput.valueChanged.connect(
            lambda value: self.edit_arg(
                "gradient_accumulation_steps", value, optional=False
            )
        )

    # Special Functions Section Start
    def update_attention_mode(self, index: int) -> None:
        modes = ["torch", "xformers", "flash", "sdpa"]
        self.edit_arg("attn_mode", modes[index], optional=True)
        self.widget.SplitAttentionEnable.setEnabled(modes[index] == "xformers")
        self.edit_arg(
            "split_attn",
            (
                True
                if modes[index] == "xformers"
                else self.widget.SplitAttentionEnable.isChecked()
            ),
            optional=True,
        )

    def toggle_vae_chunk_size(self, state: Qt.CheckState) -> None:
        self.widget.VaeChunkSizeInput.setEnabled(state == Qt.CheckState.Checked)
        self.edit_arg(
            "vae_chunk_size",
            (
                self.widget.VaeChunkSizeInput.value()
                if state == Qt.CheckState.Checked
                else False
            ),
            optional=True,
        )

    def update_cache_latents(self, index: int) -> None:
        self.edit_arg("cache_latents", index > 0, optional=True)
        self.edit_arg("cache_latents_to_disk", index == 2, optional=True)

    def toggle_blocks_to_swap(self, state: Qt.CheckState) -> None:
        self.widget.BlocksToSwapInput.setEnabled(state == Qt.CheckState.Checked)
        self.edit_arg(
            "blocks_to_swap",
            (
                self.widget.BlocksToSwapInput.value()
                if state == Qt.CheckState.Checked
                else False
            ),
            optional=True,
        )

    def update_cache_text_encoder(self, index: int) -> None:
        self.edit_arg("cache_text_encoder_outputs", index > 0, optional=True)
        self.edit_arg("cache_text_encoder_outputs_to_disk", index == 2, optional=True)

    def toggle_text_encoder_batch_size(self, state: Qt.CheckState) -> None:
        self.widget.TextEncoderBatchSizeInput.setEnabled(state == Qt.CheckState.Checked)
        self.edit_arg(
            "text_encoder_batch_size",
            (
                self.widget.TextEncoderBatchSizeInput.value()
                if state == Qt.CheckState.Checked
                else False
            ),
            optional=True,
        )

    # Special Functions Section End

    def save_args(self, args: dict) -> dict:
        args["resource_saving_args"] = self.args
        return args

    def load_args(self, args: dict[str, dict]) -> None:
        temp_args: dict = args.get("resource_saving_args", {})

        self.widget.SplitAttentionEnable.setChecked(temp_args.get("split_attn", False))

        index = 0
        if temp_args.get("attn_mode", None) == "xformers":
            index = 1
        elif temp_args.get("attn_mode", None) == "flash":
            index = 2
        elif temp_args.get("attn_mode", None) == "sdpa":
            index = 3
        self.widget.AttentionModeSelector.setCurrentIndex(index)

        self.widget.VaeChunkSizeInput.setValue(temp_args.get("vae_chunk_size", 16))
        self.widget.VaeChunkSizeEnable.setChecked(
            temp_args.get("vae_chunk_size", None) is not None
        )

        self.widget.GradientCheckpointingEnable.setChecked(
            temp_args.get("gradient_checkpointing", False)
        )

        self.widget.VaeDisableCacheEnable.setChecked(
            temp_args.get("vae_disable_cache", False)
        )

        self.widget.FullBf16TrainingEnable.setChecked(temp_args.get("full_bf16", False))

        self.widget.QwenImageVae2dEnable.setChecked(
            temp_args.get("qwen_image_vae_2d", False)
        )

        index = 0
        if "cache_latents_to_disk" in temp_args:
            index = 2
        elif "cache_latents" in temp_args:
            index = 1
        self.widget.CacheLatentsSelector.setCurrentIndex(index)

        self.widget.BlocksToSwapInput.setValue(temp_args.get("blocks_to_swap", 1))
        self.widget.BlocksToSwapEnable.setChecked(
            temp_args.get("blocks_to_swap", None) is not None
        )

        index = 0
        if "cache_text_encoder_outputs_to_disk" in temp_args:
            index = 2
        elif "cache_text_encoder_outputs" in temp_args:
            index = 1
        self.widget.CacheTextEncoderSelector.setCurrentIndex(index)

        self.widget.TextEncoderBatchSizeInput.setValue(
            temp_args.get("text_encoder_batch_size", 1)
        )
        self.widget.TextEncoderBatchSizeEnable.setChecked(
            temp_args.get("text_encoder_batch_size", None) is not None
        )

        self.widget.GradientAccumulationStepsInput.setValue(
            temp_args.get("gradient_accumulation_steps", 1)
        )
