from PySide6.QtWidgets import QWidget

from Modules.BaseWidget import BaseWidget
from Modules.CollapsibleWidget import CollapsibleWidget


class CollapsibleBaseWidget(BaseWidget):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.collapsableWidget = CollapsibleWidget(self)

    def setup_widget(self) -> None:
        super().setup_widget()
        layout = self.layout()
        if layout is not None:
            layout.addWidget(self.collapsableWidget)
        self.collapsableWidget.add_widget(self.content, "main_widget")
