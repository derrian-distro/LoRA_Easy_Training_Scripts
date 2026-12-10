# SDXL arguments supported by the UI

Source: `UILogic/SDXL/*.py`, plus `GeneralUserInputUI`, which SDXL loads.

This is a stock-take of every trainer argument the SDXL screens can emit, including flags a user scanning the labels is unlikely to notice. The SD1.x inventory is [SD1_supported_arguments.md](SD1_supported_arguments.md).

## How to read this

- Each row is a trainer argument the UI writes, and the control that sets it.
- **Hidden** means the real argument name is not shown. The control uses a friendlier label, or one control writes an extra companion flag.
- **Always** means the argument is in the default dict and the UI never offers a way to turn it off.
- Optional flags are omitted when the control is off. `edit_arg` drops `False`, `0`, and an empty string.
- Freeform rows are open-ended. Their keys are whatever the user types, so they are not a closed list.

## Saved config groups

| Group | What it holds |
| --- | --- |
| `general_args` | General screen |
| `network_args` | Network screen. Also contains a nested `network_args` dict |
| `optimizer_scheduler_args` | Optimizer / scheduler screen |
| `output_args` | Output screen |
| `resource_saving_args` | Resource saving screen |
| `dataset_args` | General dataset settings, plus a `datasets` list |
| `general_user_input_args` | Freeform rows |

## Differences from SD1.x

Network, optimizer / scheduler, output, dataset subset, and general user input write the same argument names. The closed sets differ by three names, and three shared arguments use different defaults.

### Only SDXL writes

| Argument | Control |
| --- | --- |
| `cache_text_encoder_outputs` | Cache TE = Yes, or Yes + to Disk |
| `cache_text_encoder_outputs_to_disk` | Cache TE = Yes + to Disk only. Also writes `cache_text_encoder_outputs` |

### Only SD1.x writes

| Argument | Control |
| --- | --- |
| `clip_skip` | Clip Skip. Default `2` |

### Same argument, different default

| Argument | SD1.x | SDXL |
| --- | --- | --- |
| `resolution` | `"512,512"` | `"1024,1024"` |
| `min_bucket_reso` | `256` | `512` |
| `max_bucket_reso` | `1024` | `2048` |
| `skip_image_resolution` spin boxes | `512` x `512` | `1024` x `1024` |

`skip_image_resolution` is only written while Minimum Image Resolution is on. The spin-box starting values above are what that string becomes if the user turns the checkbox on without editing the numbers.

SDXL closed-set count: **92**. SD1.x closed-set count: **91**.

## Hidden / easy to miss

### Always written, no control

| Argument | Notes |
| --- | --- |
| `enable_bucket` | **Always.** Hardcoded `True` in Dataset General. No checkbox. |

### Companion flags behind one control

The second name never appears in the UI.

| Argument | When it is written |
| --- | --- |
| `v_parameterization` | V-Param is "V-Parameterization" or "V-Parameterization + Scale V-Pred Loss" |
| `scale_v_pred_loss_like_noise_pred` | V-Param is "V-Parameterization + Scale V-Pred Loss" only |
| `max_train_epochs` | To Train selector is Epochs |
| `max_train_steps` | To Train selector is Steps |
| `network_train_unet_only` | Train On is Unet |
| `network_train_text_encoder_only` | Train On is TE. Train On = Both writes neither flag |
| `noise_offset_random_strength` | Noise Offset is "Yes W/ Random Strength". Also writes `noise_offset` |
| `ip_noise_gamma_random_strength` | IP Noise Gamma is "Yes W/ Random Strength". Also writes `ip_noise_gamma` |
| `save_every_n_steps` | Save each selector is Steps. Epochs writes `save_every_n_epochs` instead |
| `save_state` | Save State is Yes, or Yes W/ Train End |
| `save_state_on_train_end` | Save State is Yes W/ Train End only. Also writes `save_state` |
| `sample_every_n_steps` | Sample Every selector is Steps |
| `validate_every_n_steps` | Validate Every selector is Steps |
| `cache_latents` | Cache Latents is Yes, or Yes + to disk |
| `cache_latents_to_disk` | Cache Latents is Yes + to disk only. Also writes `cache_latents` |
| `cache_text_encoder_outputs` | Cache TE is Yes, or Yes + to Disk |
| `cache_text_encoder_outputs_to_disk` | Cache TE is Yes + to Disk only. Also writes `cache_text_encoder_outputs` |
| `full_bf16` | Full Precision is BF16. Also forces `mixed_precision` to `bf16` |
| `full_fp16` | Full Precision is FP16. Also forces `mixed_precision` to `fp16` |
| `fp8_base` | FP8 is Base Model (Unet + Text Encoder) |
| `fp8_base_unet` | FP8 is Unet Only |

### Key swap the label does not show

| Argument | When it is written |
| --- | --- |
| `lr_scheduler` | Preset scheduler dropdown |
| `lr_scheduler_type` | User Defined LR Scheduler is checked. `lr_scheduler` is removed and this different key is written instead. Cycles, warmup, and polynomial power are also cleared |

### Label does not match the argument name

| Argument | UI label |
| --- | --- |
| `lr_warmup_steps` | Warmup Ratio. Only while the scheduler is `constant_with_warmup` |
| `lr_scheduler_num_cycles` | Cycles. Only while the scheduler is `cosine_with_restarts` |
| `skip_image_resolution` | Minimum Image Resolution. Stored as `"width,height"` |
| `is_reg` | Regulation Images |
| `bucket_no_upscale` | Don't Upscale Images |
| `log_with` = `all` | Both. Other values are `tensorboard` and `wandb` |
| `resolution` | One square spin box, stored as `"value,value"` |

### UI metadata, not a trainer flag

| Key | Notes |
| --- | --- |
| `title` | Subset header name. Saved inside each `datasets[]` entry |

## General

Saved as `general_args`.

| Argument | Control |
| --- | --- |
| `pretrained_model_name_or_path` | Base Model |
| `vae` | VAE, only while the VAE checkbox is on |
| `no_half_vae` | No Half Vae |
| `resolution` | Resolution, stored as `"N,N"`. Default `"1024,1024"` |
| `v_parameterization` | **Hidden.** See above |
| `scale_v_pred_loss_like_noise_pred` | **Hidden.** See above |
| `max_train_epochs` | To Train = Epochs. Default `1` |
| `max_train_steps` | **Hidden.** To Train = Steps |
| `seed` | Seed |

## Network

Saved as `network_args`.

| Argument | Control |
| --- | --- |
| `network_module` | Network Module. Presets: `networks.lora`, `networks.loha`, `networks.lokr`. User Defined Network Module writes the text as-is. Default `networks.lora` |
| `network_dim` | Network Dim. Default `32` |
| `network_alpha` | Network Alpha. Default `16` |
| `network_train_unet_only` | **Hidden.** Train On = Unet |
| `network_train_text_encoder_only` | **Hidden.** Train On = TE |
| `noise_offset` | Noise Offset = Yes, or Yes W/ Random Strength |
| `noise_offset_random_strength` | **Hidden.** Noise Offset = Yes W/ Random Strength |
| `multires_noise_iterations` | Multires Noise iterations, while Multires Noise is on |
| `multires_noise_discount` | Multires Noise discount, while Multires Noise is on |
| `ip_noise_gamma` | IP Noise Gamma = Yes, or Yes W/ Random Strength |
| `ip_noise_gamma_random_strength` | **Hidden.** IP Noise Gamma = Yes W/ Random Strength |
| `zero_terminal_snr` | Zero Terminal SNR |
| `min_snr_gamma` | Min SNR Gamma, while that checkbox is on |
| `network_dropout` | Network Dropout, while that checkbox is on |
| `loss_type` | Loss Type. Values: `l2`, `l1`, `huber`, `smooth_l1`. Default `l2` |
| `huber_schedule` | Huber Schedule, only while Loss Type is Huber. Values: `snr`, `exponential`, `constant` |
| `huber_c` | Huber "C", only while Loss Type is Huber |
| `huber_scale` | Huber Scale, only while Loss Type is Huber |

Nested freeform dict, key `network_args`. Pre-seeded on a fresh screen (the user can delete them):

- `conv_dim` = `32`
- `conv_alpha` = `16`

Any other name/value the user adds is passed through.

## Optimizer / scheduler

Saved as `optimizer_scheduler_args`.

| Argument | Control |
| --- | --- |
| `optimizer_type` | Optimizer Type. Presets: `AdamW8bit`, `PagedAdamW8bit`, `Lion8bit`, `DAdaptAdam`, `AdaFactor`. User Defined Optimizer writes the text as-is. Default `AdamW8bit` |
| `lr_scheduler` | LR Scheduler presets: `cosine_with_restarts`, `cosine`, `polynomial`, `constant`, `constant_with_warmup`, `linear`, `adafactor`. Default `cosine_with_restarts`. Removed when User Defined LR Scheduler is on |
| `lr_scheduler_type` | **Hidden.** Written only while User Defined LR Scheduler is on |
| `unet_lr` | Unet Learning Rate. Default `1e-4`, stored as a float |
| `text_encoder_lr` | Text Encoder Learning Rate. Default `1e-4`, stored as a float |
| `lr_scheduler_num_cycles` | Cycles. Only while the preset scheduler is `cosine_with_restarts`. Default `1` |
| `lr_warmup_steps` | **Hidden name.** Warmup Ratio. Only while the preset scheduler is `constant_with_warmup` |
| `lr_scheduler_power` | Polynomial Power. Only while the preset scheduler is `polynomial` |

Nested freeform dicts, empty until the user adds rows:

- `optimizer_args`
- `lr_scheduler_args`

## Output

Saved as `output_args`.

| Argument | Control |
| --- | --- |
| `output_dir` | Model Output Path |
| `output_name` | Output Base Name |
| `save_every_n_epochs` | Save each = Epochs. Default `1` |
| `save_every_n_steps` | **Hidden.** Save each = Steps |
| `save_state` | **Hidden.** Save State = Yes, or Yes W/ Train End |
| `save_state_on_train_end` | **Hidden.** Save State = Yes W/ Train End |

### Sample group

Written only while the Sample group is checked.

| Argument | Control |
| --- | --- |
| `sample_prompts` | Sample prompt File |
| `sample_sampler` | Sampler. Values: `ddim`, `pndm`, `lms`, `euler`, `euler_a`, `heun`, `dpm_2`, `dpm_2_a`, `dpmsolver`, `dpmsolver++`, `dpmsingle`, `k_lms`, `k_euler`, `k_euler_a`, `k_dpm_2`, `k_dpm_2_a` |
| `sample_at_first` | Sample First Step |
| `sample_every_n_epochs` | Sample Every = Epochs |
| `sample_every_n_steps` | **Hidden.** Sample Every = Steps |

### Validation group

Written only while the Validation group is checked.

| Argument | Control |
| --- | --- |
| `validate_every_n_epochs` | Validate Every = Epochs |
| `validate_every_n_steps` | **Hidden.** Validate Every = Steps |
| `max_validation_steps` | Validation Steps |
| `validation_seed` | Validation Seed |

### Logging group

Written only while the Logging group is checked.

| Argument | Control |
| --- | --- |
| `logging_dir` | Logging Output Folder |
| `log_prefix` | Log Name Prefix |
| `log_with` | Log Tool. Values: `tensorboard`, `wandb`, `all` (UI label "Both") |
| `wandb_run_name` | Wandb Run Name. Only while Log Tool is Wandb or Both |
| `wandb_api_key` | Wandb Api Key. Only while Log Tool is Wandb or Both |

## Resource saving

Saved as `resource_saving_args`.

| Argument | Control |
| --- | --- |
| `cache_latents` | **Hidden.** Cache Latents = Yes, or Yes + to disk |
| `cache_latents_to_disk` | **Hidden.** Cache Latents = Yes + to disk |
| `cache_text_encoder_outputs` | **Hidden.** Cache TE = Yes, or Yes + to Disk |
| `cache_text_encoder_outputs_to_disk` | **Hidden.** Cache TE = Yes + to Disk |
| `fused_backwards_pass` | Fused Backwards Pass |
| `sdpa` | sdpa. Default `True` |
| `mixed_precision` | Mixed Precision. Values: `bf16`, `fp16`, `no`. Default `bf16`. Forced to `bf16` or `fp16` when Full Precision is BF16 or FP16 |
| `memory_efficient_attention` | Memory Effective Attention |
| `full_bf16` | **Hidden.** Full Precision = BF16 |
| `full_fp16` | **Hidden.** Full Precision = FP16 |
| `gradient_checkpointing` | Gradient Checkpointing |
| `fp8_base` | **Hidden.** FP8 = Base Model (Unet + Text Encoder) |
| `fp8_base_unet` | **Hidden.** FP8 = Unet Only |
| `gradient_accumulation_steps` | Gradient Accumulation Steps. Default `1` |

## Dataset general

Saved as `dataset_args`.

| Argument | Control |
| --- | --- |
| `enable_bucket` | **Always. Hidden.** Hardcoded `True` |
| `batch_size` | Batch Size. Default `1` |
| `skip_image_resolution` | Minimum Image Resolution, while that checkbox is on. Stored as `"width,height"` |
| `bucket_no_upscale` | Don't Upscale Images |
| `min_bucket_reso` | Bucket Resolution Min. Default `512` |
| `max_bucket_reso` | Bucket Resolution Max. Default `2048` |

Nested freeform dict: `user_defined_dataset_args` (General Dataset Args rows).

## Dataset subset

Each entry of `dataset_args.datasets`.

| Argument | Control |
| --- | --- |
| `image_dir` | Dataset Folder |
| `num_repeats` | Number of Repeats. Default `1` |
| `keep_tokens` | Keep Tokens, while that checkbox is on |
| `caption_extension` | Caption Extension. Values: `.txt`, `.caption`. Default `.txt` |
| `caption_prefix` | Caption Prefix, while that checkbox is on |
| `caption_suffix` | Caption Suffix, while that checkbox is on |
| `shuffle_caption` | Shuffle Captions |
| `enable_wildcard` | Enable Wildcard |
| `keep_tokens_separator` | Keep Tokens Separator, while that checkbox is on |
| `random_crop` | Random Crop |
| `color_aug` | Color Augment |
| `flip_aug` | Flip Augment |
| `is_reg` | **Hidden name.** Regulation Images |
| `caption_dropout_every_n_epochs` | Caption Dropout Every, while that checkbox is on |
| `caption_dropout_rate` | Caption Dropout Rate, while that checkbox is on |
| `caption_tag_dropout_rate` | Caption Tag Dropout Rate, while that checkbox is on |
| `resize_interpolation` | Resize Interpolation. Values: `area`, `lanczos`, `nearest`, `bilinear`, `linear`, `bicubic`, `cubic`. Default `area` |
| `title` | **Hidden.** UI-only subset name, stored on the subset dict |

Nested freeform dict: `user_defined_dataset_args` (per-subset User Args rows).

## General user input

Saved as `general_user_input_args`.

Open-ended name/value rows. No fixed argument list. SDXL loads this panel.

## Flat list

Closed set, for diffing against other models. **92 named arguments.** Freeform buckets and the UI-only `title` key are listed after this.

```text
batch_size
bucket_no_upscale
cache_latents
cache_latents_to_disk
cache_text_encoder_outputs
cache_text_encoder_outputs_to_disk
caption_dropout_every_n_epochs
caption_dropout_rate
caption_extension
caption_prefix
caption_suffix
caption_tag_dropout_rate
color_aug
enable_bucket
enable_wildcard
flip_aug
fp8_base
fp8_base_unet
full_bf16
full_fp16
fused_backwards_pass
gradient_accumulation_steps
gradient_checkpointing
huber_c
huber_scale
huber_schedule
image_dir
ip_noise_gamma
ip_noise_gamma_random_strength
is_reg
keep_tokens
keep_tokens_separator
log_prefix
log_with
logging_dir
loss_type
lr_scheduler
lr_scheduler_num_cycles
lr_scheduler_power
lr_scheduler_type
lr_warmup_steps
max_bucket_reso
max_train_epochs
max_train_steps
max_validation_steps
memory_efficient_attention
min_bucket_reso
min_snr_gamma
mixed_precision
multires_noise_discount
multires_noise_iterations
network_alpha
network_dim
network_dropout
network_module
network_train_text_encoder_only
network_train_unet_only
no_half_vae
noise_offset
noise_offset_random_strength
num_repeats
optimizer_type
output_dir
output_name
pretrained_model_name_or_path
random_crop
resolution
resize_interpolation
sample_at_first
sample_every_n_epochs
sample_every_n_steps
sample_prompts
sample_sampler
save_every_n_epochs
save_every_n_steps
save_state
save_state_on_train_end
scale_v_pred_loss_like_noise_pred
sdpa
seed
shuffle_caption
skip_image_resolution
text_encoder_lr
unet_lr
vae
v_parameterization
validate_every_n_epochs
validate_every_n_steps
validation_seed
wandb_api_key
wandb_run_name
zero_terminal_snr
```

Pre-seeded inside `network_args` (visible as rows, not top-level flags):

- `conv_alpha`
- `conv_dim`

Open-ended passthrough containers, not part of the 92:

- `network_args`
- `optimizer_args`
- `lr_scheduler_args`
- `user_defined_dataset_args` (dataset general, and again on each subset)
- `general_user_input_args`

UI-only key stored with each subset: `title`.
