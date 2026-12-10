# Anima LoRA arguments (temporary)

Source: the SD1.x and SDXL UI inventories, checked against `anima_train_network.py` in `LoRA_Easy_Training_Scripts_Backend/sd_scripts/`.

This is a working stock-take for an Anima LoRA screen, not a finished inventory. Every argument below is for LoRA training with `anima_train_network.py` and `networks.lora_anima`. The script builds its parser from `train_network.setup_parser()`, then adds the DiT arguments and `add_anima_training_arguments()`. That shared parser still lists Stable Diffusion flags, and a few learning-rate flags, that this LoRA run never reads.

## How to read this

- **Used** means `anima_train_network.py`, `networks.lora_anima`, or the shared dataset loader reads the value while training the LoRA.
- **Ignored** means the name is on the parser (or only on the SD UI) and this LoRA run does not apply it.
- Dataset keys live in the dataset toml (`--dataset_config`), not in the training toml. The trainer maps CLI `train_batch_size` to dataset `batch_size`, and CLI `dataset_repeats` to subset `num_repeats`.

## Required, and not in the SD inventories

| Argument | Role |
| --- | --- |
| `pretrained_model_name_or_path` | Anima DiT `.safetensors`. Same name as the SD base-model field. Required. |
| `qwen3` | Qwen3-0.6B text encoder, file or directory. Required. The text encoder stays frozen unless a text-encoder LoRA is trained. |
| `vae` | Qwen-Image VAE. Required. The SD screens treat VAE as optional. |

`network_module` must be `networks.lora_anima`. The SD presets `networks.lora`, `networks.loha`, and `networks.lokr` target a U-Net, so they do not build an Anima LoRA.

## Arguments only this LoRA run adds

These are on `anima_train_network.py` and are not in the SD1.x or SDXL closed sets. The LoRA training step reads each of them.

### Model

| Argument | Default | Notes |
| --- | --- | --- |
| `qwen3` | none | Required. See above. |
| `llm_adapter_path` | none | Separate LLM adapter weights. If omitted, the adapter is loaded from the DiT file when `llm_adapter.out_proj.weight` is present. |
| `t5_tokenizer_path` | bundled `configs/t5_old/` | Tokenizer files only. T5 weights are not loaded. |

### Flow / loss

| Argument | Default | Notes |
| --- | --- | --- |
| `timestep_sampling` | `sigmoid` | `sigma`, `uniform`, `sigmoid`, `shift`, `flux_shift` |
| `discrete_flow_shift` | `1.0` | Applied for `sigma` and `shift`. Ignored for `sigmoid`, `uniform`, and `flux_shift`. |
| `sigmoid_scale` | `1.0` | Scale for `sigmoid`, `shift`, and `flux_shift`. |
| `weighting_scheme` | `uniform` | `sigma_sqrt`, `logit_normal`, `mode`, `cosmap`, `none`, `uniform`. `none` matches `uniform`. This replaces `min_snr_gamma`. |
| `logit_mean` | `0.0` | Only for `weighting_scheme=logit_normal`. |
| `logit_std` | `1.0` | Only for `weighting_scheme=logit_normal`. |
| `mode_scale` | `1.29` | Only for `weighting_scheme=mode`. |
| `qwen3_max_token_length` | `512` | |
| `t5_max_token_length` | `512` | |

`show_timesteps` (`console` or `image`), `show_timesteps_resolution` (default `1024`), and `show_timesteps_offset` (default `0.0`) print the timestep distribution and exit. They are debug flags, not training controls.

### Attention, VAE, memory

| Argument | Default | Notes |
| --- | --- | --- |
| `attn_mode` | none, which means torch | `torch`, `xformers`, `flash`, `sageattn`, `sdpa`. A choice of `sdpa` is rewritten to `torch`. `xformers` requires `split_attn`. `sageattn` is inference only. This overrides the legacy `xformers` flag. |
| `split_attn` | off | Required with `attn_mode=xformers`. Cannot be combined with `compile_fullgraph`. |
| `vae_chunk_size` | off | Even integer. Spatial chunking for the 3D VAE. Little effect once `qwen_image_vae_2d` is on. |
| `vae_disable_cache` | off | Drops the 3D VAE's internal cache. No-op on the 2D VAE. |
| `qwen_image_vae_2d` | off | Converts official Qwen-Image VAE weights to the image-only 2D VAE on load. |
| `blocks_to_swap` | none | Transformer blocks kept on CPU. Cannot be combined with `cpu_offload_checkpointing` or `unsloth_offload_checkpointing`. |
| `unsloth_offload_checkpointing` | off | Turns `gradient_checkpointing` on. Cannot be combined with `cpu_offload_checkpointing` or `blocks_to_swap`. |
| `compile` | off | Per-block `torch.compile` on the DiT. Cannot be combined with the legacy `torch_compile` flag. |
| `compile_backend` | `inductor` | |
| `compile_mode` | `default` | `default`, `reduce-overhead`, `max-autotune`, `max-autotune-no-cudagraphs` |
| `compile_dynamic` | none | `true`, `false`, `auto` |
| `compile_fullgraph` | off | |
| `compile_cache_size_limit` | PyTorch default | |
| `cuda_allow_tf32` | off | |
| `cuda_cudnn_benchmark` | off | |
| `text_encoder_batch_size` | dataset batch size | Batch size while caching Qwen3 outputs. |

Per-module LoRA rank and learning rate are not separate CLI flags. They go in `network_args` as `network_reg_dims` and `network_reg_lrs`. See the next section.

## `network_args` keys for `networks.lora_anima`

Passed as `key=value` strings. The SD screen pre-seeds `conv_dim` and `conv_alpha`. `lora_anima` does not read those two names.

| Key | Notes |
| --- | --- |
| `train_llm_adapter` | `True` adds LoRA on `LLMAdapterTransformerBlock`. |
| `exclude_patterns` | Extra regexes, `re.fullmatch` on the module name. The built-in exclude is `.*(_modulation\|_norm\|_embedder\|final_layer).*`. |
| `include_patterns` | Force-include, overriding excludes. Use this to train `final_layer`. |
| `network_reg_dims` | `pattern=rank` pairs, comma-separated. Overrides `network_dim` for matching LoRA modules. Example: `.*self_attn.*=8,.*cross_attn.*=4,.*mlp.*=8` |
| `network_reg_lrs` | `pattern=lr` pairs. Overrides the LoRA learning rate for matching modules. Example: `.*self_attn.*=1e-4,.*cross_attn.*=5e-5,.*llm_adapter.*=5e-5` |
| `rank_dropout` | |
| `module_dropout` | |
| `loraplus_lr_ratio` | LoRA+ ratio for both DiT and text encoder. |
| `loraplus_unet_lr_ratio` | LoRA+ ratio for the DiT only. |
| `loraplus_text_encoder_lr_ratio` | LoRA+ ratio for Qwen3 only. |
| `verbose` | `True` prints every LoRA module and its rank. |

Default LoRA targets are `self_attn`, `cross_attn`, and `mlp` inside each `Block`. Qwen3 LoRA is created only when `network_train_unet_only` is off and `cache_text_encoder_outputs` is off.

## SD screen arguments this LoRA run uses

76 names from the SD closed sets. Defaults below are the trainer defaults when they differ from the SDXL screen.

### General

| Argument | Notes |
| --- | --- |
| `pretrained_model_name_or_path` | DiT path. Required. |
| `vae` | Qwen-Image VAE. Required. |
| `no_half_vae` | VAE stays fp32. |
| `resolution` | Dataset resolution, `"width,height"`. |
| `max_train_epochs` | |
| `max_train_steps` | |
| `seed` | |

### Network

| Argument | Notes |
| --- | --- |
| `network_module` | `networks.lora_anima` |
| `network_dim` | Trainer fallback inside `lora_anima` is `4` when this is omitted. The SD screens default to `32`. |
| `network_alpha` | Trainer fallback is `1.0` when this is omitted. The SD screens default to `16`. |
| `network_dropout` | Passed through as neuron dropout. |
| `network_train_unet_only` | Train the DiT LoRA only. |
| `network_train_text_encoder_only` | Train the Qwen3 LoRA only. |
| `loss_type` | `l2` (default), `l1`, `huber`, `smooth_l1`. Still applied on the rectified-flow target. |
| `huber_schedule` | Only for Huber. `snr` (default), `exponential`, `constant`. |
| `huber_c` | Only for Huber. Default `0.1`. |
| `huber_scale` | Only for Huber. Default `1.0`. |
| `unet_lr` | Learning rate for the DiT LoRA. The SD screens label this Unet. |
| `text_encoder_lr` | Learning rate for the Qwen3 LoRA. |

`learning_rate` (default `2e-6`) is the fallback LoRA learning rate when `unet_lr` and `text_encoder_lr` are unset. The SD screens do not emit it. Finer per-module LoRA rates use `network_reg_lrs`, not a separate CLI flag.

### Optimizer / scheduler

| Argument | Notes |
| --- | --- |
| `optimizer_type` | |
| `lr_scheduler` | |
| `lr_scheduler_type` | Used when a custom scheduler replaces `lr_scheduler`. |
| `lr_scheduler_num_cycles` | |
| `lr_warmup_steps` | |
| `lr_scheduler_power` | |

`optimizer_args` and `lr_scheduler_args` stay freeform lists of `key=value` strings.

### Output, sample, validation, logging

| Argument | Notes |
| --- | --- |
| `output_dir` | |
| `output_name` | |
| `save_every_n_epochs` | |
| `save_every_n_steps` | |
| `save_state` | |
| `save_state_on_train_end` | |
| `sample_prompts` | Prompt file. Also cached when text-encoder outputs are cached. |
| `sample_at_first` | |
| `sample_every_n_epochs` | |
| `sample_every_n_steps` | |
| `validate_every_n_epochs` | |
| `validate_every_n_steps` | |
| `max_validation_steps` | |
| `validation_seed` | |
| `logging_dir` | |
| `log_prefix` | |
| `log_with` | `tensorboard`, `wandb`, `all` |
| `wandb_run_name` | |
| `wandb_api_key` | |

Sampling is rectified flow. Width, height, steps, scale, seed, and `flow_shift` come from each line of the prompt file. The sampler ignores `sample_sampler`. If the prompt file omits size, the fallback is 512×512.

### Resource saving

| Argument | Notes |
| --- | --- |
| `mixed_precision` | `no`, `fp16`, `bf16`. Trainer default is `no`. The SD screens default to `bf16`. |
| `full_fp16` | Casts the LoRA network. Requires `mixed_precision=fp16`. |
| `full_bf16` | Casts the LoRA network. Requires `mixed_precision=bf16`. |
| `gradient_checkpointing` | |
| `gradient_accumulation_steps` | |
| `cache_latents` | |
| `cache_latents_to_disk` | Also turns `cache_latents` on. |
| `cache_text_encoder_outputs` | Caches Qwen3. Blocks text-encoder LoRA. See the dataset caveat below. |
| `cache_text_encoder_outputs_to_disk` | Also turns `cache_text_encoder_outputs` on. |

`fp8_base` and `fp8_base_unet` are forced off with a warning.

Attention for the DiT is `attn_mode`, not `sdpa`, `xformers`, or `memory_efficient_attention`.

### Dataset general

| Argument | Trainer default |
| --- | --- |
| `enable_bucket` | off, unless the dataset toml sets it. The SD screens hardcode `True`. |
| `batch_size` | `1` |
| `skip_image_resolution` | unset |
| `bucket_no_upscale` | off |
| `min_bucket_reso` | `256` |
| `max_bucket_reso` | `1024` |
| `bucket_reso_steps` | `64`. Not on the SD screens. Must be divisible by the bucket step the loader checks. |

### Dataset subset

| Argument | Notes |
| --- | --- |
| `image_dir` | |
| `num_repeats` | |
| `keep_tokens` | |
| `caption_extension` | Trainer subset default is `.caption`. The SD screens default to `.txt`. |
| `caption_prefix` | |
| `caption_suffix` | |
| `shuffle_caption` | Refused while `cache_text_encoder_outputs` is on. |
| `enable_wildcard` | With text-encoder caching, the wildcard is resolved once, when the cache is built. |
| `keep_tokens_separator` | |
| `random_crop` | Refused while latent caching is on. |
| `color_aug` | Refused while latent caching is on. |
| `flip_aug` | |
| `is_reg` | |
| `caption_dropout_every_n_epochs` | Applied while captions are read. A text-encoder cache is built once, so this does not re-drop each epoch after caching. |
| `caption_dropout_rate` | Kept alongside a text-encoder cache and applied at train time. Changing it requires deleting the cache. |
| `caption_tag_dropout_rate` | Refused while `cache_text_encoder_outputs` is on. |
| `resize_interpolation` | `lanczos`, `nearest`, `bilinear`, `linear`, `bicubic`, `cubic`, `area` |

`token_warmup_step` above `0` is also refused while text-encoder outputs are cached. That flag is not on the SD screens.

## SD screen arguments this LoRA run ignores

17 names from the SD closed sets. The parser still accepts most of them, so a copied SD config will not error. The LoRA step does not use them.

| Argument | Why it drops out |
| --- | --- |
| `clip_skip` | Qwen3 has no CLIP skip. |
| `v_parameterization` | Rectified flow. The Anima noise step never reads this. |
| `scale_v_pred_loss_like_noise_pred` | `post_process_loss` returns the loss unchanged. |
| `zero_terminal_snr` | Anima replaces the noise scheduler and does not rewrite betas. |
| `min_snr_gamma` | Same. LoRA loss weighting is `weighting_scheme`. |
| `noise_offset` | The LoRA step samples flow noise itself and does not call the SD noise helper. |
| `noise_offset_random_strength` | Same. |
| `multires_noise_iterations` | Same. |
| `multires_noise_discount` | Same. |
| `ip_noise_gamma` | Same. |
| `ip_noise_gamma_random_strength` | Same. |
| `sample_sampler` | LoRA sampling is flow matching. The DDIM / Euler / DPM list is unused. |
| `sdpa` | Not read. Set `attn_mode`. |
| `memory_efficient_attention` | UI name. The trainer flag is `mem_eff_attn`, and the LoRA loader does not read that either. |
| `fused_backwards_pass` | UI name. The trainer flag is `fused_backward_pass`. This LoRA run does not fuse the backward. |
| `fp8_base` | Forced off. |
| `fp8_base_unet` | Forced off. |

The parser also accepts `v2`, `self_attn_lr`, `cross_attn_lr`, `mlp_lr`, `mod_lr`, and `llm_adapter_lr`. None of them change the LoRA. Per-module LoRA learning rates belong in `network_reg_lrs`.

## Flat lists

### Used SD names (76)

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
full_bf16
full_fp16
gradient_accumulation_steps
gradient_checkpointing
huber_c
huber_scale
huber_schedule
image_dir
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
min_bucket_reso
mixed_precision
network_alpha
network_dim
network_dropout
network_module
network_train_text_encoder_only
network_train_unet_only
no_half_vae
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
save_every_n_epochs
save_every_n_steps
save_state
save_state_on_train_end
seed
shuffle_caption
skip_image_resolution
text_encoder_lr
unet_lr
vae
validate_every_n_epochs
validate_every_n_steps
validation_seed
wandb_api_key
wandb_run_name
```

### Ignored SD names (17)

```text
clip_skip
fp8_base
fp8_base_unet
fused_backwards_pass
ip_noise_gamma
ip_noise_gamma_random_strength
memory_efficient_attention
min_snr_gamma
multires_noise_discount
multires_noise_iterations
noise_offset
noise_offset_random_strength
sample_sampler
scale_v_pred_loss_like_noise_pred
sdpa
v_parameterization
zero_terminal_snr
```

### Names only this LoRA run adds

```text
attn_mode
blocks_to_swap
compile
compile_backend
compile_cache_size_limit
compile_dynamic
compile_fullgraph
compile_mode
cuda_allow_tf32
cuda_cudnn_benchmark
discrete_flow_shift
llm_adapter_path
logit_mean
logit_std
mode_scale
qwen3
qwen3_max_token_length
qwen_image_vae_2d
sigmoid_scale
split_attn
t5_max_token_length
t5_tokenizer_path
text_encoder_batch_size
timestep_sampling
unsloth_offload_checkpointing
vae_chunk_size
vae_disable_cache
weighting_scheme
```
