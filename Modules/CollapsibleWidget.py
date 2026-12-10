from pathlib import Path
from typing import Literal

from PySide6.QtCore import Signal, Slot
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import (
    QGridLayout,
    QPushButton,
    QSizePolicy,
    QVBoxLayout,
    QWidget,
)


class CollapsibleWidget(QWidget):
    toggled = Signal(bool)

    def __init__(
        self,
        parent: QWidget | None = None,
        title: str = "",
        remove_elem: bool = False,
        enable: bool = False,
    ) -> None:
        super().__init__(parent)
        self.is_collapsed = True
        self.has_remove = remove_elem
        self.has_enable = enable
        self.widget_list = {}
        self.extra_elem = None
        self.duplicate_elem = None
        layout = QGridLayout()
        self.setLayout(layout)
        layout.setContentsMargins(0, 0, 0, 6)
        layout.setSpacing(0)

        self.content = QWidget()
        self.content_layout = QVBoxLayout()
        self.content_layout.setContentsMargins(0, 0, 0, 0)
        self.content_layout.setSpacing(0)
        self.content.setLayout(self.content_layout)
        self.content.setVisible(False)

        self.title_frame = CollapsibleButton(title=title)
        self.title_frame.clicked.connect(self.toggle_collapsed)

        layout.addWidget(self.title_frame, 0, 0, 1, 1)

        if self.has_remove:
            self.set_extra()
        elif self.has_enable:
            self.set_extra("enable")
        else:
            self.extra_elem = None
            layout.addWidget(self.content, 1, 0, 1, 1)

    def add_widget(self, widget: QWidget, name: str) -> None:
        if name in self.widget_list:
            return
        self.widget_list[name] = widget
        self.content_layout.addWidget(widget)

    def remove_widget(self, name: str) -> None:
        if name not in self.widget_list:
            return
        temp = self.widget_list.pop(name)
        self.content_layout.removeWidget(temp)
        temp.deleteLater()
        self.content_layout.update()

    def set_extra(self, mode: Literal["enable", "remove"] = "remove"):
        layout = self.layout()
        if mode == "enable":
            self.extra_elem = QPushButton()
            self.extra_elem.setSizePolicy(
                QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed
            )
            self.extra_elem.setCheckable(True)
            self.extra_elem.setChecked(False)
            self.extra_elem.setIcon(QIcon(str(Path("Icons/check.svg"))))
            self.extra_elem.clicked.connect(self.enable_disable)
            if type(layout) == QGridLayout:
                layout.addWidget(self.extra_elem, 0, 1, 1, 1)
                layout.addWidget(self.content, 1, 0, 1, 2)
        elif mode == "remove":
            self.extra_elem = QPushButton()
            self.extra_elem.setSizePolicy(
                QSizePolicy.Policy.Maximum,
                QSizePolicy.Policy.Minimum,
            )
            self.extra_elem.setIcon(QIcon(str(Path("Icons/trash.svg"))))
            if type(layout) == QGridLayout:
                layout.addWidget(self.extra_elem, 0, 1, 1, 1)
                layout.addWidget(self.content, 1, 0, 1, 2)

    def set_duplicate(self):
        layout = self.layout()
        self.duplicate_elem = QPushButton()
        self.duplicate_elem.setSizePolicy(
            QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed
        )
        self.duplicate_elem.setIcon(QIcon(str(Path("Icons/copy.svg"))))
        if self.extra_elem is not None:
            if type(layout) == QGridLayout:
                layout.addWidget(self.duplicate_elem, 0, 2, 1, 1)
                layout.addWidget(self.content, 1, 0, 1, 3)
        else:
            if type(layout) == QGridLayout:
                layout.addWidget(self.duplicate_elem, 0, 1, 1, 1)
                layout.addWidget(self.content, 1, 0, 1, 2)

    @Slot()
    def toggle_collapsed(self) -> None:
        self.content.setVisible(self.is_collapsed)
        self.is_collapsed = not self.is_collapsed
        self.title_frame.update_arrow(self.is_collapsed)

    @Slot(bool)
    def enable_disable(self, checked: bool) -> None:
        if not checked:
            if not self.is_collapsed:
                self.title_frame.click()
            self.title_frame.setEnabled(False)
        else:
            self.title_frame.setEnabled(True)
        self.toggled.emit(checked)

    def set_title(self, title: str) -> None:
        self.title_frame.set_title(title)


class CollapsibleButton(QPushButton):
    def __init__(self, parent: QWidget | None = None, title: str = "") -> None:
        super().__init__(parent)
        self.setCheckable(True)
        self.setChecked(False)
        self.setText(title)
        self.setStyleSheet(
            """
            QPushButton {
                text-align: left
            }
        """
        )
        self.update_arrow()
        self.setMinimumHeight(40)

    def update_arrow(self, is_collapsed: bool = True) -> None:
        if is_collapsed:
            self.setIcon(QIcon(str(Path("Icons/chevron-right.svg"))))
        else:
            self.setIcon(QIcon(str(Path("Icons/chevron-down.svg"))))

    def set_title(self, title: str) -> None:
        self.setText(title)
