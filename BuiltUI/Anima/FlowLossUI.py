# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'FlowLossUI.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFormLayout, QHBoxLayout,
    QLabel, QSizePolicy, QWidget)

from Replacers.DoubleSpinBox import DoubleSpinBox

class Ui_FlowLossForm(object):
    def setupUi(self, FlowLossForm):
        if not FlowLossForm.objectName():
            FlowLossForm.setObjectName(u"FlowLossForm")
        FlowLossForm.resize(495, 166)
        self.formLayout_5 = QFormLayout(FlowLossForm)
        self.formLayout_5.setObjectName(u"formLayout_5")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.formLayout = QFormLayout()
        self.formLayout.setObjectName(u"formLayout")
        self.TimestepSamplingLabel = QLabel(FlowLossForm)
        self.TimestepSamplingLabel.setObjectName(u"TimestepSamplingLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.TimestepSamplingLabel)

        self.TimestepSamplingSelector = QComboBox(FlowLossForm)
        self.TimestepSamplingSelector.addItem("")
        self.TimestepSamplingSelector.addItem("")
        self.TimestepSamplingSelector.addItem("")
        self.TimestepSamplingSelector.addItem("")
        self.TimestepSamplingSelector.addItem("")
        self.TimestepSamplingSelector.setObjectName(u"TimestepSamplingSelector")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.TimestepSamplingSelector.sizePolicy().hasHeightForWidth())
        self.TimestepSamplingSelector.setSizePolicy(sizePolicy)

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.TimestepSamplingSelector)


        self.horizontalLayout.addLayout(self.formLayout)

        self.formLayout_2 = QFormLayout()
        self.formLayout_2.setObjectName(u"formLayout_2")
        self.WeightingSchemeLabel = QLabel(FlowLossForm)
        self.WeightingSchemeLabel.setObjectName(u"WeightingSchemeLabel")

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.LabelRole, self.WeightingSchemeLabel)

        self.WeightingSchemeSelector = QComboBox(FlowLossForm)
        self.WeightingSchemeSelector.addItem("")
        self.WeightingSchemeSelector.addItem("")
        self.WeightingSchemeSelector.addItem("")
        self.WeightingSchemeSelector.addItem("")
        self.WeightingSchemeSelector.addItem("")
        self.WeightingSchemeSelector.addItem("")
        self.WeightingSchemeSelector.setObjectName(u"WeightingSchemeSelector")
        sizePolicy.setHeightForWidth(self.WeightingSchemeSelector.sizePolicy().hasHeightForWidth())
        self.WeightingSchemeSelector.setSizePolicy(sizePolicy)

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.FieldRole, self.WeightingSchemeSelector)


        self.horizontalLayout.addLayout(self.formLayout_2)


        self.formLayout_5.setLayout(0, QFormLayout.ItemRole.SpanningRole, self.horizontalLayout)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.formLayout_3 = QFormLayout()
        self.formLayout_3.setObjectName(u"formLayout_3")
        self.DiscreteFlowShiftLabel = QLabel(FlowLossForm)
        self.DiscreteFlowShiftLabel.setObjectName(u"DiscreteFlowShiftLabel")

        self.formLayout_3.setWidget(0, QFormLayout.ItemRole.LabelRole, self.DiscreteFlowShiftLabel)

        self.DiscreteFlowShiftInput = DoubleSpinBox(FlowLossForm)
        self.DiscreteFlowShiftInput.setObjectName(u"DiscreteFlowShiftInput")
        sizePolicy.setHeightForWidth(self.DiscreteFlowShiftInput.sizePolicy().hasHeightForWidth())
        self.DiscreteFlowShiftInput.setSizePolicy(sizePolicy)
        self.DiscreteFlowShiftInput.setMaximum(999.000000000000000)
        self.DiscreteFlowShiftInput.setSingleStep(0.010000000000000)
        self.DiscreteFlowShiftInput.setValue(1.000000000000000)

        self.formLayout_3.setWidget(0, QFormLayout.ItemRole.FieldRole, self.DiscreteFlowShiftInput)

        self.SigmoidScaleLabel = QLabel(FlowLossForm)
        self.SigmoidScaleLabel.setObjectName(u"SigmoidScaleLabel")

        self.formLayout_3.setWidget(1, QFormLayout.ItemRole.LabelRole, self.SigmoidScaleLabel)

        self.SigmoidScaleInput = DoubleSpinBox(FlowLossForm)
        self.SigmoidScaleInput.setObjectName(u"SigmoidScaleInput")
        self.SigmoidScaleInput.setEnabled(False)
        sizePolicy.setHeightForWidth(self.SigmoidScaleInput.sizePolicy().hasHeightForWidth())
        self.SigmoidScaleInput.setSizePolicy(sizePolicy)
        self.SigmoidScaleInput.setMaximum(999.000000000000000)
        self.SigmoidScaleInput.setSingleStep(0.010000000000000)
        self.SigmoidScaleInput.setValue(1.000000000000000)

        self.formLayout_3.setWidget(1, QFormLayout.ItemRole.FieldRole, self.SigmoidScaleInput)


        self.horizontalLayout_2.addLayout(self.formLayout_3)

        self.formLayout_4 = QFormLayout()
        self.formLayout_4.setObjectName(u"formLayout_4")
        self.LogitMeanLabel = QLabel(FlowLossForm)
        self.LogitMeanLabel.setObjectName(u"LogitMeanLabel")

        self.formLayout_4.setWidget(0, QFormLayout.ItemRole.LabelRole, self.LogitMeanLabel)

        self.LogitMeanInput = DoubleSpinBox(FlowLossForm)
        self.LogitMeanInput.setObjectName(u"LogitMeanInput")
        self.LogitMeanInput.setEnabled(False)
        sizePolicy.setHeightForWidth(self.LogitMeanInput.sizePolicy().hasHeightForWidth())
        self.LogitMeanInput.setSizePolicy(sizePolicy)
        self.LogitMeanInput.setMaximum(999.000000000000000)
        self.LogitMeanInput.setSingleStep(0.010000000000000)
        self.LogitMeanInput.setValue(0.000000000000000)

        self.formLayout_4.setWidget(0, QFormLayout.ItemRole.FieldRole, self.LogitMeanInput)

        self.LogitStandardLabel = QLabel(FlowLossForm)
        self.LogitStandardLabel.setObjectName(u"LogitStandardLabel")

        self.formLayout_4.setWidget(1, QFormLayout.ItemRole.LabelRole, self.LogitStandardLabel)

        self.LogitStandardInput = DoubleSpinBox(FlowLossForm)
        self.LogitStandardInput.setObjectName(u"LogitStandardInput")
        self.LogitStandardInput.setEnabled(False)
        sizePolicy.setHeightForWidth(self.LogitStandardInput.sizePolicy().hasHeightForWidth())
        self.LogitStandardInput.setSizePolicy(sizePolicy)
        self.LogitStandardInput.setMaximum(999.000000000000000)
        self.LogitStandardInput.setSingleStep(0.010000000000000)
        self.LogitStandardInput.setValue(1.000000000000000)

        self.formLayout_4.setWidget(1, QFormLayout.ItemRole.FieldRole, self.LogitStandardInput)

        self.ModeScaleLabel = QLabel(FlowLossForm)
        self.ModeScaleLabel.setObjectName(u"ModeScaleLabel")

        self.formLayout_4.setWidget(2, QFormLayout.ItemRole.LabelRole, self.ModeScaleLabel)

        self.ModeScaleInput = DoubleSpinBox(FlowLossForm)
        self.ModeScaleInput.setObjectName(u"ModeScaleInput")
        self.ModeScaleInput.setEnabled(False)
        sizePolicy.setHeightForWidth(self.ModeScaleInput.sizePolicy().hasHeightForWidth())
        self.ModeScaleInput.setSizePolicy(sizePolicy)
        self.ModeScaleInput.setMaximum(999.000000000000000)
        self.ModeScaleInput.setSingleStep(0.010000000000000)
        self.ModeScaleInput.setValue(1.290000000000000)

        self.formLayout_4.setWidget(2, QFormLayout.ItemRole.FieldRole, self.ModeScaleInput)


        self.horizontalLayout_2.addLayout(self.formLayout_4)


        self.formLayout_5.setLayout(1, QFormLayout.ItemRole.SpanningRole, self.horizontalLayout_2)


        self.retranslateUi(FlowLossForm)

        QMetaObject.connectSlotsByName(FlowLossForm)
    # setupUi

    def retranslateUi(self, FlowLossForm):
        FlowLossForm.setWindowTitle(QCoreApplication.translate("FlowLossForm", u"Form", None))
        self.TimestepSamplingLabel.setText(QCoreApplication.translate("FlowLossForm", u"Timestep Sampling:", None))
        self.TimestepSamplingSelector.setItemText(0, QCoreApplication.translate("FlowLossForm", u"Sigma", None))
        self.TimestepSamplingSelector.setItemText(1, QCoreApplication.translate("FlowLossForm", u"Uniform", None))
        self.TimestepSamplingSelector.setItemText(2, QCoreApplication.translate("FlowLossForm", u"Sigmoid", None))
        self.TimestepSamplingSelector.setItemText(3, QCoreApplication.translate("FlowLossForm", u"Shift", None))
        self.TimestepSamplingSelector.setItemText(4, QCoreApplication.translate("FlowLossForm", u"Flux Shift", None))

        self.WeightingSchemeLabel.setText(QCoreApplication.translate("FlowLossForm", u"Weighting Scheme:", None))
        self.WeightingSchemeSelector.setItemText(0, QCoreApplication.translate("FlowLossForm", u"Sigma Sqrt", None))
        self.WeightingSchemeSelector.setItemText(1, QCoreApplication.translate("FlowLossForm", u"Logit Normal", None))
        self.WeightingSchemeSelector.setItemText(2, QCoreApplication.translate("FlowLossForm", u"Mode", None))
        self.WeightingSchemeSelector.setItemText(3, QCoreApplication.translate("FlowLossForm", u"Cosmap", None))
        self.WeightingSchemeSelector.setItemText(4, QCoreApplication.translate("FlowLossForm", u"Uniform", None))
        self.WeightingSchemeSelector.setItemText(5, QCoreApplication.translate("FlowLossForm", u"None", None))

        self.DiscreteFlowShiftLabel.setText(QCoreApplication.translate("FlowLossForm", u"Discrete Flow Shift:", None))
        self.SigmoidScaleLabel.setText(QCoreApplication.translate("FlowLossForm", u"Sigmoid Scale:", None))
        self.LogitMeanLabel.setText(QCoreApplication.translate("FlowLossForm", u"Logit Mean:", None))
        self.LogitStandardLabel.setText(QCoreApplication.translate("FlowLossForm", u"Logit Std:", None))
        self.ModeScaleLabel.setText(QCoreApplication.translate("FlowLossForm", u"Mode Scale:", None))
    # retranslateUi

