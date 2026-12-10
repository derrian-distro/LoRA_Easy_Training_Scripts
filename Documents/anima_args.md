# Anima LoRA Training — Args Checklist

## Model
- [X] `pretrained_model_name_or_path` — Anima DiT `.safetensors` (required) - Base Model
- [X] `qwen3` — Qwen3-0.6B text encoder path (required) - Qwen Model
- [X] `vae` — Qwen-Image VAE (required)
- [S] `llm_adapter_path` — separate LLM adapter weights (optional, loads from DiT if omitted)
- [S] `t5_tokenizer_path` — T5 tokenizer files (optional, defaults to bundled)
- [X] `no_half_vae` — keep VAE in fp32
- [S] `qwen3_max_token_length` — (default 512)
- [S] `t5_max_token_length` — (default 512)
- [X] `max_train_epochs`
- [X] `max_train_steps`
- [X] `seed`

## Network / LoRA
- [S] `network_module` — must be `networks.lora_anima` - skip then, still allow user input
- [X] `network_dim` — LoRA rank (trainer fallback: 4)
- [X] `network_alpha` — LoRA alpha (trainer fallback: 1.0)
- [X] `network_dropout` — neuron dropout
- [X] `network_train_unet_only` — train DiT LoRA only
- [X] `network_train_text_encoder_only` — train Qwen3 LoRA only
- [X] `loss_type` — `l2`, `l1`, `huber`, `smooth_l1`
- [X] `huber_schedule` — `snr`, `exponential`, `constant` (Huber only)
- [X] `huber_c` — Huber constant (default 0.1)
- [X] `huber_scale` — Huber scale (default 1.0)
- [S] `learning_rate` — fallback LoRA LR (default 2e-6, used when the above are unset)

## Flow / Loss
- [X] `timestep_sampling` — `sigma`, `uniform`, `sigmoid`, `shift`, `flux_shift`
- [X] `weighting_scheme` — `sigma_sqrt`, `logit_normal`, `mode`, `cosmap`, `none`, `uniform`
- [X] `discrete_flow_shift` — for `sigma`/`shift` (default 1.0)
- [X] `sigmoid_scale` — for `sigmoid`/`shift`/`flux_shift` (default 1.0)
- [X] `logit_mean` — for `weighting_scheme=logit_normal` (default 0.0)
- [X] `logit_std` — for `weighting_scheme=logit_normal` (default 1.0)
- [X] `mode_scale` — for `weighting_scheme=mode` (default 1.29)

## Optimizer / Scheduler
- [X] `unet_lr` — learning rate for DiT LoRA
- [X] `text_encoder_lr` — learning rate for Qwen3 LoRA
- [X] `optimizer_type`
- [X] `optimizer_args` — freeform `key=value` list
- [X] `lr_scheduler`
- [X] `lr_scheduler_type`
- [X] `lr_scheduler_num_cycles`
- [X] `lr_warmup_steps`
- [X] `lr_scheduler_power`
- [X] `lr_scheduler_args` — freeform `key=value` list

## Attention / Compile / CUDA
- [X] `attn_mode` — `torch`, `xformers`, `flash`, `sageattn`, `sdpa`
- [X] `split_attn` — required with `attn_mode=xformers`
- [S] `compile` — per-block `torch.compile`
- [S] `compile_backend` — default `inductor`
- [S] `compile_mode` — `default`, `reduce-overhead`, `max-autotune`, `max-autotune-no-cudagraphs`
- [S] `compile_dynamic` — `true`, `false`, `auto`
- [S] `compile_fullgraph`
- [S] `compile_cache_size_limit`
- [S] `cuda_allow_tf32`
- [S] `cuda_cudnn_benchmark`

## VAE / Memory
- [X] `vae_chunk_size` — spatial chunking for 3D VAE
- [X] `vae_disable_cache` — drops 3D VAE internal cache
- [X] `qwen_image_vae_2d` — convert to image-only 2D VAE
- [X] `blocks_to_swap` — keep N transformer blocks on CPU
- [S] `unsloth_offload_checkpointing`
- [X] `text_encoder_batch_size` — batch size when caching Qwen3 outputs

## Resource Saving
- [S] `mixed_precision` — `no`, `fp16`, `bf16` (trainer default: `no`)
- [S] `full_fp16` — requires `mixed_precision=fp16`
- [X] `full_bf16` — requires `mixed_precision=bf16`
- [X] `gradient_checkpointing`
- [X] `gradient_accumulation_steps`
- [X] `cache_latents`
- [X] `cache_latents_to_disk`
- [X] `cache_text_encoder_outputs`
- [X] `cache_text_encoder_outputs_to_disk`

## Output / Save
- [X] `output_dir`
- [X] `output_name`
- [X] `save_every_n_epochs`
- [X] `save_every_n_steps`
- [X] `save_state`
- [X] `save_state_on_train_end`

## Sampling / Validation
- [X] `sample_prompts` — prompt file
- [X] `sample_at_first`
- [X] `sample_every_n_epochs`
- [X] `sample_every_n_steps`
- [X] `validate_every_n_epochs`
- [X] `validate_every_n_steps`
- [X] `max_validation_steps`
- [X] `validation_seed`

## Logging
- [X] `logging_dir`
- [X] `log_prefix`
- [X] `log_with` — `tensorboard`, `wandb`, `all`
- [X] `wandb_run_name`
- [X] `wandb_api_key`

## Dataset — General
- [S] `enable_bucket`
- [X] `batch_size`
- [X] `skip_image_resolution`
- [X] `bucket_no_upscale`
- [X] `min_bucket_reso`
- [X] `max_bucket_reso`
- [X] `bucket_reso_steps`

## Dataset — Subset (per directory)
- [X] `image_dir`
- [X] `num_repeats`
- [X] `keep_tokens`
- [X] `caption_extension`
- [X] `caption_prefix`
- [X] `caption_suffix`
- [X] `shuffle_caption`
- [X] `enable_wildcard`
- [X] `keep_tokens_separator`
- [X] `resolution` — `"width,height"`, required to be here because anima is a multi-resolution model
- [X] `random_crop`
- [X] `color_aug`
- [X] `flip_aug`
- [X] `is_reg`
- [X] `caption_dropout_every_n_epochs`
- [X] `caption_dropout_rate`
- [X] `caption_tag_dropout_rate`
- [X] `resize_interpolation` — `lanczos`, `nearest`, `bilinear`, `linear`, `bicubic`, `cubic`, `area`
- [X] `token_warmup_step`

## `network_args` keys (passed as `key=value` in `network_args`) - Technially Not Included.
- [ ] `train_llm_adapter` — add LoRA on LLM adapter blocks
- [ ] `exclude_patterns` — regex to exclude modules
- [ ] `include_patterns` — regex to force-include (overrides excludes)
- [ ] `network_reg_dims` — per-pattern LoRA rank overrides
- [ ] `network_reg_lrs` — per-pattern LoRA LR overrides
- [ ] `rank_dropout`
- [ ] `module_dropout`
- [ ] `loraplus_lr_ratio` — LoRA+ ratio (both DiT + text encoder)
- [ ] `loraplus_unet_lr_ratio` — LoRA+ ratio (DiT only)
- [ ] `loraplus_text_encoder_lr_ratio` — LoRA+ ratio (Qwen3 only)
- [ ] `verbose` — print every LoRA module + rank

---

## Excluded (accepted by parser but never read)

`clip_skip`, `v_parameterization`, `scale_v_pred_loss_like_noise_pred`, `zero_terminal_snr`, `min_snr_gamma`, `noise_offset`, `noise_offset_random_strength`, `multires_noise_iterations`, `multires_noise_discount`, `ip_noise_gamma`, `ip_noise_gamma_random_strength`, `sample_sampler`, `sdpa`, `memory_efficient_attention`, `fused_backwards_pass`, `fp8_base`, `fp8_base_unet`

## Excluded (debug-only, prints and exits)

`show_timesteps`, `show_timesteps_resolution`, `show_timesteps_offset`