# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'NetworkUI.ui'
##
## Created by: Qt User Interface Compiler version 6.11.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QCheckBox, QFormLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QScrollArea,
    QSizePolicy, QTabWidget, QVBoxLayout, QWidget)

from Replacers.ComboBox import ComboBox
from Replacers.DoubleSpinBox import DoubleSpinBox
from Replacers.SpinBox import SpinBox

class Ui_NetworkForm(object):
    def setupUi(self, NetworkForm):
        if not NetworkForm.objectName():
            NetworkForm.setObjectName(u"NetworkForm")
        NetworkForm.resize(753, 583)
        self.verticalLayout_3 = QVBoxLayout(NetworkForm)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.tabWidget = QTabWidget(NetworkForm)
        self.tabWidget.setObjectName(u"tabWidget")
        self.BasicArgsTab = QWidget()
        self.BasicArgsTab.setObjectName(u"BasicArgsTab")
        self.formLayout_2 = QFormLayout(self.BasicArgsTab)
        self.formLayout_2.setObjectName(u"formLayout_2")
        self.UserDefinedNetworkModuleLayout = QFormLayout()
        self.UserDefinedNetworkModuleLayout.setObjectName(u"UserDefinedNetworkModuleLayout")
        self.UserDefinedNetworkModuleEnable = QCheckBox(self.BasicArgsTab)
        self.UserDefinedNetworkModuleEnable.setObjectName(u"UserDefinedNetworkModuleEnable")

        self.UserDefinedNetworkModuleLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.UserDefinedNetworkModuleEnable)

        self.UserDefinedNetworkModuleInput = QLineEdit(self.BasicArgsTab)
        self.UserDefinedNetworkModuleInput.setObjectName(u"UserDefinedNetworkModuleInput")
        self.UserDefinedNetworkModuleInput.setEnabled(False)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.UserDefinedNetworkModuleInput.sizePolicy().hasHeightForWidth())
        self.UserDefinedNetworkModuleInput.setSizePolicy(sizePolicy)

        self.UserDefinedNetworkModuleLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.UserDefinedNetworkModuleInput)


        self.formLayout_2.setLayout(0, QFormLayout.ItemRole.SpanningRole, self.UserDefinedNetworkModuleLayout)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.formLayout_6 = QFormLayout()
        self.formLayout_6.setObjectName(u"formLayout_6")
        self.NetworkDimLabel = QLabel(self.BasicArgsTab)
        self.NetworkDimLabel.setObjectName(u"NetworkDimLabel")

        self.formLayout_6.setWidget(0, QFormLayout.ItemRole.LabelRole, self.NetworkDimLabel)

        self.NetworkDimInput = SpinBox(self.BasicArgsTab)
        self.NetworkDimInput.setObjectName(u"NetworkDimInput")
        sizePolicy.setHeightForWidth(self.NetworkDimInput.sizePolicy().hasHeightForWidth())
        self.NetworkDimInput.setSizePolicy(sizePolicy)
        self.NetworkDimInput.setMinimum(1)
        self.NetworkDimInput.setMaximum(999999999)
        self.NetworkDimInput.setValue(8)

        self.formLayout_6.setWidget(0, QFormLayout.ItemRole.FieldRole, self.NetworkDimInput)

        self.NetworkAlphaLabel = QLabel(self.BasicArgsTab)
        self.NetworkAlphaLabel.setObjectName(u"NetworkAlphaLabel")

        self.formLayout_6.setWidget(1, QFormLayout.ItemRole.LabelRole, self.NetworkAlphaLabel)

        self.NetworkAlphaInput = SpinBox(self.BasicArgsTab)
        self.NetworkAlphaInput.setObjectName(u"NetworkAlphaInput")
        sizePolicy.setHeightForWidth(self.NetworkAlphaInput.sizePolicy().hasHeightForWidth())
        self.NetworkAlphaInput.setSizePolicy(sizePolicy)
        self.NetworkAlphaInput.setMinimum(1)
        self.NetworkAlphaInput.setMaximum(999999999)
        self.NetworkAlphaInput.setValue(8)

        self.formLayout_6.setWidget(1, QFormLayout.ItemRole.FieldRole, self.NetworkAlphaInput)

        self.TrainOnLabel = QLabel(self.BasicArgsTab)
        self.TrainOnLabel.setObjectName(u"TrainOnLabel")

        self.formLayout_6.setWidget(2, QFormLayout.ItemRole.LabelRole, self.TrainOnLabel)

        self.TrainOnSelector = ComboBox(self.BasicArgsTab)
        self.TrainOnSelector.addItem("")
        self.TrainOnSelector.addItem("")
        self.TrainOnSelector.addItem("")
        self.TrainOnSelector.setObjectName(u"TrainOnSelector")
        sizePolicy.setHeightForWidth(self.TrainOnSelector.sizePolicy().hasHeightForWidth())
        self.TrainOnSelector.setSizePolicy(sizePolicy)

        self.formLayout_6.setWidget(2, QFormLayout.ItemRole.FieldRole, self.TrainOnSelector)

        self.NetworkDropoutEnable = QCheckBox(self.BasicArgsTab)
        self.NetworkDropoutEnable.setObjectName(u"NetworkDropoutEnable")

        self.formLayout_6.setWidget(3, QFormLayout.ItemRole.LabelRole, self.NetworkDropoutEnable)

        self.NetworkDropoutInput = DoubleSpinBox(self.BasicArgsTab)
        self.NetworkDropoutInput.setObjectName(u"NetworkDropoutInput")
        self.NetworkDropoutInput.setEnabled(False)
        sizePolicy.setHeightForWidth(self.NetworkDropoutInput.sizePolicy().hasHeightForWidth())
        self.NetworkDropoutInput.setSizePolicy(sizePolicy)
        self.NetworkDropoutInput.setDecimals(4)
        self.NetworkDropoutInput.setMinimum(0.000100000000000)
        self.NetworkDropoutInput.setMaximum(1.000000000000000)
        self.NetworkDropoutInput.setSingleStep(0.100000000000000)

        self.formLayout_6.setWidget(3, QFormLayout.ItemRole.FieldRole, self.NetworkDropoutInput)


        self.horizontalLayout.addLayout(self.formLayout_6)

        self.formLayout_7 = QFormLayout()
        self.formLayout_7.setObjectName(u"formLayout_7")
        self.LossTypeLabel = QLabel(self.BasicArgsTab)
        self.LossTypeLabel.setObjectName(u"LossTypeLabel")

        self.formLayout_7.setWidget(0, QFormLayout.ItemRole.LabelRole, self.LossTypeLabel)

        self.LossTypeSelector = ComboBox(self.BasicArgsTab)
        self.LossTypeSelector.addItem("")
        self.LossTypeSelector.addItem("")
        self.LossTypeSelector.addItem("")
        self.LossTypeSelector.addItem("")
        self.LossTypeSelector.setObjectName(u"LossTypeSelector")
        sizePolicy.setHeightForWidth(self.LossTypeSelector.sizePolicy().hasHeightForWidth())
        self.LossTypeSelector.setSizePolicy(sizePolicy)

        self.formLayout_7.setWidget(0, QFormLayout.ItemRole.FieldRole, self.LossTypeSelector)

        self.HuberCLabel = QLabel(self.BasicArgsTab)
        self.HuberCLabel.setObjectName(u"HuberCLabel")
        self.HuberCLabel.setEnabled(True)

        self.formLayout_7.setWidget(1, QFormLayout.ItemRole.LabelRole, self.HuberCLabel)

        self.HuberCInput = DoubleSpinBox(self.BasicArgsTab)
        self.HuberCInput.setObjectName(u"HuberCInput")
        self.HuberCInput.setEnabled(False)
        sizePolicy.setHeightForWidth(self.HuberCInput.sizePolicy().hasHeightForWidth())
        self.HuberCInput.setSizePolicy(sizePolicy)
        self.HuberCInput.setDecimals(4)
        self.HuberCInput.setMinimum(0.000100000000000)
        self.HuberCInput.setSingleStep(0.100000000000000)
        self.HuberCInput.setValue(0.100000000000000)

        self.formLayout_7.setWidget(1, QFormLayout.ItemRole.FieldRole, self.HuberCInput)

        self.HuberScaleLabel = QLabel(self.BasicArgsTab)
        self.HuberScaleLabel.setObjectName(u"HuberScaleLabel")
        self.HuberScaleLabel.setEnabled(True)

        self.formLayout_7.setWidget(2, QFormLayout.ItemRole.LabelRole, self.HuberScaleLabel)

        self.HuberScaleInput = DoubleSpinBox(self.BasicArgsTab)
        self.HuberScaleInput.setObjectName(u"HuberScaleInput")
        self.HuberScaleInput.setEnabled(False)
        sizePolicy.setHeightForWidth(self.HuberScaleInput.sizePolicy().hasHeightForWidth())
        self.HuberScaleInput.setSizePolicy(sizePolicy)
        self.HuberScaleInput.setDecimals(4)
        self.HuberScaleInput.setMinimum(0.000100000000000)
        self.HuberScaleInput.setSingleStep(0.100000000000000)
        self.HuberScaleInput.setValue(1.000000000000000)

        self.formLayout_7.setWidget(2, QFormLayout.ItemRole.FieldRole, self.HuberScaleInput)

        self.HuberScheduleLabel = QLabel(self.BasicArgsTab)
        self.HuberScheduleLabel.setObjectName(u"HuberScheduleLabel")
        self.HuberScheduleLabel.setEnabled(True)

        self.formLayout_7.setWidget(3, QFormLayout.ItemRole.LabelRole, self.HuberScheduleLabel)

        self.HuberScheduleSelector = ComboBox(self.BasicArgsTab)
        self.HuberScheduleSelector.addItem("")
        self.HuberScheduleSelector.addItem("")
        self.HuberScheduleSelector.addItem("")
        self.HuberScheduleSelector.setObjectName(u"HuberScheduleSelector")
        self.HuberScheduleSelector.setEnabled(False)
        sizePolicy.setHeightForWidth(self.HuberScheduleSelector.sizePolicy().hasHeightForWidth())
        self.HuberScheduleSelector.setSizePolicy(sizePolicy)

        self.formLayout_7.setWidget(3, QFormLayout.ItemRole.FieldRole, self.HuberScheduleSelector)


        self.horizontalLayout.addLayout(self.formLayout_7)


        self.formLayout_2.setLayout(1, QFormLayout.ItemRole.SpanningRole, self.horizontalLayout)

        self.tabWidget.addTab(self.BasicArgsTab, "")
        self.NetworkArgsTab = QWidget()
        self.NetworkArgsTab.setObjectName(u"NetworkArgsTab")
        self.verticalLayout_2 = QVBoxLayout(self.NetworkArgsTab)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.formLayout = QFormLayout()
        self.formLayout.setObjectName(u"formLayout")
        self.AddNetworkArgLayout = QHBoxLayout()
        self.AddNetworkArgLayout.setObjectName(u"AddNetworkArgLayout")
        self.AddNetworkArgButton = QPushButton(self.NetworkArgsTab)
        self.AddNetworkArgButton.setObjectName(u"AddNetworkArgButton")

        self.AddNetworkArgLayout.addWidget(self.AddNetworkArgButton)

        self.ClearNetworkArgButton = QPushButton(self.NetworkArgsTab)
        self.ClearNetworkArgButton.setObjectName(u"ClearNetworkArgButton")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.ClearNetworkArgButton.sizePolicy().hasHeightForWidth())
        self.ClearNetworkArgButton.setSizePolicy(sizePolicy1)

        self.AddNetworkArgLayout.addWidget(self.ClearNetworkArgButton)


        self.formLayout.setLayout(0, QFormLayout.ItemRole.SpanningRole, self.AddNetworkArgLayout)

        self.NetworkArgScrollArea = QScrollArea(self.NetworkArgsTab)
        self.NetworkArgScrollArea.setObjectName(u"NetworkArgScrollArea")
        self.NetworkArgScrollArea.setWidgetResizable(True)
        self.NetworkArgScrollAreaWidget = QWidget()
        self.NetworkArgScrollAreaWidget.setObjectName(u"NetworkArgScrollAreaWidget")
        self.NetworkArgScrollAreaWidget.setGeometry(QRect(0, 0, 617, 366))
        self.verticalLayout = QVBoxLayout(self.NetworkArgScrollAreaWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.NetworkArgScrollArea.setWidget(self.NetworkArgScrollAreaWidget)

        self.formLayout.setWidget(1, QFormLayout.ItemRole.SpanningRole, self.NetworkArgScrollArea)


        self.verticalLayout_2.addLayout(self.formLayout)

        self.tabWidget.addTab(self.NetworkArgsTab, "")

        self.verticalLayout_3.addWidget(self.tabWidget)


        self.retranslateUi(NetworkForm)

        self.tabWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(NetworkForm)
    # setupUi

    def retranslateUi(self, NetworkForm):
        NetworkForm.setWindowTitle(QCoreApplication.translate("NetworkForm", u"Form", None))
        self.UserDefinedNetworkModuleEnable.setText(QCoreApplication.translate("NetworkForm", u"User Defined Network Module:", None))
        self.NetworkDimLabel.setText(QCoreApplication.translate("NetworkForm", u"Network Dim:", None))
        self.NetworkAlphaLabel.setText(QCoreApplication.translate("NetworkForm", u"Network Alpha:", None))
        self.TrainOnLabel.setText(QCoreApplication.translate("NetworkForm", u"Train On:", None))
        self.TrainOnSelector.setItemText(0, QCoreApplication.translate("NetworkForm", u"Both", None))
        self.TrainOnSelector.setItemText(1, QCoreApplication.translate("NetworkForm", u"DiT", None))
        self.TrainOnSelector.setItemText(2, QCoreApplication.translate("NetworkForm", u"TE", None))

        self.NetworkDropoutEnable.setText(QCoreApplication.translate("NetworkForm", u"Network Dropout:", None))
        self.LossTypeLabel.setText(QCoreApplication.translate("NetworkForm", u"Loss Type:", None))
        self.LossTypeSelector.setItemText(0, QCoreApplication.translate("NetworkForm", u"L2", None))
        self.LossTypeSelector.setItemText(1, QCoreApplication.translate("NetworkForm", u"L1", None))
        self.LossTypeSelector.setItemText(2, QCoreApplication.translate("NetworkForm", u"Huber", None))
        self.LossTypeSelector.setItemText(3, QCoreApplication.translate("NetworkForm", u"Smooth L1", None))

#if QT_CONFIG(tooltip)
        self.HuberCLabel.setToolTip(QCoreApplication.translate("NetworkForm", u"<html><head/><body><p>I have no clue what this argument actually is, and &quot;C&quot; is the least descriptive thing it can possibly be</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.HuberCLabel.setText(QCoreApplication.translate("NetworkForm", u"Huber \"C\":", None))
        self.HuberScaleLabel.setText(QCoreApplication.translate("NetworkForm", u"Huber Scale:", None))
        self.HuberScheduleLabel.setText(QCoreApplication.translate("NetworkForm", u"Huber Schedule:", None))
        self.HuberScheduleSelector.setItemText(0, QCoreApplication.translate("NetworkForm", u"SNR", None))
        self.HuberScheduleSelector.setItemText(1, QCoreApplication.translate("NetworkForm", u"Exponential", None))
        self.HuberScheduleSelector.setItemText(2, QCoreApplication.translate("NetworkForm", u"Constant", None))

        self.tabWidget.setTabText(self.tabWidget.indexOf(self.BasicArgsTab), QCoreApplication.translate("NetworkForm", u"Basic Args", None))
        self.AddNetworkArgButton.setText(QCoreApplication.translate("NetworkForm", u"Add Network Arg", None))
        self.ClearNetworkArgButton.setText("")
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.NetworkArgsTab), QCoreApplication.translate("NetworkForm", u"Network Args", None))
    # retranslateUi

