# LoRA_Easy_Training_Scripts

A set of training scripts written in python for use in Kohya's [SD-Scripts](https://github.com/kohya-ss/sd-scripts).

## THIS IS A COMPLETE REWRITE

## Table of contents

- [Installation](#installation)
  - [Windows](#windows)
  - [Linux](#linux)
- [Colab](#colab)
- [Usage](#usage)
- [Development](#development)

## Installation

### Windows

As the project now uses UV, it's required for you to have [UV](https://docs.astral.sh/uv/getting-started/installation/) installed

As of right now, I don't have a unified installer, the frontend and backend must be installed separately.

for the frontend (the UI), do the following in a terminal:
```
git clone https://github.com/derrian-distro/LoRA_Easy_Training_Scripts -b rewrite
cd LoRA_Easy_Training_Scripts
uv sync
```
after that, the frontend is ready to go

for the backend (the server, this is required.), do the following in a terminal, make sure to clone this to another folder, not inside the LoRA_Easy_Training_Scripts folder that was cloned before:
```
git clone https://github.com/derrian-distro/LoRA_Easy_Training_Scripts_backend -b rewrite
cd LoRA_Easy_Training_Scripts_backend
install_scripts/install.bat
```
it'll handle everything for you, to ensure that sd-scripts is properly installed alongside the server

### Linux

linux is very similar

frontend:
```
git clone https://github.com/derrian-distro/LoRA_Easy_Training_Scripts -b rewrite
cd LoRA_Easy_Training_Scripts
uv sync
```

and backend:
```
git clone https://github.com/derrian-distro/LoRA_Easy_Training_Scripts_backend -b rewrite
cd LoRA_Easy_Training_Scripts_backend
./install_scripts/install.sh
```

## Usage

As of right now, the process to get everything running is to do the following:
```
open a terminal
navigate to LoRA_Easy_Training_scripts
and type one of the following:
uv run main.py --model_type=SD1.X
uv run main.py --model_type=SDXL
uv run main.py --model_type=Anima
```
This will boot up the UI, next open up another terminal, navigate to LoRA_Easy_Training_Scripts_backend, and type
```
uv run main.py
```
it will look like it's hanging, there is no init log, however it is running

now, you can config your training run like usual, and when you are ready, click "connect" then "start training"

config saving is as it was, still usable, however old configs might not load properly

### Note: While a remote mode is planned, it is currently not implemented, you can still use it remotely, it will just be a bit more manual

## Development

Since you will have everything installed if you have gone through the install process, the only extra thing required would be Qt Designer for editing the UI.
