# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'MainWindow.ui'
##
## Created by: Qt User Interface Compiler version 6.11.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QFormLayout, QHBoxLayout, QLabel,
    QLineEdit, QMainWindow, QMenu, QMenuBar,
    QPushButton, QScrollArea, QSizePolicy, QSplitter,
    QStatusBar, QVBoxLayout, QWidget)

from Replacers.TabView import TabView

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(820, 632)
        self.ActionSave = QAction(MainWindow)
        self.ActionSave.setObjectName(u"ActionSave")
        self.ActionLoad = QAction(MainWindow)
        self.ActionLoad.setObjectName(u"ActionLoad")
        self.MainWindowWidget = QWidget(MainWindow)
        self.MainWindowWidget.setObjectName(u"MainWindowWidget")
        self.verticalLayout = QVBoxLayout(self.MainWindowWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.MainWindowSplitter = QSplitter(self.MainWindowWidget)
        self.MainWindowSplitter.setObjectName(u"MainWindowSplitter")
        self.MainWindowSplitter.setOrientation(Qt.Orientation.Horizontal)
        self.MainTabView = TabView(self.MainWindowSplitter)
        self.MainTabView.setObjectName(u"MainTabView")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.MainTabView.sizePolicy().hasHeightForWidth())
        self.MainTabView.setSizePolicy(sizePolicy)
        self.MainTabView.setMinimumSize(QSize(600, 0))
        self.ArgsTab = QWidget()
        self.ArgsTab.setObjectName(u"ArgsTab")
        self.verticalLayout_2 = QVBoxLayout(self.ArgsTab)
        self.verticalLayout_2.setSpacing(0)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.MainWindowArgsScrollArea = QScrollArea(self.ArgsTab)
        self.MainWindowArgsScrollArea.setObjectName(u"MainWindowArgsScrollArea")
        self.MainWindowArgsScrollArea.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOn)
        self.MainWindowArgsScrollArea.setWidgetResizable(True)
        self.MainWindowArgsScrollAreaWidget = QWidget()
        self.MainWindowArgsScrollAreaWidget.setObjectName(u"MainWindowArgsScrollAreaWidget")
        self.MainWindowArgsScrollAreaWidget.setGeometry(QRect(0, 0, 573, 532))
        self.verticalLayout_4 = QVBoxLayout(self.MainWindowArgsScrollAreaWidget)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.MainWindowArgsScrollArea.setWidget(self.MainWindowArgsScrollAreaWidget)

        self.verticalLayout_2.addWidget(self.MainWindowArgsScrollArea)

        self.MainTabView.addTab(self.ArgsTab, "")
        self.DatasetTab = QWidget()
        self.DatasetTab.setObjectName(u"DatasetTab")
        self.verticalLayout_3 = QVBoxLayout(self.DatasetTab)
        self.verticalLayout_3.setSpacing(0)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.MainTabView.addTab(self.DatasetTab, "")
        self.MainWindowSplitter.addWidget(self.MainTabView)
        self.verticalLayoutWidget = QWidget(self.MainWindowSplitter)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.QueueLayout = QVBoxLayout(self.verticalLayoutWidget)
        self.QueueLayout.setObjectName(u"QueueLayout")
        self.QueueLayout.setContentsMargins(0, 0, 0, 0)
        self.UpSelectQueueButton = QPushButton(self.verticalLayoutWidget)
        self.UpSelectQueueButton.setObjectName(u"UpSelectQueueButton")

        self.QueueLayout.addWidget(self.UpSelectQueueButton)

        self.QueueScrollArea = QScrollArea(self.verticalLayoutWidget)
        self.QueueScrollArea.setObjectName(u"QueueScrollArea")
        self.QueueScrollArea.setWidgetResizable(True)
        self.QueueScrollAreaWidget = QWidget()
        self.QueueScrollAreaWidget.setObjectName(u"QueueScrollAreaWidget")
        self.QueueScrollAreaWidget.setGeometry(QRect(0, 0, 201, 317))
        self.verticalLayout_5 = QVBoxLayout(self.QueueScrollAreaWidget)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.QueueScrollArea.setWidget(self.QueueScrollAreaWidget)

        self.QueueLayout.addWidget(self.QueueScrollArea)

        self.DownSelectQueueButton = QPushButton(self.verticalLayoutWidget)
        self.DownSelectQueueButton.setObjectName(u"DownSelectQueueButton")

        self.QueueLayout.addWidget(self.DownSelectQueueButton)

        self.QueueNameLayout = QFormLayout()
        self.QueueNameLayout.setObjectName(u"QueueNameLayout")
        self.QueueNameLabel = QLabel(self.verticalLayoutWidget)
        self.QueueNameLabel.setObjectName(u"QueueNameLabel")

        self.QueueNameLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.QueueNameLabel)

        self.QueueNameInput = QLineEdit(self.verticalLayoutWidget)
        self.QueueNameInput.setObjectName(u"QueueNameInput")

        self.QueueNameLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.QueueNameInput)


        self.QueueLayout.addLayout(self.QueueNameLayout)

        self.AddRemoveLayout = QHBoxLayout()
        self.AddRemoveLayout.setObjectName(u"AddRemoveLayout")
        self.AddQueueItemButton = QPushButton(self.verticalLayoutWidget)
        self.AddQueueItemButton.setObjectName(u"AddQueueItemButton")

        self.AddRemoveLayout.addWidget(self.AddQueueItemButton)

        self.RemoveQueueItemButton = QPushButton(self.verticalLayoutWidget)
        self.RemoveQueueItemButton.setObjectName(u"RemoveQueueItemButton")

        self.AddRemoveLayout.addWidget(self.RemoveQueueItemButton)


        self.QueueLayout.addLayout(self.AddRemoveLayout)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setSpacing(2)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.StatusLabel = QLabel(self.verticalLayoutWidget)
        self.StatusLabel.setObjectName(u"StatusLabel")

        self.horizontalLayout.addWidget(self.StatusLabel)

        self.ConnectInput = QLineEdit(self.verticalLayoutWidget)
        self.ConnectInput.setObjectName(u"ConnectInput")

        self.horizontalLayout.addWidget(self.ConnectInput)

        self.ConnectButton = QPushButton(self.verticalLayoutWidget)
        self.ConnectButton.setObjectName(u"ConnectButton")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.ConnectButton.sizePolicy().hasHeightForWidth())
        self.ConnectButton.setSizePolicy(sizePolicy1)

        self.horizontalLayout.addWidget(self.ConnectButton)


        self.QueueLayout.addLayout(self.horizontalLayout)

        self.StartTrainingButton = QPushButton(self.verticalLayoutWidget)
        self.StartTrainingButton.setObjectName(u"StartTrainingButton")
        self.StartTrainingButton.setEnabled(False)

        self.QueueLayout.addWidget(self.StartTrainingButton)

        self.MainWindowSplitter.addWidget(self.verticalLayoutWidget)

        self.verticalLayout.addWidget(self.MainWindowSplitter)

        MainWindow.setCentralWidget(self.MainWindowWidget)
        self.MainWindowStatusBar = QStatusBar(MainWindow)
        self.MainWindowStatusBar.setObjectName(u"MainWindowStatusBar")
        MainWindow.setStatusBar(self.MainWindowStatusBar)
        self.MainWindowMenu = QMenuBar(MainWindow)
        self.MainWindowMenu.setObjectName(u"MainWindowMenu")
        self.MainWindowMenu.setGeometry(QRect(0, 0, 820, 30))
        self.MainWindowMenuFile = QMenu(self.MainWindowMenu)
        self.MainWindowMenuFile.setObjectName(u"MainWindowMenuFile")
        self.MainWindowMenuFile.setMouseTracking(True)
        MainWindow.setMenuBar(self.MainWindowMenu)

        self.MainWindowMenu.addAction(self.MainWindowMenuFile.menuAction())
        self.MainWindowMenuFile.addAction(self.ActionSave)
        self.MainWindowMenuFile.addAction(self.ActionLoad)

        self.retranslateUi(MainWindow)

        self.MainTabView.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.ActionSave.setText(QCoreApplication.translate("MainWindow", u"Save", None))
        self.ActionLoad.setText(QCoreApplication.translate("MainWindow", u"Load", None))
        self.MainTabView.setTabText(self.MainTabView.indexOf(self.ArgsTab), QCoreApplication.translate("MainWindow", u"Args", None))
        self.MainTabView.setTabText(self.MainTabView.indexOf(self.DatasetTab), QCoreApplication.translate("MainWindow", u"Dataset", None))
        self.UpSelectQueueButton.setText("")
        self.DownSelectQueueButton.setText("")
        self.QueueNameLabel.setText(QCoreApplication.translate("MainWindow", u"Name:", None))
        self.QueueNameInput.setText(QCoreApplication.translate("MainWindow", u"Default", None))
        self.AddQueueItemButton.setText("")
        self.RemoveQueueItemButton.setText("")
        self.StatusLabel.setText("")
        self.ConnectInput.setText(QCoreApplication.translate("MainWindow", u"http://127.0.0.1:8000", None))
        self.ConnectButton.setText(QCoreApplication.translate("MainWindow", u"Connect", None))
        self.StartTrainingButton.setText(QCoreApplication.translate("MainWindow", u"Start Training", None))
        self.MainWindowMenuFile.setTitle(QCoreApplication.translate("MainWindow", u"File", None))
    # retranslateUi

