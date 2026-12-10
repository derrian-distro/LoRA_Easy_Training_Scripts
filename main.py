import argparse
import sys
from typing import Literal, get_args

from PySide6.QtWidgets import QApplication

from UILogic.MainWindow import MainWindow

# TODO: add command line arguments for model type and backend mode


def main():
    model_type = Literal["SD1.X", "SDXL", "Anima"]
    backend_mode = Literal["local", "remote"]

    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--model_type", type=str, choices=get_args(model_type), default="SD1.X"
    )
    parser.add_argument(
        "--backend_mode", type=str, choices=get_args(backend_mode), default="local"
    )
    args = parser.parse_args()

    app = QApplication(sys.argv)
    window = MainWindow(app, model_type=args.model_type, backend_mode=args.backend_mode)
    window.show()
    app.exec()


if __name__ == "__main__":
    main()
