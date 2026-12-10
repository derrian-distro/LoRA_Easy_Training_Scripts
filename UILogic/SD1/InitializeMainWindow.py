from typing import TYPE_CHECKING

from UILogic.GeneralUserInputUI import GeneralUserInputUI
from UILogic.SD1.DatasetGeneralUI import DatasetGeneralUI
from UILogic.SD1.GeneralUI import GeneralUI
from UILogic.SD1.NetworkUI import NetworkUI
from UILogic.SD1.OptimzerSchedulerUI import OptimizerSchedulerUI
from UILogic.SD1.OutputUI import OutputUI
from UILogic.SD1.ResourceSavingUI import ResourceSavingUI

if TYPE_CHECKING:
    from UILogic.MainWindow import MainWindow


def initialize_sd1x_arg_widgets(main_window: "MainWindow") -> None:
    layout = main_window.widget.MainWindowArgsScrollAreaWidget.layout()
    if layout is None:
        return

    general = GeneralUI(main_window)
    general.collapsableWidget.toggle_collapsed()
    general.collapsableWidget.title_frame.setChecked(True)
    layout.addWidget(general)
    main_window.arg_widgets.append(general)

    network = NetworkUI(main_window)
    layout.addWidget(network)
    main_window.arg_widgets.append(network)

    optimizer_scheduler = OptimizerSchedulerUI(main_window)
    layout.addWidget(optimizer_scheduler)
    main_window.arg_widgets.append(optimizer_scheduler)

    output = OutputUI(main_window)
    layout.addWidget(output)
    main_window.arg_widgets.append(output)

    resource_saving = ResourceSavingUI(main_window)
    layout.addWidget(resource_saving)
    main_window.arg_widgets.append(resource_saving)

    general_user_input = GeneralUserInputUI(main_window)
    layout.addWidget(general_user_input)
    main_window.arg_widgets.append(general_user_input)


def initialize_sd1x_dataset_widgets(main_window: "MainWindow") -> None:
    dataset_general = DatasetGeneralUI(main_window)
    layout = main_window.widget.DatasetTab.layout()
    if layout is None:
        return
    layout.addWidget(dataset_general)
    main_window.arg_widgets.append(dataset_general)
