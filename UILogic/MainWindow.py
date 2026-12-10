import json
import threading
import time
import tomllib
from copy import deepcopy
from pathlib import Path
from typing import Literal

import requests
import tomli_w
from PySide6 import QtGui
from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon, QPixmap
from PySide6.QtWidgets import (
    QApplication,
    QFileDialog,
    QInputDialog,
    QLineEdit,
    QMainWindow,
    QMessageBox,
)
from requests.exceptions import ConnectionError

from BuiltUI.MainWindow import Ui_MainWindow
from Modules.BaseWidget import BaseWidget
from UILogic.Anima.InitializeMainWindow import (
    initialize_anima_arg_widgets,
    initialize_anima_dataset_widgets,
)
from UILogic.QueueItem import QueueItem
from UILogic.SD1.InitializeMainWindow import (
    initialize_sd1x_arg_widgets,
    initialize_sd1x_dataset_widgets,
)
from UILogic.SDXL.InitializeMainWindow import (
    initialize_sdxl_arg_widgets,
    initialize_sdxl_dataset_widgets,
)
from Utilities.DumpJson import dump_anima_config_to_json, dump_config_to_json


class MainWindow(QMainWindow):
    def __init__(
        self,
        app: QApplication | None = None,
        model_type: Literal["SD1.X", "SDXL", "Anima"] = "SD1.X",
        backend_mode: Literal["local", "remote"] = "local",
    ) -> None:
        super().__init__()
        self.model_type = model_type
        self.backend_mode = backend_mode
        self.arg_widgets: list[BaseWidget] = []
        self.backend_heartbeat_thread: threading.Thread | None = None
        self.training_thread: threading.Thread | None = None
        self.stop_hearbeat_thread: bool = False
        self.closing: bool = False

        self.app = app
        self.widget = Ui_MainWindow()
        self.setup_widget()
        self.setup_connections()

        # delete leftover queue_store files
        queue_store = Path("queue_store")
        if queue_store.exists():
            for file in queue_store.iterdir():
                if file.is_file():
                    file.unlink()

        self.queue_items: list[QueueItem] = []
        # this creates and sets the current_queue_item to the first item in the queue as this only runs on setup
        self.add_queue_item()
        self.current_queue_item: QueueItem = self.queue_items[-1]
        self.current_queue_item.set_icon_visible(True)

        # initialize the arg widgets, add them to the scroll area, and add them to the arg_widgets list
        self.initialize_arg_widgets()
        self.initialize_dataset_widgets()

    def setup_widget(self) -> None:
        self.widget.setupUi(self)
        self.setWindowTitle(f"LoRA Easy Training Scripts - {self.model_type}")
        layout = self.widget.MainWindowArgsScrollAreaWidget.layout()
        if layout is not None:
            layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        layout = self.widget.QueueScrollAreaWidget.layout()
        if layout is not None:
            layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.widget.MainWindowSplitter.setSizes([800, 250])
        self.widget.MainWindowSplitter.setCollapsible(0, False)
        self.widget.UpSelectQueueButton.setIcon(QIcon("Icons/chevron-up.svg"))
        self.widget.DownSelectQueueButton.setIcon(QIcon("Icons/chevron-down.svg"))
        self.widget.RemoveQueueItemButton.setIcon(QIcon("Icons/minus.svg"))
        self.widget.AddQueueItemButton.setIcon(QIcon("Icons/plus.svg"))
        self.widget.StatusLabel.setPixmap(QPixmap(str(Path("Icons/disconnected.svg"))))
        self.widget.ConnectButton.setStyleSheet(
            "padding-left: 2px; padding-right: 2px; padding-top: 3px; padding-bottom: 3px;"
        )

    def setup_connections(self) -> None:
        self.widget.ActionSave.triggered.connect(self.save_args)
        self.widget.ActionLoad.triggered.connect(self.load_args)
        self.widget.RemoveQueueItemButton.clicked.connect(
            lambda: self.remove_queue_item(self.current_queue_item)
        )
        self.widget.AddQueueItemButton.clicked.connect(self.add_queue_item)
        self.widget.ConnectButton.clicked.connect(self.connect_to_backend)
        self.widget.StartTrainingButton.clicked.connect(self.start_stop_training)
        self.widget.UpSelectQueueButton.clicked.connect(self.change_queue_selection_up)
        self.widget.DownSelectQueueButton.clicked.connect(
            self.change_queue_selection_down
        )

    def initialize_arg_widgets(self) -> None:
        if self.model_type == "SD1.X":
            initialize_sd1x_arg_widgets(self)
        if self.model_type == "SDXL":
            initialize_sdxl_arg_widgets(self)
        if self.model_type == "Anima":
            initialize_anima_arg_widgets(self)

    def initialize_dataset_widgets(self) -> None:
        if self.model_type == "SD1.X":
            initialize_sd1x_dataset_widgets(self)
        if self.model_type == "SDXL":
            initialize_sdxl_dataset_widgets(self)
        if self.model_type == "Anima":
            initialize_anima_dataset_widgets(self)

    def save_args(self) -> None:
        args: dict = {}
        if self.model_type not in ["SD1.X", "SDXL", "Anima"]:
            QMessageBox.critical(
                self, "Error", f"Invalid model type: {self.model_type}"
            )
            return
        args["meta_args"] = {
            "model_type": self.model_type,
            "persistent_data_loader_workers": True,
        }
        for widget in self.arg_widgets:
            args = widget.save_args(args)
        file, _ = QFileDialog.getSaveFileName(
            self, "Save Config", "", "Config Files (*.toml)"
        )
        if not file:
            return
        if not file.endswith(".toml"):
            file += ".toml"
        file = Path(file)
        try:
            with open(file, "wb") as f:
                tomli_w.dump(args, f)
        except Exception as e:  # noqa: BLE001
            QMessageBox.critical(self, "Error", f"Error saving config: {e}")
            return

    def load_args(self) -> None:
        # get config from dialog (in toml)
        file, _ = QFileDialog.getOpenFileName(
            self, "Load Config", "", "Config Files (*.toml)"
        )
        if not file:
            return
        try:
            with open(Path(file), "rb") as f:
                config: dict = tomllib.load(f)
                # prevent caching of the config file by deepcopying it
                config = deepcopy(config)
        except Exception as e:  # noqa: BLE001
            print(f"Error loading config: {e}")
            return
        meta_args: dict = config.get("meta_args", {})
        if meta_args.get("model_type", "") != self.model_type:
            response = QMessageBox.warning(
                self,
                "Warning",
                f"This config is not for {self.model_type} or is from an older version of the program, it can still be loaded, but it may not work as expected.",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                QMessageBox.StandardButton.No,
            )
            if response == QMessageBox.StandardButton.No:
                return
        for widget in self.arg_widgets:
            widget.load_args(config)

    def add_queue_item(self, name: str | None = None) -> None:
        toml_store = Path("queue_store")
        if not toml_store.exists():
            toml_store.mkdir()
        toml_name = f"{time.time()}.toml"
        toml_path = toml_store / toml_name

        self.queue_items.append(
            QueueItem(
                None,
                toml_path=toml_path,
                name=name if name else self.widget.QueueNameInput.text(),
            )
        )
        layout = self.widget.QueueScrollAreaWidget.layout()
        if layout is not None:
            layout.addWidget(self.queue_items[-1])
        self.queue_items[-1].load_item.connect(self.load_queue_item)
        self.queue_items[-1].set_icon_visible(False)
        self.save_queue_item(queue_item=self.queue_items[-1])

    def remove_queue_item(self, queue_item: QueueItem) -> None:
        if len(self.queue_items) == 1:
            self.queue_items[0].set_name(self.widget.QueueNameInput.text())
            self.save_queue_item(queue_item=self.queue_items[0])
            return
        index = -1
        if queue_item == self.current_queue_item:
            index = self.queue_items.index(queue_item)
        layout = self.widget.QueueScrollAreaWidget.layout()
        if layout is not None:
            layout.removeWidget(queue_item)
        queue_item.toml_path.unlink(True)
        self.queue_items.remove(queue_item)
        queue_item.deleteLater()

        # if the current queue item was removed, load the new current queue item
        if index != -1:
            if index == len(self.queue_items):
                index -= 1
                index = max(index, 0)
            if len(self.queue_items) == 0:
                self.add_queue_item(name="test2")
            self.current_queue_item = self.queue_items[index]
            self.current_queue_item.set_icon_visible(True)
            self.load_queue_item(self.current_queue_item)

    def save_queue_item(self, queue_item: QueueItem) -> None:
        args: dict = {
            "meta_args": {
                "model_type": self.model_type,
            },
        }
        for widget in self.arg_widgets:
            args = widget.save_args(args)
        try:
            with open(queue_item.toml_path, "wb") as f:
                tomli_w.dump(args, f)
        except Exception as e:  # noqa: BLE001
            QMessageBox.critical(self, "Error", f"Error saving config: {e}")
            return

    def load_queue_item(self, queue_item: QueueItem) -> None:
        if queue_item == self.current_queue_item:
            return
        self.save_queue_item(queue_item=self.current_queue_item)
        self.current_queue_item.set_icon_visible(False)
        try:
            with open(queue_item.toml_path, "rb") as f:
                config: dict = tomllib.load(f)
                config = deepcopy(config)
                for widget in self.arg_widgets:
                    widget.load_args(config)
                self.current_queue_item = queue_item
                self.current_queue_item.set_icon_visible(True)
        except Exception as e:  # noqa: BLE001
            print(f"Error loading queue item: {e}")
            response = QMessageBox.critical(
                self,
                "Error Loading Queue Item",
                "Error loading queue item, stored config may be corrupted or didn't save correctly.\nwould you like to save a new config with currently set settings?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                QMessageBox.StandardButton.No,
            )
            if response == QMessageBox.StandardButton.Yes:
                self.save_queue_item(queue_item=queue_item)
                self.load_queue_item(queue_item=queue_item)
                self.current_queue_item = queue_item
            else:
                self.remove_queue_item(queue_item=queue_item)
                return

    def change_queue_selection_up(self) -> None:
        if self.current_queue_item == self.queue_items[0]:
            return
        if len(self.queue_items) == 1:
            return

        self.current_queue_item.set_icon_visible(False)
        current_index = self.queue_items.index(self.current_queue_item)
        new_index = current_index - 1
        temp_toml_path = self.current_queue_item.toml_path
        temp_name = self.current_queue_item.name
        self.queue_items[current_index].set_toml_path(
            self.queue_items[new_index].toml_path
        )
        self.queue_items[current_index].set_name(self.queue_items[new_index].name)
        self.queue_items[new_index].set_toml_path(temp_toml_path)
        self.queue_items[new_index].set_name(temp_name)
        self.current_queue_item = self.queue_items[new_index]
        self.current_queue_item.set_icon_visible(True)

    def change_queue_selection_down(self) -> None:
        if self.current_queue_item == self.queue_items[-1]:
            return
        if len(self.queue_items) == 1:
            return

        self.current_queue_item.set_icon_visible(False)
        current_index = self.queue_items.index(self.current_queue_item)
        new_index = current_index + 1
        temp_toml_path = self.current_queue_item.toml_path
        temp_name = self.current_queue_item.name
        self.queue_items[current_index].set_toml_path(
            self.queue_items[new_index].toml_path
        )
        self.queue_items[current_index].set_name(self.queue_items[new_index].name)
        self.queue_items[new_index].set_toml_path(temp_toml_path)
        self.queue_items[new_index].set_name(temp_name)
        self.current_queue_item = self.queue_items[new_index]
        self.current_queue_item.set_icon_visible(True)

    def connect_to_backend(self) -> None:
        if self.backend_heartbeat_thread and self.backend_heartbeat_thread.is_alive():
            return
        backend_url = self.widget.ConnectInput.text()
        if not backend_url:
            QMessageBox.warning(self, "Warning", "Please enter a backend URL")
            self.widget.StatusLabel.setPixmap(
                QPixmap(str(Path("Icons/disconnected.svg")))
            )
            return
        try:
            response = requests.head(backend_url)
            if response.status_code != 200:
                QMessageBox.warning(self, "Warning", "Failed to connect to backend")
                self.widget.StartTrainingButton.setEnabled(False)
                self.widget.StatusLabel.setPixmap(
                    QPixmap(str(Path("Icons/disconnected.svg")))
                )
                return
            self.widget.StartTrainingButton.setEnabled(True)
            self.widget.StatusLabel.setPixmap(QPixmap(str(Path("Icons/connected.svg"))))
            self.backend_heartbeat_thread = threading.Thread(
                target=self.backend_heartbeat
            )
            self.backend_heartbeat_thread.start()
        except ConnectionError:
            QMessageBox.warning(
                self,
                "Warning",
                "Failed to connect to backend.\nPlease check if your URL is correct\nand if the backend is running",
            )
            self.widget.StartTrainingButton.setEnabled(False)
            self.widget.StatusLabel.setPixmap(
                QPixmap(str(Path("Icons/disconnected.svg")))
            )
            return

    def start_stop_training(self) -> None:
        if self.training_thread and self.training_thread.is_alive():
            self.widget.StartTrainingButton.setText("Start Training")
            return
        self.save_queue_item(queue_item=self.current_queue_item)
        if self.backend_mode == "remote":
            password, ok = QInputDialog.getText(
                self,
                "Backend Config",
                "Enter the backend authentication password",
                QLineEdit.EchoMode.Password,
            )
            if not ok:
                QMessageBox.critical(
                    self, "Error", "Password is required", QMessageBox.StandardButton.Ok
                )
                return
        else:
            password = "localServerPassword"

        self.training_thread = threading.Thread(
            target=self.start_training_thread, args=(password,)
        )
        self.training_thread.start()

    # TODO: create an on close function that will allow the user to continue running all remaining queue items if any exists, then properly quit after the training thread dies
    # Also close the backend connection if it is still open, and/or shut down the backend if it is in local mode
    def closeEvent(self, event: QtGui.QCloseEvent, /) -> None:
        if not self.training_thread or not self.training_thread.is_alive():
            self.stop_hearbeat_thread = True
            queue_store = Path("queue_store")
            if queue_store.exists():
                for file in queue_store.iterdir():
                    if file.is_file():
                        file.unlink()
        else:
            print(
                "Training is still in progress, please keep this console window open until the training is finished"
            )
        self.closing = True
        event.accept()

    # Thread Functions Start

    # a threaded function that will check if the backend is connected every 5 seconds
    def backend_heartbeat(self) -> None:
        while not self.stop_hearbeat_thread:
            time.sleep(3)
            backend_url = self.widget.ConnectInput.text()
            if not backend_url:
                self.widget.StatusLabel.setPixmap(
                    QPixmap(str(Path("Icons/disconnected.svg")))
                )
                self.widget.StartTrainingButton.setEnabled(False)
                continue
            try:
                response = requests.head(backend_url)
                if response.status_code != 200:
                    self.widget.StatusLabel.setPixmap(
                        QPixmap(str(Path("Icons/disconnected.svg")))
                    )
                    self.widget.StartTrainingButton.setEnabled(False)
                    return
                self.widget.StatusLabel.setPixmap(
                    QPixmap(str(Path("Icons/connected.svg")))
                )
                self.widget.StartTrainingButton.setEnabled(True)
            except Exception:  # noqa: BLE001
                self.widget.StatusLabel.setPixmap(
                    QPixmap(str(Path("Icons/disconnected.svg")))
                )
                self.widget.StartTrainingButton.setEnabled(False)
                return

    # TODO: Handle remote backend processing, which includes also managing sending datasets and models to the backend
    def start_training_thread(self, password: str) -> None:
        self.widget.StartTrainingButton.setText("Stop Training")
        url = self.widget.ConnectInput.text()

        while len(self.queue_items) > 0:
            queue_item = self.queue_items[0]
            try:
                with open(queue_item.toml_path, "rb") as f:
                    config: dict = tomllib.load(f)
            except Exception as e:  # noqa: BLE001
                QMessageBox.critical(self, "Error", f"Error loading queue item: {e}")
                self.widget.StartTrainingButton.setText("Start Training")
                return
            config_json = (
                dump_config_to_json(config)
                if self.model_type != "Anima"
                else dump_anima_config_to_json(config)
            )
            json.dump(config_json, open("config.json", "w"), indent=4)
            if self.backend_mode == "remote":
                ...
            response = requests.post(
                f"{url}/start_training",
                headers={"Authorization": password},
                json=config_json,
            )
            print(response)
            if response.status_code == 409:
                QMessageBox.critical(
                    self,
                    "Error",
                    "Training already in progress",
                    QMessageBox.StandardButton.Ok,
                )
                self.widget.StartTrainingButton.setText("Start Training")
                return
            if response.status_code != 200:
                QMessageBox.critical(
                    self,
                    "Error",
                    "Failed to start training",
                    QMessageBox.StandardButton.Ok,
                )
                self.widget.StartTrainingButton.setText("Start Training")
                return
            # start heartbeat training loop to check if the training is still running
            while True:
                time.sleep(3)
                response = requests.get(f"{url}/training_status")
                if response.status_code != 200:
                    QMessageBox.critical(
                        self,
                        "Error",
                        "Server seems to have died or disconnected",
                        QMessageBox.StandardButton.Ok,
                    )
                    self.widget.StartTrainingButton.setText("Start Training")
                    return
                if response.json()["is_training"] == False:
                    break
            if len(self.queue_items) == 1:
                self.remove_queue_item(queue_item=queue_item)
                break
            self.remove_queue_item(queue_item=queue_item)

        self.widget.StartTrainingButton.setText("Start Training")
        if self.closing:
            self.stop_hearbeat_thread = True
            # delete all the toml files in the queue_store
            queue_store = Path("queue_store")
            if queue_store.exists():
                for file in queue_store.iterdir():
                    if file.is_file():
                        file.unlink()

            # TODO: send shutdown request to the backend
            if self.backend_mode == "local":
                response = requests.post(
                    f"{url}/stop", headers={"Authorization": password}
                )
                if response.status_code != 200:
                    # since the UI will have already closed, we need to print the error to the console
                    print(
                        f"Failed to stop backend: {response.text}, please manually stop the backend (Ctrl+C in the terminal)"
                    )
                    return
