# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'OutputUI.ui'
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QFormLayout, QGridLayout,
    QGroupBox, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QWidget)

from Replacers.ComboBox import ComboBox
from Replacers.DragDropLineEdit import DragDropLineEdit
from Replacers.SpinBox import SpinBox

class Ui_OutputForm(object):
    def setupUi(self, OutputForm):
        if not OutputForm.objectName():
            OutputForm.setObjectName(u"OutputForm")
        OutputForm.resize(680, 488)
        self.gridLayout = QGridLayout(OutputForm)
        self.gridLayout.setObjectName(u"gridLayout")
        self.SavingGroupBox = QGroupBox(OutputForm)
        self.SavingGroupBox.setObjectName(u"SavingGroupBox")
        self.formLayout = QFormLayout(self.SavingGroupBox)
        self.formLayout.setObjectName(u"formLayout")
        self.ModelOutputPathLabel = QLabel(self.SavingGroupBox)
        self.ModelOutputPathLabel.setObjectName(u"ModelOutputPathLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.ModelOutputPathLabel)

        self.ModelOutputPathLayout = QHBoxLayout()
        self.ModelOutputPathLayout.setObjectName(u"ModelOutputPathLayout")
        self.ModelOutputPathInput = DragDropLineEdit(self.SavingGroupBox)
        self.ModelOutputPathInput.setObjectName(u"ModelOutputPathInput")

        self.ModelOutputPathLayout.addWidget(self.ModelOutputPathInput)

        self.ModelOutputPathSelector = QPushButton(self.SavingGroupBox)
        self.ModelOutputPathSelector.setObjectName(u"ModelOutputPathSelector")

        self.ModelOutputPathLayout.addWidget(self.ModelOutputPathSelector)


        self.formLayout.setLayout(0, QFormLayout.ItemRole.FieldRole, self.ModelOutputPathLayout)

        self.OutputBaseNameLabel = QLabel(self.SavingGroupBox)
        self.OutputBaseNameLabel.setObjectName(u"OutputBaseNameLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.OutputBaseNameLabel)

        self.OutputBaseNameInput = QLineEdit(self.SavingGroupBox)
        self.OutputBaseNameInput.setObjectName(u"OutputBaseNameInput")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.OutputBaseNameInput)

        self.SavingGroupBoxLayout1 = QGridLayout()
        self.SavingGroupBoxLayout1.setObjectName(u"SavingGroupBoxLayout1")
        self.SaveEachLayout = QHBoxLayout()
        self.SaveEachLayout.setObjectName(u"SaveEachLayout")
        self.SaveEachLabel = QLabel(self.SavingGroupBox)
        self.SaveEachLabel.setObjectName(u"SaveEachLabel")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.SaveEachLabel.sizePolicy().hasHeightForWidth())
        self.SaveEachLabel.setSizePolicy(sizePolicy)

        self.SaveEachLayout.addWidget(self.SaveEachLabel)

        self.SaveEachInput = SpinBox(self.SavingGroupBox)
        self.SaveEachInput.setObjectName(u"SaveEachInput")
        self.SaveEachInput.setMinimum(1)
        self.SaveEachInput.setMaximum(999999999)

        self.SaveEachLayout.addWidget(self.SaveEachInput)

        self.SaveEachSelector = ComboBox(self.SavingGroupBox)
        self.SaveEachSelector.addItem("")
        self.SaveEachSelector.addItem("")
        self.SaveEachSelector.setObjectName(u"SaveEachSelector")

        self.SaveEachLayout.addWidget(self.SaveEachSelector)


        self.SavingGroupBoxLayout1.addLayout(self.SaveEachLayout, 0, 0, 1, 1)

        self.SaveStateLayout = QFormLayout()
        self.SaveStateLayout.setObjectName(u"SaveStateLayout")
        self.SaveStateLabel = QLabel(self.SavingGroupBox)
        self.SaveStateLabel.setObjectName(u"SaveStateLabel")
        sizePolicy.setHeightForWidth(self.SaveStateLabel.sizePolicy().hasHeightForWidth())
        self.SaveStateLabel.setSizePolicy(sizePolicy)

        self.SaveStateLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.SaveStateLabel)

        self.SaveStateSelector = ComboBox(self.SavingGroupBox)
        self.SaveStateSelector.addItem("")
        self.SaveStateSelector.addItem("")
        self.SaveStateSelector.addItem("")
        self.SaveStateSelector.setObjectName(u"SaveStateSelector")

        self.SaveStateLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.SaveStateSelector)


        self.SavingGroupBoxLayout1.addLayout(self.SaveStateLayout, 0, 1, 1, 1)


        self.formLayout.setLayout(2, QFormLayout.ItemRole.SpanningRole, self.SavingGroupBoxLayout1)


        self.gridLayout.addWidget(self.SavingGroupBox, 0, 0, 1, 1)

        self.ValidationGroupBox = QGroupBox(OutputForm)
        self.ValidationGroupBox.setObjectName(u"ValidationGroupBox")
        self.ValidationGroupBox.setCheckable(True)
        self.ValidationGroupBox.setChecked(False)
        self.gridLayout_2 = QGridLayout(self.ValidationGroupBox)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.ValidationSeedLayout = QFormLayout()
        self.ValidationSeedLayout.setObjectName(u"ValidationSeedLayout")
        self.ValidationSeedLabel = QLabel(self.ValidationGroupBox)
        self.ValidationSeedLabel.setObjectName(u"ValidationSeedLabel")

        self.ValidationSeedLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.ValidationSeedLabel)

        self.ValidationSeedInput = SpinBox(self.ValidationGroupBox)
        self.ValidationSeedInput.setObjectName(u"ValidationSeedInput")
        self.ValidationSeedInput.setMaximum(9999)

        self.ValidationSeedLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.ValidationSeedInput)


        self.gridLayout_2.addLayout(self.ValidationSeedLayout, 0, 2, 1, 1)

        self.ValidateEveryLayout = QHBoxLayout()
        self.ValidateEveryLayout.setObjectName(u"ValidateEveryLayout")
        self.ValidateEveryLabel = QLabel(self.ValidationGroupBox)
        self.ValidateEveryLabel.setObjectName(u"ValidateEveryLabel")

        self.ValidateEveryLayout.addWidget(self.ValidateEveryLabel)

        self.ValidateEveryInput = SpinBox(self.ValidationGroupBox)
        self.ValidateEveryInput.setObjectName(u"ValidateEveryInput")
        self.ValidateEveryInput.setMinimum(1)
        self.ValidateEveryInput.setMaximum(999)
        self.ValidateEveryInput.setValue(1)

        self.ValidateEveryLayout.addWidget(self.ValidateEveryInput)

        self.ValidateEverySelector = ComboBox(self.ValidationGroupBox)
        self.ValidateEverySelector.addItem("")
        self.ValidateEverySelector.addItem("")
        self.ValidateEverySelector.setObjectName(u"ValidateEverySelector")

        self.ValidateEveryLayout.addWidget(self.ValidateEverySelector)


        self.gridLayout_2.addLayout(self.ValidateEveryLayout, 0, 0, 1, 1)

        self.ValidationStepsLayout = QFormLayout()
        self.ValidationStepsLayout.setObjectName(u"ValidationStepsLayout")
        self.ValidationStepsLabel = QLabel(self.ValidationGroupBox)
        self.ValidationStepsLabel.setObjectName(u"ValidationStepsLabel")

        self.ValidationStepsLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.ValidationStepsLabel)

        self.ValidationStepsInput = SpinBox(self.ValidationGroupBox)
        self.ValidationStepsInput.setObjectName(u"ValidationStepsInput")
        self.ValidationStepsInput.setMaximum(999)

        self.ValidationStepsLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.ValidationStepsInput)


        self.gridLayout_2.addLayout(self.ValidationStepsLayout, 0, 1, 1, 1)


        self.gridLayout.addWidget(self.ValidationGroupBox, 2, 0, 1, 1)

        self.SampleGroupBox = QGroupBox(OutputForm)
        self.SampleGroupBox.setObjectName(u"SampleGroupBox")
        self.SampleGroupBox.setCheckable(True)
        self.SampleGroupBox.setChecked(False)
        self.formLayout_3 = QFormLayout(self.SampleGroupBox)
        self.formLayout_3.setObjectName(u"formLayout_3")
        self.SamplePromptFileLabel = QLabel(self.SampleGroupBox)
        self.SamplePromptFileLabel.setObjectName(u"SamplePromptFileLabel")

        self.formLayout_3.setWidget(0, QFormLayout.ItemRole.LabelRole, self.SamplePromptFileLabel)

        self.SamplePromptFileLayout = QHBoxLayout()
        self.SamplePromptFileLayout.setObjectName(u"SamplePromptFileLayout")
        self.SamplePromptFileInput = DragDropLineEdit(self.SampleGroupBox)
        self.SamplePromptFileInput.setObjectName(u"SamplePromptFileInput")

        self.SamplePromptFileLayout.addWidget(self.SamplePromptFileInput)

        self.SamplePromptFileSelector = QPushButton(self.SampleGroupBox)
        self.SamplePromptFileSelector.setObjectName(u"SamplePromptFileSelector")

        self.SamplePromptFileLayout.addWidget(self.SamplePromptFileSelector)


        self.formLayout_3.setLayout(0, QFormLayout.ItemRole.FieldRole, self.SamplePromptFileLayout)

        self.SampleLayout1 = QGridLayout()
        self.SampleLayout1.setObjectName(u"SampleLayout1")
        self.SamplerLayout = QFormLayout()
        self.SamplerLayout.setObjectName(u"SamplerLayout")
        self.SamplerLabel = QLabel(self.SampleGroupBox)
        self.SamplerLabel.setObjectName(u"SamplerLabel")

        self.SamplerLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.SamplerLabel)

        self.SamplerSelector = ComboBox(self.SampleGroupBox)
        self.SamplerSelector.addItem("")
        self.SamplerSelector.addItem("")
        self.SamplerSelector.addItem("")
        self.SamplerSelector.addItem("")
        self.SamplerSelector.addItem("")
        self.SamplerSelector.addItem("")
        self.SamplerSelector.addItem("")
        self.SamplerSelector.addItem("")
        self.SamplerSelector.addItem("")
        self.SamplerSelector.addItem("")
        self.SamplerSelector.addItem("")
        self.SamplerSelector.addItem("")
        self.SamplerSelector.addItem("")
        self.SamplerSelector.addItem("")
        self.SamplerSelector.addItem("")
        self.SamplerSelector.addItem("")
        self.SamplerSelector.setObjectName(u"SamplerSelector")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.SamplerSelector.sizePolicy().hasHeightForWidth())
        self.SamplerSelector.setSizePolicy(sizePolicy1)

        self.SamplerLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.SamplerSelector)


        self.SampleLayout1.addLayout(self.SamplerLayout, 0, 0, 1, 1)

        self.SampleEveryLayout = QHBoxLayout()
        self.SampleEveryLayout.setObjectName(u"SampleEveryLayout")
        self.SampleEveryLabel = QLabel(self.SampleGroupBox)
        self.SampleEveryLabel.setObjectName(u"SampleEveryLabel")
        sizePolicy.setHeightForWidth(self.SampleEveryLabel.sizePolicy().hasHeightForWidth())
        self.SampleEveryLabel.setSizePolicy(sizePolicy)

        self.SampleEveryLayout.addWidget(self.SampleEveryLabel)

        self.SampleEveryInput = SpinBox(self.SampleGroupBox)
        self.SampleEveryInput.setObjectName(u"SampleEveryInput")
        sizePolicy1.setHeightForWidth(self.SampleEveryInput.sizePolicy().hasHeightForWidth())
        self.SampleEveryInput.setSizePolicy(sizePolicy1)
        self.SampleEveryInput.setMinimum(1)
        self.SampleEveryInput.setMaximum(999999999)

        self.SampleEveryLayout.addWidget(self.SampleEveryInput)

        self.SampleEverySelector = ComboBox(self.SampleGroupBox)
        self.SampleEverySelector.addItem("")
        self.SampleEverySelector.addItem("")
        self.SampleEverySelector.setObjectName(u"SampleEverySelector")
        sizePolicy1.setHeightForWidth(self.SampleEverySelector.sizePolicy().hasHeightForWidth())
        self.SampleEverySelector.setSizePolicy(sizePolicy1)

        self.SampleEveryLayout.addWidget(self.SampleEverySelector)


        self.SampleLayout1.addLayout(self.SampleEveryLayout, 0, 2, 1, 1)

        self.SampleFirstStepEnable = QCheckBox(self.SampleGroupBox)
        self.SampleFirstStepEnable.setObjectName(u"SampleFirstStepEnable")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.SampleFirstStepEnable.sizePolicy().hasHeightForWidth())
        self.SampleFirstStepEnable.setSizePolicy(sizePolicy2)

        self.SampleLayout1.addWidget(self.SampleFirstStepEnable, 0, 1, 1, 1)

        self.SampleLayout1.setColumnStretch(2, 1)

        self.formLayout_3.setLayout(1, QFormLayout.ItemRole.SpanningRole, self.SampleLayout1)


        self.gridLayout.addWidget(self.SampleGroupBox, 1, 0, 1, 1)

        self.LoggingGroupBox = QGroupBox(OutputForm)
        self.LoggingGroupBox.setObjectName(u"LoggingGroupBox")
        self.LoggingGroupBox.setEnabled(True)
        self.LoggingGroupBox.setCheckable(True)
        self.LoggingGroupBox.setChecked(False)
        self.formLayout_8 = QFormLayout(self.LoggingGroupBox)
        self.formLayout_8.setObjectName(u"formLayout_8")
        self.LoggingOutputFolderLabel = QLabel(self.LoggingGroupBox)
        self.LoggingOutputFolderLabel.setObjectName(u"LoggingOutputFolderLabel")

        self.formLayout_8.setWidget(0, QFormLayout.ItemRole.LabelRole, self.LoggingOutputFolderLabel)

        self.LoggingOutputFolderLayout = QHBoxLayout()
        self.LoggingOutputFolderLayout.setObjectName(u"LoggingOutputFolderLayout")
        self.LoggingOutputFolderInput = DragDropLineEdit(self.LoggingGroupBox)
        self.LoggingOutputFolderInput.setObjectName(u"LoggingOutputFolderInput")

        self.LoggingOutputFolderLayout.addWidget(self.LoggingOutputFolderInput)

        self.LoggingOutputFolderSelector = QPushButton(self.LoggingGroupBox)
        self.LoggingOutputFolderSelector.setObjectName(u"LoggingOutputFolderSelector")

        self.LoggingOutputFolderLayout.addWidget(self.LoggingOutputFolderSelector)


        self.formLayout_8.setLayout(0, QFormLayout.ItemRole.FieldRole, self.LoggingOutputFolderLayout)

        self.LogInputLayout = QGridLayout()
        self.LogInputLayout.setObjectName(u"LogInputLayout")
        self.LogNamePrefixLayout = QFormLayout()
        self.LogNamePrefixLayout.setObjectName(u"LogNamePrefixLayout")
        self.LogNamePrefixLabel = QLabel(self.LoggingGroupBox)
        self.LogNamePrefixLabel.setObjectName(u"LogNamePrefixLabel")

        self.LogNamePrefixLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.LogNamePrefixLabel)

        self.LogNamePrefixInput = QLineEdit(self.LoggingGroupBox)
        self.LogNamePrefixInput.setObjectName(u"LogNamePrefixInput")
        sizePolicy1.setHeightForWidth(self.LogNamePrefixInput.sizePolicy().hasHeightForWidth())
        self.LogNamePrefixInput.setSizePolicy(sizePolicy1)

        self.LogNamePrefixLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.LogNamePrefixInput)


        self.LogInputLayout.addLayout(self.LogNamePrefixLayout, 0, 0, 1, 1)

        self.LogToolLayout = QFormLayout()
        self.LogToolLayout.setObjectName(u"LogToolLayout")
        self.LogToolLabel = QLabel(self.LoggingGroupBox)
        self.LogToolLabel.setObjectName(u"LogToolLabel")

        self.LogToolLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.LogToolLabel)

        self.LogToolSelector = ComboBox(self.LoggingGroupBox)
        self.LogToolSelector.addItem("")
        self.LogToolSelector.addItem("")
        self.LogToolSelector.addItem("")
        self.LogToolSelector.setObjectName(u"LogToolSelector")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.LogToolSelector.sizePolicy().hasHeightForWidth())
        self.LogToolSelector.setSizePolicy(sizePolicy3)

        self.LogToolLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.LogToolSelector)


        self.LogInputLayout.addLayout(self.LogToolLayout, 0, 1, 1, 1)


        self.formLayout_8.setLayout(1, QFormLayout.ItemRole.SpanningRole, self.LogInputLayout)

        self.WandbLayout = QGridLayout()
        self.WandbLayout.setObjectName(u"WandbLayout")
        self.WandbAPIKeyLayout = QFormLayout()
        self.WandbAPIKeyLayout.setObjectName(u"WandbAPIKeyLayout")
        self.WandbAPIKeyInput = QLineEdit(self.LoggingGroupBox)
        self.WandbAPIKeyInput.setObjectName(u"WandbAPIKeyInput")
        self.WandbAPIKeyInput.setEnabled(False)

        self.WandbAPIKeyLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.WandbAPIKeyInput)

        self.label = QLabel(self.LoggingGroupBox)
        self.label.setObjectName(u"label")

        self.WandbAPIKeyLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label)


        self.WandbLayout.addLayout(self.WandbAPIKeyLayout, 0, 1, 1, 1)

        self.WandbRunNameLayout = QFormLayout()
        self.WandbRunNameLayout.setObjectName(u"WandbRunNameLayout")
        self.WandbRunNameInput = QLineEdit(self.LoggingGroupBox)
        self.WandbRunNameInput.setObjectName(u"WandbRunNameInput")
        self.WandbRunNameInput.setEnabled(False)
        sizePolicy2.setHeightForWidth(self.WandbRunNameInput.sizePolicy().hasHeightForWidth())
        self.WandbRunNameInput.setSizePolicy(sizePolicy2)

        self.WandbRunNameLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.WandbRunNameInput)

        self.WandbRunNameLabel = QLabel(self.LoggingGroupBox)
        self.WandbRunNameLabel.setObjectName(u"WandbRunNameLabel")

        self.WandbRunNameLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.WandbRunNameLabel)


        self.WandbLayout.addLayout(self.WandbRunNameLayout, 0, 0, 1, 1)


        self.formLayout_8.setLayout(2, QFormLayout.ItemRole.SpanningRole, self.WandbLayout)


        self.gridLayout.addWidget(self.LoggingGroupBox, 3, 0, 1, 1)


        self.retranslateUi(OutputForm)

        QMetaObject.connectSlotsByName(OutputForm)
    # setupUi

    def retranslateUi(self, OutputForm):
        OutputForm.setWindowTitle(QCoreApplication.translate("OutputForm", u"Form", None))
        self.SavingGroupBox.setTitle(QCoreApplication.translate("OutputForm", u"Saving", None))
        self.ModelOutputPathLabel.setText(QCoreApplication.translate("OutputForm", u"Model Output Path:", None))
        self.ModelOutputPathSelector.setText("")
        self.OutputBaseNameLabel.setText(QCoreApplication.translate("OutputForm", u"Output Base Name:", None))
        self.SaveEachLabel.setText(QCoreApplication.translate("OutputForm", u"Save each", None))
        self.SaveEachSelector.setItemText(0, QCoreApplication.translate("OutputForm", u"Epoch(s)", None))
        self.SaveEachSelector.setItemText(1, QCoreApplication.translate("OutputForm", u"Step(s)", None))

        self.SaveStateLabel.setText(QCoreApplication.translate("OutputForm", u"Save State:", None))
        self.SaveStateSelector.setItemText(0, QCoreApplication.translate("OutputForm", u"None", None))
        self.SaveStateSelector.setItemText(1, QCoreApplication.translate("OutputForm", u"Yes", None))
        self.SaveStateSelector.setItemText(2, QCoreApplication.translate("OutputForm", u"Yes W/ Train End", None))

        self.ValidationGroupBox.setTitle(QCoreApplication.translate("OutputForm", u"Validation", None))
        self.ValidationSeedLabel.setText(QCoreApplication.translate("OutputForm", u"Validation Seed:", None))
        self.ValidateEveryLabel.setText(QCoreApplication.translate("OutputForm", u"Validate Every", None))
        self.ValidateEverySelector.setItemText(0, QCoreApplication.translate("OutputForm", u"Epoch(s)", None))
        self.ValidateEverySelector.setItemText(1, QCoreApplication.translate("OutputForm", u"Step(s)", None))

        self.ValidationStepsLabel.setText(QCoreApplication.translate("OutputForm", u"Validation Steps:", None))
        self.SampleGroupBox.setTitle(QCoreApplication.translate("OutputForm", u"Sample", None))
        self.SamplePromptFileLabel.setText(QCoreApplication.translate("OutputForm", u"Sample prompt File:", None))
        self.SamplePromptFileSelector.setText("")
        self.SamplerLabel.setText(QCoreApplication.translate("OutputForm", u"Sampler:", None))
        self.SamplerSelector.setItemText(0, QCoreApplication.translate("OutputForm", u"DDIM", None))
        self.SamplerSelector.setItemText(1, QCoreApplication.translate("OutputForm", u"PNDM", None))
        self.SamplerSelector.setItemText(2, QCoreApplication.translate("OutputForm", u"LMS", None))
        self.SamplerSelector.setItemText(3, QCoreApplication.translate("OutputForm", u"Euler", None))
        self.SamplerSelector.setItemText(4, QCoreApplication.translate("OutputForm", u"Euler a", None))
        self.SamplerSelector.setItemText(5, QCoreApplication.translate("OutputForm", u"Heun", None))
        self.SamplerSelector.setItemText(6, QCoreApplication.translate("OutputForm", u"DPM 2", None))
        self.SamplerSelector.setItemText(7, QCoreApplication.translate("OutputForm", u"DPM 2 a", None))
        self.SamplerSelector.setItemText(8, QCoreApplication.translate("OutputForm", u"DPMSolver", None))
        self.SamplerSelector.setItemText(9, QCoreApplication.translate("OutputForm", u"DPMSolver++", None))
        self.SamplerSelector.setItemText(10, QCoreApplication.translate("OutputForm", u"DPMSingle", None))
        self.SamplerSelector.setItemText(11, QCoreApplication.translate("OutputForm", u"K LMS", None))
        self.SamplerSelector.setItemText(12, QCoreApplication.translate("OutputForm", u"K Euler", None))
        self.SamplerSelector.setItemText(13, QCoreApplication.translate("OutputForm", u"K Euler a", None))
        self.SamplerSelector.setItemText(14, QCoreApplication.translate("OutputForm", u"K DPM 2", None))
        self.SamplerSelector.setItemText(15, QCoreApplication.translate("OutputForm", u"K DPM 2 a", None))

        self.SampleEveryLabel.setText(QCoreApplication.translate("OutputForm", u"Sample Every", None))
        self.SampleEverySelector.setItemText(0, QCoreApplication.translate("OutputForm", u"Epoch(s)", None))
        self.SampleEverySelector.setItemText(1, QCoreApplication.translate("OutputForm", u"Step(s)", None))

        self.SampleFirstStepEnable.setText(QCoreApplication.translate("OutputForm", u"Sample First Step", None))
        self.LoggingGroupBox.setTitle(QCoreApplication.translate("OutputForm", u"Logging", None))
        self.LoggingOutputFolderLabel.setText(QCoreApplication.translate("OutputForm", u"Logging Output Folder:", None))
        self.LoggingOutputFolderSelector.setText("")
        self.LogNamePrefixLabel.setText(QCoreApplication.translate("OutputForm", u"Log Name Prefix:", None))
        self.LogToolLabel.setText(QCoreApplication.translate("OutputForm", u"Log Tool:", None))
        self.LogToolSelector.setItemText(0, QCoreApplication.translate("OutputForm", u"Tensorboard", None))
        self.LogToolSelector.setItemText(1, QCoreApplication.translate("OutputForm", u"Wandb", None))
        self.LogToolSelector.setItemText(2, QCoreApplication.translate("OutputForm", u"Both", None))

        self.label.setText(QCoreApplication.translate("OutputForm", u"Wandb Api Key:", None))
        self.WandbRunNameLabel.setText(QCoreApplication.translate("OutputForm", u"Wandb Run Name:", None))
    # retranslateUi

