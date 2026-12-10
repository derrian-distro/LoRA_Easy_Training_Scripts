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
from PySide6.QtWidgets import (QApplication, QCheckBox, QFormLayout, QFrame,
    QGridLayout, QGroupBox, QHBoxLayout, QLabel,
    QLayout, QLineEdit, QPushButton, QScrollArea,
    QSizePolicy, QVBoxLayout, QWidget)

from Replacers.ComboBox import ComboBox
from Replacers.DoubleSpinBox import DoubleSpinBox
from Replacers.SpinBox import SpinBox
from Replacers.TabView import TabView

class Ui_NetworkForm(object):
    def setupUi(self, NetworkForm):
        if not NetworkForm.objectName():
            NetworkForm.setObjectName(u"NetworkForm")
        NetworkForm.resize(680, 398)
        self.verticalLayout_2 = QVBoxLayout(NetworkForm)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.NetworkBasicAdvancedTabView = TabView(NetworkForm)
        self.NetworkBasicAdvancedTabView.setObjectName(u"NetworkBasicAdvancedTabView")
        self.BasicNetworkArgsTab = QWidget()
        self.BasicNetworkArgsTab.setObjectName(u"BasicNetworkArgsTab")
        self.gridLayout_2 = QGridLayout(self.BasicNetworkArgsTab)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.NetworkNormalLayout = QHBoxLayout()
        self.NetworkNormalLayout.setObjectName(u"NetworkNormalLayout")
        self.NetworkDimLayout = QFormLayout()
        self.NetworkDimLayout.setObjectName(u"NetworkDimLayout")
        self.NetworkDimLabel = QLabel(self.BasicNetworkArgsTab)
        self.NetworkDimLabel.setObjectName(u"NetworkDimLabel")

        self.NetworkDimLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.NetworkDimLabel)

        self.NetworkDimInput = SpinBox(self.BasicNetworkArgsTab)
        self.NetworkDimInput.setObjectName(u"NetworkDimInput")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.NetworkDimInput.sizePolicy().hasHeightForWidth())
        self.NetworkDimInput.setSizePolicy(sizePolicy)
        self.NetworkDimInput.setMinimum(1)
        self.NetworkDimInput.setMaximum(999999999)
        self.NetworkDimInput.setValue(32)

        self.NetworkDimLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.NetworkDimInput)


        self.NetworkNormalLayout.addLayout(self.NetworkDimLayout)

        self.NetworkAlphaLayout = QFormLayout()
        self.NetworkAlphaLayout.setObjectName(u"NetworkAlphaLayout")
        self.NetworkAlphaLabel = QLabel(self.BasicNetworkArgsTab)
        self.NetworkAlphaLabel.setObjectName(u"NetworkAlphaLabel")

        self.NetworkAlphaLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.NetworkAlphaLabel)

        self.NetworkAlphaInput = SpinBox(self.BasicNetworkArgsTab)
        self.NetworkAlphaInput.setObjectName(u"NetworkAlphaInput")
        self.NetworkAlphaInput.setMinimum(1)
        self.NetworkAlphaInput.setMaximum(999999999)
        self.NetworkAlphaInput.setValue(16)

        self.NetworkAlphaLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.NetworkAlphaInput)


        self.NetworkNormalLayout.addLayout(self.NetworkAlphaLayout)

        self.TrainOnLayout = QFormLayout()
        self.TrainOnLayout.setObjectName(u"TrainOnLayout")
        self.TrainOnLabel = QLabel(self.BasicNetworkArgsTab)
        self.TrainOnLabel.setObjectName(u"TrainOnLabel")

        self.TrainOnLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.TrainOnLabel)

        self.TrainOnSelector = ComboBox(self.BasicNetworkArgsTab)
        self.TrainOnSelector.addItem("")
        self.TrainOnSelector.addItem("")
        self.TrainOnSelector.addItem("")
        self.TrainOnSelector.setObjectName(u"TrainOnSelector")

        self.TrainOnLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.TrainOnSelector)


        self.NetworkNormalLayout.addLayout(self.TrainOnLayout)


        self.gridLayout_2.addLayout(self.NetworkNormalLayout, 4, 0, 1, 1)

        self.AddNetworkArgLayout = QHBoxLayout()
        self.AddNetworkArgLayout.setObjectName(u"AddNetworkArgLayout")
        self.AddNetworkArgButton = QPushButton(self.BasicNetworkArgsTab)
        self.AddNetworkArgButton.setObjectName(u"AddNetworkArgButton")

        self.AddNetworkArgLayout.addWidget(self.AddNetworkArgButton)

        self.ClearNetworkArgButton = QPushButton(self.BasicNetworkArgsTab)
        self.ClearNetworkArgButton.setObjectName(u"ClearNetworkArgButton")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.ClearNetworkArgButton.sizePolicy().hasHeightForWidth())
        self.ClearNetworkArgButton.setSizePolicy(sizePolicy1)

        self.AddNetworkArgLayout.addWidget(self.ClearNetworkArgButton)


        self.gridLayout_2.addLayout(self.AddNetworkArgLayout, 6, 0, 1, 1)

        self.NetworkArgScrollArea = QScrollArea(self.BasicNetworkArgsTab)
        self.NetworkArgScrollArea.setObjectName(u"NetworkArgScrollArea")
        self.NetworkArgScrollArea.setWidgetResizable(True)
        self.NetworkArgScrollAreaWidget = QWidget()
        self.NetworkArgScrollAreaWidget.setObjectName(u"NetworkArgScrollAreaWidget")
        self.NetworkArgScrollAreaWidget.setGeometry(QRect(0, 0, 628, 207))
        self.verticalLayout = QVBoxLayout(self.NetworkArgScrollAreaWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.NetworkArgScrollArea.setWidget(self.NetworkArgScrollAreaWidget)

        self.gridLayout_2.addWidget(self.NetworkArgScrollArea, 7, 0, 1, 1)

        self.line = QFrame(self.BasicNetworkArgsTab)
        self.line.setObjectName(u"line")
        self.line.setFrameShape(QFrame.Shape.HLine)
        self.line.setFrameShadow(QFrame.Shadow.Sunken)

        self.gridLayout_2.addWidget(self.line, 5, 0, 1, 1)

        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.UserDefinedNetworkModuleLayout = QFormLayout()
        self.UserDefinedNetworkModuleLayout.setObjectName(u"UserDefinedNetworkModuleLayout")
        self.UserDefinedNetworkModuleEnable = QCheckBox(self.BasicNetworkArgsTab)
        self.UserDefinedNetworkModuleEnable.setObjectName(u"UserDefinedNetworkModuleEnable")

        self.UserDefinedNetworkModuleLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.UserDefinedNetworkModuleEnable)

        self.UserDefinedNetworkModuleInput = QLineEdit(self.BasicNetworkArgsTab)
        self.UserDefinedNetworkModuleInput.setObjectName(u"UserDefinedNetworkModuleInput")
        self.UserDefinedNetworkModuleInput.setEnabled(False)
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.UserDefinedNetworkModuleInput.sizePolicy().hasHeightForWidth())
        self.UserDefinedNetworkModuleInput.setSizePolicy(sizePolicy2)

        self.UserDefinedNetworkModuleLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.UserDefinedNetworkModuleInput)


        self.gridLayout.addLayout(self.UserDefinedNetworkModuleLayout, 0, 1, 1, 1)

        self.NetworkModuleLayout = QFormLayout()
        self.NetworkModuleLayout.setObjectName(u"NetworkModuleLayout")
        self.NetworkModuleLayout.setSizeConstraint(QLayout.SetDefaultConstraint)
        self.NetworkModuleLabel = QLabel(self.BasicNetworkArgsTab)
        self.NetworkModuleLabel.setObjectName(u"NetworkModuleLabel")

        self.NetworkModuleLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.NetworkModuleLabel)

        self.NetworkModuleSelector = ComboBox(self.BasicNetworkArgsTab)
        self.NetworkModuleSelector.addItem("")
        self.NetworkModuleSelector.addItem("")
        self.NetworkModuleSelector.addItem("")
        self.NetworkModuleSelector.setObjectName(u"NetworkModuleSelector")

        self.NetworkModuleLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.NetworkModuleSelector)


        self.gridLayout.addLayout(self.NetworkModuleLayout, 0, 0, 1, 1)


        self.gridLayout_2.addLayout(self.gridLayout, 0, 0, 1, 1)

        self.NetworkBasicAdvancedTabView.addTab(self.BasicNetworkArgsTab, "")
        self.AdvancedNetworkArgsTab = QWidget()
        self.AdvancedNetworkArgsTab.setObjectName(u"AdvancedNetworkArgsTab")
        self.formLayout = QFormLayout(self.AdvancedNetworkArgsTab)
        self.formLayout.setObjectName(u"formLayout")
        self.NoiseOffsetLabel = QLabel(self.AdvancedNetworkArgsTab)
        self.NoiseOffsetLabel.setObjectName(u"NoiseOffsetLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.NoiseOffsetLabel)

        self.NoiseOffsetLayout = QHBoxLayout()
        self.NoiseOffsetLayout.setObjectName(u"NoiseOffsetLayout")
        self.NoiseOffsetSelector = ComboBox(self.AdvancedNetworkArgsTab)
        self.NoiseOffsetSelector.addItem("")
        self.NoiseOffsetSelector.addItem("")
        self.NoiseOffsetSelector.addItem("")
        self.NoiseOffsetSelector.setObjectName(u"NoiseOffsetSelector")

        self.NoiseOffsetLayout.addWidget(self.NoiseOffsetSelector)

        self.NoiseOffsetInput = DoubleSpinBox(self.AdvancedNetworkArgsTab)
        self.NoiseOffsetInput.setObjectName(u"NoiseOffsetInput")
        self.NoiseOffsetInput.setEnabled(False)
        sizePolicy.setHeightForWidth(self.NoiseOffsetInput.sizePolicy().hasHeightForWidth())
        self.NoiseOffsetInput.setSizePolicy(sizePolicy)
        self.NoiseOffsetInput.setDecimals(4)
        self.NoiseOffsetInput.setMinimum(0.000100000000000)
        self.NoiseOffsetInput.setSingleStep(0.100000000000000)

        self.NoiseOffsetLayout.addWidget(self.NoiseOffsetInput)


        self.formLayout.setLayout(0, QFormLayout.ItemRole.FieldRole, self.NoiseOffsetLayout)

        self.MultiresNoiseEnable = QCheckBox(self.AdvancedNetworkArgsTab)
        self.MultiresNoiseEnable.setObjectName(u"MultiresNoiseEnable")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.MultiresNoiseEnable)

        self.MultiresNoiseLayout = QHBoxLayout()
        self.MultiresNoiseLayout.setObjectName(u"MultiresNoiseLayout")
        self.MultiresIterationsLayout = QFormLayout()
        self.MultiresIterationsLayout.setObjectName(u"MultiresIterationsLayout")
        self.MultiresIterationsLabel = QLabel(self.AdvancedNetworkArgsTab)
        self.MultiresIterationsLabel.setObjectName(u"MultiresIterationsLabel")
        self.MultiresIterationsLabel.setEnabled(False)

        self.MultiresIterationsLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.MultiresIterationsLabel)

        self.MultiresIterationsInput = SpinBox(self.AdvancedNetworkArgsTab)
        self.MultiresIterationsInput.setObjectName(u"MultiresIterationsInput")
        self.MultiresIterationsInput.setEnabled(False)
        self.MultiresIterationsInput.setMinimum(1)
        self.MultiresIterationsInput.setValue(6)

        self.MultiresIterationsLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.MultiresIterationsInput)


        self.MultiresNoiseLayout.addLayout(self.MultiresIterationsLayout)

        self.MultiresDiscountLayout = QFormLayout()
        self.MultiresDiscountLayout.setObjectName(u"MultiresDiscountLayout")
        self.MultiresDiscountLabel = QLabel(self.AdvancedNetworkArgsTab)
        self.MultiresDiscountLabel.setObjectName(u"MultiresDiscountLabel")
        self.MultiresDiscountLabel.setEnabled(False)

        self.MultiresDiscountLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.MultiresDiscountLabel)

        self.MultiresDiscountInput = DoubleSpinBox(self.AdvancedNetworkArgsTab)
        self.MultiresDiscountInput.setObjectName(u"MultiresDiscountInput")
        self.MultiresDiscountInput.setEnabled(False)
        self.MultiresDiscountInput.setDecimals(4)
        self.MultiresDiscountInput.setMinimum(0.000100000000000)
        self.MultiresDiscountInput.setSingleStep(0.100000000000000)
        self.MultiresDiscountInput.setValue(0.300000000000000)

        self.MultiresDiscountLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.MultiresDiscountInput)


        self.MultiresNoiseLayout.addLayout(self.MultiresDiscountLayout)


        self.formLayout.setLayout(1, QFormLayout.ItemRole.FieldRole, self.MultiresNoiseLayout)

        self.IPNoiseGammaLabel = QLabel(self.AdvancedNetworkArgsTab)
        self.IPNoiseGammaLabel.setObjectName(u"IPNoiseGammaLabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.IPNoiseGammaLabel)

        self.IPNoiseGammaLayout = QHBoxLayout()
        self.IPNoiseGammaLayout.setObjectName(u"IPNoiseGammaLayout")
        self.IPNoiseGammaSelector = ComboBox(self.AdvancedNetworkArgsTab)
        self.IPNoiseGammaSelector.addItem("")
        self.IPNoiseGammaSelector.addItem("")
        self.IPNoiseGammaSelector.addItem("")
        self.IPNoiseGammaSelector.setObjectName(u"IPNoiseGammaSelector")

        self.IPNoiseGammaLayout.addWidget(self.IPNoiseGammaSelector)

        self.IPNoiseGammaInput = DoubleSpinBox(self.AdvancedNetworkArgsTab)
        self.IPNoiseGammaInput.setObjectName(u"IPNoiseGammaInput")
        self.IPNoiseGammaInput.setEnabled(False)
        self.IPNoiseGammaInput.setDecimals(4)
        self.IPNoiseGammaInput.setMinimum(0.000100000000000)
        self.IPNoiseGammaInput.setSingleStep(0.100000000000000)

        self.IPNoiseGammaLayout.addWidget(self.IPNoiseGammaInput)


        self.formLayout.setLayout(2, QFormLayout.ItemRole.FieldRole, self.IPNoiseGammaLayout)

        self.SNRArgumentsLayout = QHBoxLayout()
        self.SNRArgumentsLayout.setObjectName(u"SNRArgumentsLayout")
        self.ZeroTerminalSNREnable = QCheckBox(self.AdvancedNetworkArgsTab)
        self.ZeroTerminalSNREnable.setObjectName(u"ZeroTerminalSNREnable")
        sizePolicy1.setHeightForWidth(self.ZeroTerminalSNREnable.sizePolicy().hasHeightForWidth())
        self.ZeroTerminalSNREnable.setSizePolicy(sizePolicy1)

        self.SNRArgumentsLayout.addWidget(self.ZeroTerminalSNREnable)

        self.MinSNRGammaLayout = QFormLayout()
        self.MinSNRGammaLayout.setObjectName(u"MinSNRGammaLayout")
        self.MinSNRGammaEnable = QCheckBox(self.AdvancedNetworkArgsTab)
        self.MinSNRGammaEnable.setObjectName(u"MinSNRGammaEnable")

        self.MinSNRGammaLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.MinSNRGammaEnable)

        self.MinSNRGammaInput = DoubleSpinBox(self.AdvancedNetworkArgsTab)
        self.MinSNRGammaInput.setObjectName(u"MinSNRGammaInput")
        self.MinSNRGammaInput.setEnabled(False)
        self.MinSNRGammaInput.setDecimals(4)
        self.MinSNRGammaInput.setMinimum(0.000100000000000)
        self.MinSNRGammaInput.setValue(5.000000000000000)

        self.MinSNRGammaLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.MinSNRGammaInput)


        self.SNRArgumentsLayout.addLayout(self.MinSNRGammaLayout)


        self.formLayout.setLayout(3, QFormLayout.ItemRole.SpanningRole, self.SNRArgumentsLayout)

        self.LossTypeLabel = QLabel(self.AdvancedNetworkArgsTab)
        self.LossTypeLabel.setObjectName(u"LossTypeLabel")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.LabelRole, self.LossTypeLabel)

        self.LossTypeSelector = ComboBox(self.AdvancedNetworkArgsTab)
        self.LossTypeSelector.addItem("")
        self.LossTypeSelector.addItem("")
        self.LossTypeSelector.addItem("")
        self.LossTypeSelector.addItem("")
        self.LossTypeSelector.setObjectName(u"LossTypeSelector")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.FieldRole, self.LossTypeSelector)

        self.HuberArgumentsGroup = QGroupBox(self.AdvancedNetworkArgsTab)
        self.HuberArgumentsGroup.setObjectName(u"HuberArgumentsGroup")
        self.HuberArgumentsGroup.setEnabled(False)
        self.formLayout_9 = QFormLayout(self.HuberArgumentsGroup)
        self.formLayout_9.setObjectName(u"formLayout_9")
        self.HuberScheduleLabel = QLabel(self.HuberArgumentsGroup)
        self.HuberScheduleLabel.setObjectName(u"HuberScheduleLabel")

        self.formLayout_9.setWidget(0, QFormLayout.ItemRole.LabelRole, self.HuberScheduleLabel)

        self.HuberScheduleSelector = ComboBox(self.HuberArgumentsGroup)
        self.HuberScheduleSelector.addItem("")
        self.HuberScheduleSelector.addItem("")
        self.HuberScheduleSelector.addItem("")
        self.HuberScheduleSelector.setObjectName(u"HuberScheduleSelector")

        self.formLayout_9.setWidget(0, QFormLayout.ItemRole.FieldRole, self.HuberScheduleSelector)

        self.HuberCLabel = QLabel(self.HuberArgumentsGroup)
        self.HuberCLabel.setObjectName(u"HuberCLabel")

        self.formLayout_9.setWidget(1, QFormLayout.ItemRole.LabelRole, self.HuberCLabel)

        self.HuberCInput = DoubleSpinBox(self.HuberArgumentsGroup)
        self.HuberCInput.setObjectName(u"HuberCInput")
        self.HuberCInput.setDecimals(4)
        self.HuberCInput.setMinimum(0.000100000000000)
        self.HuberCInput.setSingleStep(0.100000000000000)
        self.HuberCInput.setValue(0.100000000000000)

        self.formLayout_9.setWidget(1, QFormLayout.ItemRole.FieldRole, self.HuberCInput)

        self.HuberScaleLabel = QLabel(self.HuberArgumentsGroup)
        self.HuberScaleLabel.setObjectName(u"HuberScaleLabel")

        self.formLayout_9.setWidget(2, QFormLayout.ItemRole.LabelRole, self.HuberScaleLabel)

        self.HuberScaleInput = DoubleSpinBox(self.HuberArgumentsGroup)
        self.HuberScaleInput.setObjectName(u"HuberScaleInput")
        self.HuberScaleInput.setDecimals(4)
        self.HuberScaleInput.setMinimum(0.000100000000000)
        self.HuberScaleInput.setSingleStep(0.100000000000000)
        self.HuberScaleInput.setValue(1.000000000000000)

        self.formLayout_9.setWidget(2, QFormLayout.ItemRole.FieldRole, self.HuberScaleInput)


        self.formLayout.setWidget(7, QFormLayout.ItemRole.SpanningRole, self.HuberArgumentsGroup)

        self.NetworkDropoutEnable = QCheckBox(self.AdvancedNetworkArgsTab)
        self.NetworkDropoutEnable.setObjectName(u"NetworkDropoutEnable")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.NetworkDropoutEnable)

        self.NetworkDropoutInput = DoubleSpinBox(self.AdvancedNetworkArgsTab)
        self.NetworkDropoutInput.setObjectName(u"NetworkDropoutInput")
        self.NetworkDropoutInput.setEnabled(False)
        self.NetworkDropoutInput.setDecimals(4)
        self.NetworkDropoutInput.setMinimum(0.000100000000000)
        self.NetworkDropoutInput.setMaximum(1.000000000000000)
        self.NetworkDropoutInput.setSingleStep(0.100000000000000)

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.NetworkDropoutInput)

        self.NetworkBasicAdvancedTabView.addTab(self.AdvancedNetworkArgsTab, "")

        self.verticalLayout_2.addWidget(self.NetworkBasicAdvancedTabView)


        self.retranslateUi(NetworkForm)

        self.NetworkBasicAdvancedTabView.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(NetworkForm)
    # setupUi

    def retranslateUi(self, NetworkForm):
        NetworkForm.setWindowTitle(QCoreApplication.translate("NetworkForm", u"Form", None))
#if QT_CONFIG(tooltip)
        self.NetworkBasicAdvancedTabView.setToolTip(QCoreApplication.translate("NetworkForm", u"<html><head/><body><p><br/></p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.NetworkDimLabel.setText(QCoreApplication.translate("NetworkForm", u"Network Dim:", None))
        self.NetworkAlphaLabel.setText(QCoreApplication.translate("NetworkForm", u"Network Alpha:", None))
        self.TrainOnLabel.setText(QCoreApplication.translate("NetworkForm", u"Train On:", None))
        self.TrainOnSelector.setItemText(0, QCoreApplication.translate("NetworkForm", u"Both", None))
        self.TrainOnSelector.setItemText(1, QCoreApplication.translate("NetworkForm", u"Unet", None))
        self.TrainOnSelector.setItemText(2, QCoreApplication.translate("NetworkForm", u"TE", None))

        self.AddNetworkArgButton.setText(QCoreApplication.translate("NetworkForm", u"Add Network Arg", None))
        self.ClearNetworkArgButton.setText("")
        self.UserDefinedNetworkModuleEnable.setText(QCoreApplication.translate("NetworkForm", u"User Defined Network Module:", None))
        self.NetworkModuleLabel.setText(QCoreApplication.translate("NetworkForm", u"Network Module:", None))
        self.NetworkModuleSelector.setItemText(0, QCoreApplication.translate("NetworkForm", u"LoRA", None))
        self.NetworkModuleSelector.setItemText(1, QCoreApplication.translate("NetworkForm", u"LoHA", None))
        self.NetworkModuleSelector.setItemText(2, QCoreApplication.translate("NetworkForm", u"LoKR", None))

        self.NetworkBasicAdvancedTabView.setTabText(self.NetworkBasicAdvancedTabView.indexOf(self.BasicNetworkArgsTab), QCoreApplication.translate("NetworkForm", u"Basic Args", None))
        self.NoiseOffsetLabel.setText(QCoreApplication.translate("NetworkForm", u"Noise Offset:", None))
        self.NoiseOffsetSelector.setItemText(0, QCoreApplication.translate("NetworkForm", u"None", None))
        self.NoiseOffsetSelector.setItemText(1, QCoreApplication.translate("NetworkForm", u"Yes", None))
        self.NoiseOffsetSelector.setItemText(2, QCoreApplication.translate("NetworkForm", u"Yes W/ Random Strength", None))

        self.MultiresNoiseEnable.setText(QCoreApplication.translate("NetworkForm", u"Multires Noise:", None))
        self.MultiresIterationsLabel.setText(QCoreApplication.translate("NetworkForm", u"Iterations", None))
        self.MultiresDiscountLabel.setText(QCoreApplication.translate("NetworkForm", u"Discount", None))
        self.IPNoiseGammaLabel.setText(QCoreApplication.translate("NetworkForm", u"IP Noise Gamma:", None))
        self.IPNoiseGammaSelector.setItemText(0, QCoreApplication.translate("NetworkForm", u"None", None))
        self.IPNoiseGammaSelector.setItemText(1, QCoreApplication.translate("NetworkForm", u"Yes", None))
        self.IPNoiseGammaSelector.setItemText(2, QCoreApplication.translate("NetworkForm", u"Yes W/ Random Strength", None))

        self.ZeroTerminalSNREnable.setText(QCoreApplication.translate("NetworkForm", u"Zero Terminal SNR", None))
        self.MinSNRGammaEnable.setText(QCoreApplication.translate("NetworkForm", u"Min SNR Gamma:", None))
        self.LossTypeLabel.setText(QCoreApplication.translate("NetworkForm", u"Loss Type:", None))
        self.LossTypeSelector.setItemText(0, QCoreApplication.translate("NetworkForm", u"L2", None))
        self.LossTypeSelector.setItemText(1, QCoreApplication.translate("NetworkForm", u"L1", None))
        self.LossTypeSelector.setItemText(2, QCoreApplication.translate("NetworkForm", u"Huber", None))
        self.LossTypeSelector.setItemText(3, QCoreApplication.translate("NetworkForm", u"Smooth L1", None))

        self.HuberArgumentsGroup.setTitle(QCoreApplication.translate("NetworkForm", u"Huber Arguments", None))
        self.HuberScheduleLabel.setText(QCoreApplication.translate("NetworkForm", u"Huber Schedule:", None))
        self.HuberScheduleSelector.setItemText(0, QCoreApplication.translate("NetworkForm", u"SNR", None))
        self.HuberScheduleSelector.setItemText(1, QCoreApplication.translate("NetworkForm", u"Exponential", None))
        self.HuberScheduleSelector.setItemText(2, QCoreApplication.translate("NetworkForm", u"Constant", None))

#if QT_CONFIG(tooltip)
        self.HuberCLabel.setToolTip(QCoreApplication.translate("NetworkForm", u"<html><head/><body><p>I have no clue what this argument actually is, and &quot;C&quot; is the least descriptive thing it can possibly be</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.HuberCLabel.setText(QCoreApplication.translate("NetworkForm", u"Huber \"C\":", None))
        self.HuberScaleLabel.setText(QCoreApplication.translate("NetworkForm", u"Huber Scale:", None))
        self.NetworkDropoutEnable.setText(QCoreApplication.translate("NetworkForm", u"Network Dropout:", None))
        self.NetworkBasicAdvancedTabView.setTabText(self.NetworkBasicAdvancedTabView.indexOf(self.AdvancedNetworkArgsTab), QCoreApplication.translate("NetworkForm", u"Advanced Args", None))
    # retranslateUi

