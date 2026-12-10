# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'OptimizerSchedulerUI.ui'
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
    QSizePolicy, QVBoxLayout, QWidget)

from Replacers.ComboBox import ComboBox
from Replacers.DoubleSpinBox import DoubleSpinBox
from Replacers.SpinBox import SpinBox
from Replacers.TabView import TabView

class Ui_OptimizerSchedulerForm(object):
    def setupUi(self, OptimizerSchedulerForm):
        if not OptimizerSchedulerForm.objectName():
            OptimizerSchedulerForm.setObjectName(u"OptimizerSchedulerForm")
        OptimizerSchedulerForm.resize(753, 379)
        self.formLayout_7 = QFormLayout(OptimizerSchedulerForm)
        self.formLayout_7.setObjectName(u"formLayout_7")
        self.OptimizerSchedulerTabView = TabView(OptimizerSchedulerForm)
        self.OptimizerSchedulerTabView.setObjectName(u"OptimizerSchedulerTabView")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.OptimizerSchedulerTabView.sizePolicy().hasHeightForWidth())
        self.OptimizerSchedulerTabView.setSizePolicy(sizePolicy)
        self.BasicOptimizerSchedulerArgsTab = QWidget()
        self.BasicOptimizerSchedulerArgsTab.setObjectName(u"BasicOptimizerSchedulerArgsTab")
        self.formLayout_3 = QFormLayout(self.BasicOptimizerSchedulerArgsTab)
        self.formLayout_3.setObjectName(u"formLayout_3")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.formLayout = QFormLayout()
        self.formLayout.setObjectName(u"formLayout")
        self.OptimizerTypeLabel = QLabel(self.BasicOptimizerSchedulerArgsTab)
        self.OptimizerTypeLabel.setObjectName(u"OptimizerTypeLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.OptimizerTypeLabel)

        self.OptimizerTypeSelector = ComboBox(self.BasicOptimizerSchedulerArgsTab)
        self.OptimizerTypeSelector.addItem("")
        self.OptimizerTypeSelector.addItem("")
        self.OptimizerTypeSelector.addItem("")
        self.OptimizerTypeSelector.addItem("")
        self.OptimizerTypeSelector.addItem("")
        self.OptimizerTypeSelector.setObjectName(u"OptimizerTypeSelector")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.OptimizerTypeSelector.sizePolicy().hasHeightForWidth())
        self.OptimizerTypeSelector.setSizePolicy(sizePolicy1)

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.OptimizerTypeSelector)

        self.LearningRateSchedulerLabel = QLabel(self.BasicOptimizerSchedulerArgsTab)
        self.LearningRateSchedulerLabel.setObjectName(u"LearningRateSchedulerLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.LearningRateSchedulerLabel)

        self.LearningRateSchedulerSelector = ComboBox(self.BasicOptimizerSchedulerArgsTab)
        self.LearningRateSchedulerSelector.addItem("")
        self.LearningRateSchedulerSelector.addItem("")
        self.LearningRateSchedulerSelector.addItem("")
        self.LearningRateSchedulerSelector.addItem("")
        self.LearningRateSchedulerSelector.addItem("")
        self.LearningRateSchedulerSelector.addItem("")
        self.LearningRateSchedulerSelector.addItem("")
        self.LearningRateSchedulerSelector.setObjectName(u"LearningRateSchedulerSelector")
        sizePolicy1.setHeightForWidth(self.LearningRateSchedulerSelector.sizePolicy().hasHeightForWidth())
        self.LearningRateSchedulerSelector.setSizePolicy(sizePolicy1)

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.LearningRateSchedulerSelector)


        self.horizontalLayout.addLayout(self.formLayout)

        self.formLayout_2 = QFormLayout()
        self.formLayout_2.setObjectName(u"formLayout_2")
        self.UserDefinedOptimizerEnable = QCheckBox(self.BasicOptimizerSchedulerArgsTab)
        self.UserDefinedOptimizerEnable.setObjectName(u"UserDefinedOptimizerEnable")

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.LabelRole, self.UserDefinedOptimizerEnable)

        self.UserDefinedOptimizerInput = QLineEdit(self.BasicOptimizerSchedulerArgsTab)
        self.UserDefinedOptimizerInput.setObjectName(u"UserDefinedOptimizerInput")
        self.UserDefinedOptimizerInput.setEnabled(False)

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.FieldRole, self.UserDefinedOptimizerInput)

        self.UserDefinedLearningRateSchedulerEnable = QCheckBox(self.BasicOptimizerSchedulerArgsTab)
        self.UserDefinedLearningRateSchedulerEnable.setObjectName(u"UserDefinedLearningRateSchedulerEnable")

        self.formLayout_2.setWidget(1, QFormLayout.ItemRole.LabelRole, self.UserDefinedLearningRateSchedulerEnable)

        self.UserDefinedLearningRateSchedulerInput = QLineEdit(self.BasicOptimizerSchedulerArgsTab)
        self.UserDefinedLearningRateSchedulerInput.setObjectName(u"UserDefinedLearningRateSchedulerInput")
        self.UserDefinedLearningRateSchedulerInput.setEnabled(False)

        self.formLayout_2.setWidget(1, QFormLayout.ItemRole.FieldRole, self.UserDefinedLearningRateSchedulerInput)


        self.horizontalLayout.addLayout(self.formLayout_2)


        self.formLayout_3.setLayout(0, QFormLayout.ItemRole.SpanningRole, self.horizontalLayout)

        self.LearningRateLayout = QHBoxLayout()
        self.LearningRateLayout.setObjectName(u"LearningRateLayout")
        self.UnetLearningRateLayout = QFormLayout()
        self.UnetLearningRateLayout.setObjectName(u"UnetLearningRateLayout")
        self.UnetLearningRateLabel = QLabel(self.BasicOptimizerSchedulerArgsTab)
        self.UnetLearningRateLabel.setObjectName(u"UnetLearningRateLabel")

        self.UnetLearningRateLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.UnetLearningRateLabel)

        self.UnetLearningRateInput = QLineEdit(self.BasicOptimizerSchedulerArgsTab)
        self.UnetLearningRateInput.setObjectName(u"UnetLearningRateInput")

        self.UnetLearningRateLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.UnetLearningRateInput)


        self.LearningRateLayout.addLayout(self.UnetLearningRateLayout)

        self.TextEncoderLearningRateLayout = QFormLayout()
        self.TextEncoderLearningRateLayout.setObjectName(u"TextEncoderLearningRateLayout")
        self.TextEncoderLearningRateLabel = QLabel(self.BasicOptimizerSchedulerArgsTab)
        self.TextEncoderLearningRateLabel.setObjectName(u"TextEncoderLearningRateLabel")

        self.TextEncoderLearningRateLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.TextEncoderLearningRateLabel)

        self.TextEncoderLearningRateInput = QLineEdit(self.BasicOptimizerSchedulerArgsTab)
        self.TextEncoderLearningRateInput.setObjectName(u"TextEncoderLearningRateInput")

        self.TextEncoderLearningRateLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.TextEncoderLearningRateInput)


        self.LearningRateLayout.addLayout(self.TextEncoderLearningRateLayout)


        self.formLayout_3.setLayout(1, QFormLayout.ItemRole.SpanningRole, self.LearningRateLayout)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.formLayout_4 = QFormLayout()
        self.formLayout_4.setObjectName(u"formLayout_4")
        self.CyclesLabel = QLabel(self.BasicOptimizerSchedulerArgsTab)
        self.CyclesLabel.setObjectName(u"CyclesLabel")

        self.formLayout_4.setWidget(0, QFormLayout.ItemRole.LabelRole, self.CyclesLabel)

        self.CyclesInput = SpinBox(self.BasicOptimizerSchedulerArgsTab)
        self.CyclesInput.setObjectName(u"CyclesInput")
        sizePolicy1.setHeightForWidth(self.CyclesInput.sizePolicy().hasHeightForWidth())
        self.CyclesInput.setSizePolicy(sizePolicy1)
        self.CyclesInput.setMinimum(1)

        self.formLayout_4.setWidget(0, QFormLayout.ItemRole.FieldRole, self.CyclesInput)


        self.horizontalLayout_2.addLayout(self.formLayout_4)

        self.formLayout_5 = QFormLayout()
        self.formLayout_5.setObjectName(u"formLayout_5")
        self.WarmupRatioLabel = QLabel(self.BasicOptimizerSchedulerArgsTab)
        self.WarmupRatioLabel.setObjectName(u"WarmupRatioLabel")
        self.WarmupRatioLabel.setEnabled(True)

        self.formLayout_5.setWidget(0, QFormLayout.ItemRole.LabelRole, self.WarmupRatioLabel)

        self.WarmupRatioInput = DoubleSpinBox(self.BasicOptimizerSchedulerArgsTab)
        self.WarmupRatioInput.setObjectName(u"WarmupRatioInput")
        self.WarmupRatioInput.setEnabled(False)
        sizePolicy1.setHeightForWidth(self.WarmupRatioInput.sizePolicy().hasHeightForWidth())
        self.WarmupRatioInput.setSizePolicy(sizePolicy1)
        self.WarmupRatioInput.setDecimals(4)
        self.WarmupRatioInput.setMinimum(0.000100000000000)
        self.WarmupRatioInput.setMaximum(1.000000000000000)
        self.WarmupRatioInput.setSingleStep(0.100000000000000)

        self.formLayout_5.setWidget(0, QFormLayout.ItemRole.FieldRole, self.WarmupRatioInput)


        self.horizontalLayout_2.addLayout(self.formLayout_5)

        self.formLayout_6 = QFormLayout()
        self.formLayout_6.setObjectName(u"formLayout_6")
        self.PolynomialPowerLabel = QLabel(self.BasicOptimizerSchedulerArgsTab)
        self.PolynomialPowerLabel.setObjectName(u"PolynomialPowerLabel")
        self.PolynomialPowerLabel.setEnabled(True)

        self.formLayout_6.setWidget(0, QFormLayout.ItemRole.LabelRole, self.PolynomialPowerLabel)

        self.PolynomialPowerInput = DoubleSpinBox(self.BasicOptimizerSchedulerArgsTab)
        self.PolynomialPowerInput.setObjectName(u"PolynomialPowerInput")
        self.PolynomialPowerInput.setEnabled(False)
        sizePolicy1.setHeightForWidth(self.PolynomialPowerInput.sizePolicy().hasHeightForWidth())
        self.PolynomialPowerInput.setSizePolicy(sizePolicy1)
        self.PolynomialPowerInput.setDecimals(4)
        self.PolynomialPowerInput.setMinimum(0.000100000000000)
        self.PolynomialPowerInput.setSingleStep(0.100000000000000)
        self.PolynomialPowerInput.setValue(1.000000000000000)

        self.formLayout_6.setWidget(0, QFormLayout.ItemRole.FieldRole, self.PolynomialPowerInput)


        self.horizontalLayout_2.addLayout(self.formLayout_6)


        self.formLayout_3.setLayout(2, QFormLayout.ItemRole.SpanningRole, self.horizontalLayout_2)

        self.OptimizerSchedulerTabView.addTab(self.BasicOptimizerSchedulerArgsTab, "")
        self.OptimizerArgsTab = QWidget()
        self.OptimizerArgsTab.setObjectName(u"OptimizerArgsTab")
        self.verticalLayout = QVBoxLayout(self.OptimizerArgsTab)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.AddOptimizerArgLayout = QHBoxLayout()
        self.AddOptimizerArgLayout.setObjectName(u"AddOptimizerArgLayout")
        self.AddOptimizerArgButton = QPushButton(self.OptimizerArgsTab)
        self.AddOptimizerArgButton.setObjectName(u"AddOptimizerArgButton")

        self.AddOptimizerArgLayout.addWidget(self.AddOptimizerArgButton)

        self.ClearOptimizerArgsButton = QPushButton(self.OptimizerArgsTab)
        self.ClearOptimizerArgsButton.setObjectName(u"ClearOptimizerArgsButton")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.ClearOptimizerArgsButton.sizePolicy().hasHeightForWidth())
        self.ClearOptimizerArgsButton.setSizePolicy(sizePolicy2)

        self.AddOptimizerArgLayout.addWidget(self.ClearOptimizerArgsButton)


        self.verticalLayout.addLayout(self.AddOptimizerArgLayout)

        self.OptimizerArgsScrollArea = QScrollArea(self.OptimizerArgsTab)
        self.OptimizerArgsScrollArea.setObjectName(u"OptimizerArgsScrollArea")
        self.OptimizerArgsScrollArea.setWidgetResizable(True)
        self.OptimizerArgsScrollAreaWidget = QWidget()
        self.OptimizerArgsScrollAreaWidget.setObjectName(u"OptimizerArgsScrollAreaWidget")
        self.OptimizerArgsScrollAreaWidget.setGeometry(QRect(0, 0, 719, 113))
        self.verticalLayout_3 = QVBoxLayout(self.OptimizerArgsScrollAreaWidget)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.OptimizerArgsScrollArea.setWidget(self.OptimizerArgsScrollAreaWidget)

        self.verticalLayout.addWidget(self.OptimizerArgsScrollArea)

        self.OptimizerSchedulerTabView.addTab(self.OptimizerArgsTab, "")
        self.SchedulerArgsTab = QWidget()
        self.SchedulerArgsTab.setObjectName(u"SchedulerArgsTab")
        self.verticalLayout_2 = QVBoxLayout(self.SchedulerArgsTab)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.AddSchedulerArgLayout = QHBoxLayout()
        self.AddSchedulerArgLayout.setObjectName(u"AddSchedulerArgLayout")
        self.AddSchedulerArgButton = QPushButton(self.SchedulerArgsTab)
        self.AddSchedulerArgButton.setObjectName(u"AddSchedulerArgButton")

        self.AddSchedulerArgLayout.addWidget(self.AddSchedulerArgButton)

        self.ClearSchedulerArgsButton = QPushButton(self.SchedulerArgsTab)
        self.ClearSchedulerArgsButton.setObjectName(u"ClearSchedulerArgsButton")
        sizePolicy2.setHeightForWidth(self.ClearSchedulerArgsButton.sizePolicy().hasHeightForWidth())
        self.ClearSchedulerArgsButton.setSizePolicy(sizePolicy2)

        self.AddSchedulerArgLayout.addWidget(self.ClearSchedulerArgsButton)


        self.verticalLayout_2.addLayout(self.AddSchedulerArgLayout)

        self.SchedulerArgsScrollArea = QScrollArea(self.SchedulerArgsTab)
        self.SchedulerArgsScrollArea.setObjectName(u"SchedulerArgsScrollArea")
        self.SchedulerArgsScrollArea.setWidgetResizable(True)
        self.SchedulerArgsScrollAreaWidget = QWidget()
        self.SchedulerArgsScrollAreaWidget.setObjectName(u"SchedulerArgsScrollAreaWidget")
        self.SchedulerArgsScrollAreaWidget.setGeometry(QRect(0, 0, 719, 113))
        self.verticalLayout_4 = QVBoxLayout(self.SchedulerArgsScrollAreaWidget)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.SchedulerArgsScrollArea.setWidget(self.SchedulerArgsScrollAreaWidget)

        self.verticalLayout_2.addWidget(self.SchedulerArgsScrollArea)

        self.OptimizerSchedulerTabView.addTab(self.SchedulerArgsTab, "")

        self.formLayout_7.setWidget(0, QFormLayout.ItemRole.SpanningRole, self.OptimizerSchedulerTabView)


        self.retranslateUi(OptimizerSchedulerForm)

        self.OptimizerSchedulerTabView.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(OptimizerSchedulerForm)
    # setupUi

    def retranslateUi(self, OptimizerSchedulerForm):
        OptimizerSchedulerForm.setWindowTitle(QCoreApplication.translate("OptimizerSchedulerForm", u"Form", None))
        self.OptimizerTypeLabel.setText(QCoreApplication.translate("OptimizerSchedulerForm", u"Optimizer Type:", None))
        self.OptimizerTypeSelector.setItemText(0, QCoreApplication.translate("OptimizerSchedulerForm", u"AdamW8bit", None))
        self.OptimizerTypeSelector.setItemText(1, QCoreApplication.translate("OptimizerSchedulerForm", u"PagedAdamW8bit", None))
        self.OptimizerTypeSelector.setItemText(2, QCoreApplication.translate("OptimizerSchedulerForm", u"Lion8bit", None))
        self.OptimizerTypeSelector.setItemText(3, QCoreApplication.translate("OptimizerSchedulerForm", u"DAdaptAdam", None))
        self.OptimizerTypeSelector.setItemText(4, QCoreApplication.translate("OptimizerSchedulerForm", u"AdaFactor", None))

        self.LearningRateSchedulerLabel.setText(QCoreApplication.translate("OptimizerSchedulerForm", u"LR Scheduler:", None))
        self.LearningRateSchedulerSelector.setItemText(0, QCoreApplication.translate("OptimizerSchedulerForm", u"Cosine With Restarts", None))
        self.LearningRateSchedulerSelector.setItemText(1, QCoreApplication.translate("OptimizerSchedulerForm", u"Cosine", None))
        self.LearningRateSchedulerSelector.setItemText(2, QCoreApplication.translate("OptimizerSchedulerForm", u"Polynomial", None))
        self.LearningRateSchedulerSelector.setItemText(3, QCoreApplication.translate("OptimizerSchedulerForm", u"Constant", None))
        self.LearningRateSchedulerSelector.setItemText(4, QCoreApplication.translate("OptimizerSchedulerForm", u"Constant W/ Warmup", None))
        self.LearningRateSchedulerSelector.setItemText(5, QCoreApplication.translate("OptimizerSchedulerForm", u"Linear", None))
        self.LearningRateSchedulerSelector.setItemText(6, QCoreApplication.translate("OptimizerSchedulerForm", u"AdaFactor", None))

        self.UserDefinedOptimizerEnable.setText(QCoreApplication.translate("OptimizerSchedulerForm", u"User Defined Optimizer:", None))
        self.UserDefinedLearningRateSchedulerEnable.setText(QCoreApplication.translate("OptimizerSchedulerForm", u"User Defined LR Scheduler:", None))
        self.UnetLearningRateLabel.setText(QCoreApplication.translate("OptimizerSchedulerForm", u"Unet Learning Rate:", None))
        self.UnetLearningRateInput.setText(QCoreApplication.translate("OptimizerSchedulerForm", u"1e-4", None))
        self.TextEncoderLearningRateLabel.setText(QCoreApplication.translate("OptimizerSchedulerForm", u"Text Encoder Learning Rate:", None))
        self.TextEncoderLearningRateInput.setText(QCoreApplication.translate("OptimizerSchedulerForm", u"1e-4", None))
#if QT_CONFIG(tooltip)
        self.CyclesLabel.setToolTip(QCoreApplication.translate("OptimizerSchedulerForm", u"<html><head/><body><p>Previously &quot;Repeats&quot;. this value is technically not accurate to the way it actually works, because it's number of cycles, so I changed the name to be Cycles to better reflect this behavior</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.CyclesLabel.setText(QCoreApplication.translate("OptimizerSchedulerForm", u"Cycles:", None))
        self.WarmupRatioLabel.setText(QCoreApplication.translate("OptimizerSchedulerForm", u"Warmup Ratio:", None))
        self.PolynomialPowerLabel.setText(QCoreApplication.translate("OptimizerSchedulerForm", u"Polynomial Power:", None))
        self.OptimizerSchedulerTabView.setTabText(self.OptimizerSchedulerTabView.indexOf(self.BasicOptimizerSchedulerArgsTab), QCoreApplication.translate("OptimizerSchedulerForm", u"Basic Args", None))
        self.AddOptimizerArgButton.setText(QCoreApplication.translate("OptimizerSchedulerForm", u"Add Optimizer Arg", None))
        self.ClearOptimizerArgsButton.setText("")
        self.OptimizerSchedulerTabView.setTabText(self.OptimizerSchedulerTabView.indexOf(self.OptimizerArgsTab), QCoreApplication.translate("OptimizerSchedulerForm", u"Optimizer Args", None))
        self.AddSchedulerArgButton.setText(QCoreApplication.translate("OptimizerSchedulerForm", u"Add Scheduler Arg", None))
        self.ClearSchedulerArgsButton.setText("")
        self.OptimizerSchedulerTabView.setTabText(self.OptimizerSchedulerTabView.indexOf(self.SchedulerArgsTab), QCoreApplication.translate("OptimizerSchedulerForm", u"Scheduler Args", None))
    # retranslateUi

