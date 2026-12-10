# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'DatasetSubUI.ui'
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
    QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QScrollArea, QSizePolicy, QTabWidget, QVBoxLayout,
    QWidget)

from Replacers.ComboBox import ComboBox
from Replacers.DoubleSpinBox import DoubleSpinBox
from Replacers.DragDropLineEdit import DragDropLineEdit
from Replacers.SpinBox import SpinBox
from Replacers.TabView import TabView

class Ui_DatasetSubForm(object):
    def setupUi(self, DatasetSubForm):
        if not DatasetSubForm.objectName():
            DatasetSubForm.setObjectName(u"DatasetSubForm")
        DatasetSubForm.resize(713, 222)
        self.verticalLayout = QVBoxLayout(DatasetSubForm)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.DatasetSubTabView = TabView(DatasetSubForm)
        self.DatasetSubTabView.setObjectName(u"DatasetSubTabView")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Maximum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.DatasetSubTabView.sizePolicy().hasHeightForWidth())
        self.DatasetSubTabView.setSizePolicy(sizePolicy)
        self.DatasetSubTabView.setTabShape(QTabWidget.TabShape.Rounded)
        self.DatasetSubGeneralTab = QWidget()
        self.DatasetSubGeneralTab.setObjectName(u"DatasetSubGeneralTab")
        self.formLayout = QFormLayout(self.DatasetSubGeneralTab)
        self.formLayout.setObjectName(u"formLayout")
        self.TrainFolderLabel = QLabel(self.DatasetSubGeneralTab)
        self.TrainFolderLabel.setObjectName(u"TrainFolderLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.TrainFolderLabel)

        self.TrainFolderLayout = QHBoxLayout()
        self.TrainFolderLayout.setObjectName(u"TrainFolderLayout")
        self.TrainFolderInput = DragDropLineEdit(self.DatasetSubGeneralTab)
        self.TrainFolderInput.setObjectName(u"TrainFolderInput")

        self.TrainFolderLayout.addWidget(self.TrainFolderInput)

        self.TrainFolderSelector = QPushButton(self.DatasetSubGeneralTab)
        self.TrainFolderSelector.setObjectName(u"TrainFolderSelector")

        self.TrainFolderLayout.addWidget(self.TrainFolderSelector)


        self.formLayout.setLayout(0, QFormLayout.ItemRole.FieldRole, self.TrainFolderLayout)

        self.BasicLayoutInputs1 = QHBoxLayout()
        self.BasicLayoutInputs1.setObjectName(u"BasicLayoutInputs1")
        self.NumRepeatsLayout = QFormLayout()
        self.NumRepeatsLayout.setObjectName(u"NumRepeatsLayout")
        self.NumRepeatsLabel = QLabel(self.DatasetSubGeneralTab)
        self.NumRepeatsLabel.setObjectName(u"NumRepeatsLabel")

        self.NumRepeatsLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.NumRepeatsLabel)

        self.NumRepeatsInput = SpinBox(self.DatasetSubGeneralTab)
        self.NumRepeatsInput.setObjectName(u"NumRepeatsInput")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.NumRepeatsInput.sizePolicy().hasHeightForWidth())
        self.NumRepeatsInput.setSizePolicy(sizePolicy1)
        self.NumRepeatsInput.setMinimum(1)

        self.NumRepeatsLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.NumRepeatsInput)


        self.BasicLayoutInputs1.addLayout(self.NumRepeatsLayout)

        self.KeepTokensLayout = QFormLayout()
        self.KeepTokensLayout.setObjectName(u"KeepTokensLayout")
        self.KeepTokensEnable = QCheckBox(self.DatasetSubGeneralTab)
        self.KeepTokensEnable.setObjectName(u"KeepTokensEnable")

        self.KeepTokensLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.KeepTokensEnable)

        self.KeepTokensInput = SpinBox(self.DatasetSubGeneralTab)
        self.KeepTokensInput.setObjectName(u"KeepTokensInput")
        self.KeepTokensInput.setEnabled(False)
        sizePolicy1.setHeightForWidth(self.KeepTokensInput.sizePolicy().hasHeightForWidth())
        self.KeepTokensInput.setSizePolicy(sizePolicy1)
        self.KeepTokensInput.setMinimum(1)

        self.KeepTokensLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.KeepTokensInput)


        self.BasicLayoutInputs1.addLayout(self.KeepTokensLayout)

        self.CaptionExtensionLayout = QFormLayout()
        self.CaptionExtensionLayout.setObjectName(u"CaptionExtensionLayout")
        self.CaptionExtensionLabel = QLabel(self.DatasetSubGeneralTab)
        self.CaptionExtensionLabel.setObjectName(u"CaptionExtensionLabel")

        self.CaptionExtensionLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.CaptionExtensionLabel)

        self.CaptionExtensionSelector = ComboBox(self.DatasetSubGeneralTab)
        self.CaptionExtensionSelector.addItem("")
        self.CaptionExtensionSelector.addItem("")
        self.CaptionExtensionSelector.setObjectName(u"CaptionExtensionSelector")
        sizePolicy1.setHeightForWidth(self.CaptionExtensionSelector.sizePolicy().hasHeightForWidth())
        self.CaptionExtensionSelector.setSizePolicy(sizePolicy1)

        self.CaptionExtensionLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.CaptionExtensionSelector)


        self.BasicLayoutInputs1.addLayout(self.CaptionExtensionLayout)

        self.BasicLayoutInputs1.setStretch(2, 1)

        self.formLayout.setLayout(1, QFormLayout.ItemRole.SpanningRole, self.BasicLayoutInputs1)

        self.BasicLayoutInputs2 = QHBoxLayout()
        self.BasicLayoutInputs2.setObjectName(u"BasicLayoutInputs2")
        self.CaptionPrefixLayout = QFormLayout()
        self.CaptionPrefixLayout.setObjectName(u"CaptionPrefixLayout")
        self.CaptionPrefixEnable = QCheckBox(self.DatasetSubGeneralTab)
        self.CaptionPrefixEnable.setObjectName(u"CaptionPrefixEnable")

        self.CaptionPrefixLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.CaptionPrefixEnable)

        self.CaptionPrefixInput = QLineEdit(self.DatasetSubGeneralTab)
        self.CaptionPrefixInput.setObjectName(u"CaptionPrefixInput")
        self.CaptionPrefixInput.setEnabled(False)
        sizePolicy1.setHeightForWidth(self.CaptionPrefixInput.sizePolicy().hasHeightForWidth())
        self.CaptionPrefixInput.setSizePolicy(sizePolicy1)

        self.CaptionPrefixLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.CaptionPrefixInput)


        self.BasicLayoutInputs2.addLayout(self.CaptionPrefixLayout)

        self.CaptionSuffixLayout = QFormLayout()
        self.CaptionSuffixLayout.setObjectName(u"CaptionSuffixLayout")
        self.CaptionSuffixEnable = QCheckBox(self.DatasetSubGeneralTab)
        self.CaptionSuffixEnable.setObjectName(u"CaptionSuffixEnable")

        self.CaptionSuffixLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.CaptionSuffixEnable)

        self.CaptionSuffixInput = QLineEdit(self.DatasetSubGeneralTab)
        self.CaptionSuffixInput.setObjectName(u"CaptionSuffixInput")
        self.CaptionSuffixInput.setEnabled(False)
        sizePolicy1.setHeightForWidth(self.CaptionSuffixInput.sizePolicy().hasHeightForWidth())
        self.CaptionSuffixInput.setSizePolicy(sizePolicy1)

        self.CaptionSuffixLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.CaptionSuffixInput)


        self.BasicLayoutInputs2.addLayout(self.CaptionSuffixLayout)


        self.formLayout.setLayout(2, QFormLayout.ItemRole.SpanningRole, self.BasicLayoutInputs2)

        self.BasicLayoutInputs3 = QHBoxLayout()
        self.BasicLayoutInputs3.setObjectName(u"BasicLayoutInputs3")
        self.ShuffleCaptionsEnable = QCheckBox(self.DatasetSubGeneralTab)
        self.ShuffleCaptionsEnable.setObjectName(u"ShuffleCaptionsEnable")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.ShuffleCaptionsEnable.sizePolicy().hasHeightForWidth())
        self.ShuffleCaptionsEnable.setSizePolicy(sizePolicy2)

        self.BasicLayoutInputs3.addWidget(self.ShuffleCaptionsEnable)

        self.WildcardEnable = QCheckBox(self.DatasetSubGeneralTab)
        self.WildcardEnable.setObjectName(u"WildcardEnable")
        sizePolicy2.setHeightForWidth(self.WildcardEnable.sizePolicy().hasHeightForWidth())
        self.WildcardEnable.setSizePolicy(sizePolicy2)

        self.BasicLayoutInputs3.addWidget(self.WildcardEnable)

        self.KeepTokensSeparatorEnable = QCheckBox(self.DatasetSubGeneralTab)
        self.KeepTokensSeparatorEnable.setObjectName(u"KeepTokensSeparatorEnable")

        self.BasicLayoutInputs3.addWidget(self.KeepTokensSeparatorEnable)

        self.KeepTokensSeparatorInput = QLineEdit(self.DatasetSubGeneralTab)
        self.KeepTokensSeparatorInput.setObjectName(u"KeepTokensSeparatorInput")
        self.KeepTokensSeparatorInput.setEnabled(False)

        self.BasicLayoutInputs3.addWidget(self.KeepTokensSeparatorInput)


        self.formLayout.setLayout(3, QFormLayout.ItemRole.SpanningRole, self.BasicLayoutInputs3)

        self.DatasetSubTabView.addTab(self.DatasetSubGeneralTab, "")
        self.DatasetSubAdvancedTab = QWidget()
        self.DatasetSubAdvancedTab.setObjectName(u"DatasetSubAdvancedTab")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Minimum)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.DatasetSubAdvancedTab.sizePolicy().hasHeightForWidth())
        self.DatasetSubAdvancedTab.setSizePolicy(sizePolicy3)
        self.gridLayout = QGridLayout(self.DatasetSubAdvancedTab)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout_2 = QGridLayout()
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.FlipAugmentEnable = QCheckBox(self.DatasetSubAdvancedTab)
        self.FlipAugmentEnable.setObjectName(u"FlipAugmentEnable")

        self.gridLayout_2.addWidget(self.FlipAugmentEnable, 0, 2, 1, 1)

        self.ColorAugmentEnable = QCheckBox(self.DatasetSubAdvancedTab)
        self.ColorAugmentEnable.setObjectName(u"ColorAugmentEnable")

        self.gridLayout_2.addWidget(self.ColorAugmentEnable, 0, 1, 1, 1)

        self.RandomCropEnable = QCheckBox(self.DatasetSubAdvancedTab)
        self.RandomCropEnable.setObjectName(u"RandomCropEnable")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.RandomCropEnable.sizePolicy().hasHeightForWidth())
        self.RandomCropEnable.setSizePolicy(sizePolicy4)

        self.gridLayout_2.addWidget(self.RandomCropEnable, 0, 0, 1, 1)

        self.RegulationImagesEnable = QCheckBox(self.DatasetSubAdvancedTab)
        self.RegulationImagesEnable.setObjectName(u"RegulationImagesEnable")

        self.gridLayout_2.addWidget(self.RegulationImagesEnable, 0, 3, 1, 1)

        self.formLayout_3 = QFormLayout()
        self.formLayout_3.setObjectName(u"formLayout_3")
        self.TokenWarmupStepLabel = QLabel(self.DatasetSubAdvancedTab)
        self.TokenWarmupStepLabel.setObjectName(u"TokenWarmupStepLabel")

        self.formLayout_3.setWidget(0, QFormLayout.ItemRole.LabelRole, self.TokenWarmupStepLabel)

        self.TokenWarmupStepInput = SpinBox(self.DatasetSubAdvancedTab)
        self.TokenWarmupStepInput.setObjectName(u"TokenWarmupStepInput")
        sizePolicy1.setHeightForWidth(self.TokenWarmupStepInput.sizePolicy().hasHeightForWidth())
        self.TokenWarmupStepInput.setSizePolicy(sizePolicy1)

        self.formLayout_3.setWidget(0, QFormLayout.ItemRole.FieldRole, self.TokenWarmupStepInput)


        self.gridLayout_2.addLayout(self.formLayout_3, 0, 4, 1, 1)


        self.gridLayout.addLayout(self.gridLayout_2, 0, 0, 1, 2)

        self.AdvancedLayoutInput3 = QFormLayout()
        self.AdvancedLayoutInput3.setObjectName(u"AdvancedLayoutInput3")
        self.CaptionDropoutEveryEnable = QCheckBox(self.DatasetSubAdvancedTab)
        self.CaptionDropoutEveryEnable.setObjectName(u"CaptionDropoutEveryEnable")

        self.AdvancedLayoutInput3.setWidget(0, QFormLayout.ItemRole.LabelRole, self.CaptionDropoutEveryEnable)

        self.CaptionDropoutEveryLayout = QHBoxLayout()
        self.CaptionDropoutEveryLayout.setObjectName(u"CaptionDropoutEveryLayout")
        self.CaptionDropoutEveryInput = SpinBox(self.DatasetSubAdvancedTab)
        self.CaptionDropoutEveryInput.setObjectName(u"CaptionDropoutEveryInput")
        self.CaptionDropoutEveryInput.setEnabled(False)
        sizePolicy1.setHeightForWidth(self.CaptionDropoutEveryInput.sizePolicy().hasHeightForWidth())
        self.CaptionDropoutEveryInput.setSizePolicy(sizePolicy1)
        self.CaptionDropoutEveryInput.setMinimum(1)

        self.CaptionDropoutEveryLayout.addWidget(self.CaptionDropoutEveryInput)

        self.CaptionDroputEveryEpochLabel = QLabel(self.DatasetSubAdvancedTab)
        self.CaptionDroputEveryEpochLabel.setObjectName(u"CaptionDroputEveryEpochLabel")
        self.CaptionDroputEveryEpochLabel.setEnabled(True)

        self.CaptionDropoutEveryLayout.addWidget(self.CaptionDroputEveryEpochLabel)


        self.AdvancedLayoutInput3.setLayout(0, QFormLayout.ItemRole.FieldRole, self.CaptionDropoutEveryLayout)

        self.ResizeInterpolationLabel = QLabel(self.DatasetSubAdvancedTab)
        self.ResizeInterpolationLabel.setObjectName(u"ResizeInterpolationLabel")

        self.AdvancedLayoutInput3.setWidget(1, QFormLayout.ItemRole.LabelRole, self.ResizeInterpolationLabel)

        self.ResizeInterpolationSelector = ComboBox(self.DatasetSubAdvancedTab)
        self.ResizeInterpolationSelector.addItem("")
        self.ResizeInterpolationSelector.addItem("")
        self.ResizeInterpolationSelector.addItem("")
        self.ResizeInterpolationSelector.addItem("")
        self.ResizeInterpolationSelector.addItem("")
        self.ResizeInterpolationSelector.addItem("")
        self.ResizeInterpolationSelector.addItem("")
        self.ResizeInterpolationSelector.setObjectName(u"ResizeInterpolationSelector")
        self.ResizeInterpolationSelector.setEnabled(True)
        sizePolicy1.setHeightForWidth(self.ResizeInterpolationSelector.sizePolicy().hasHeightForWidth())
        self.ResizeInterpolationSelector.setSizePolicy(sizePolicy1)

        self.AdvancedLayoutInput3.setWidget(1, QFormLayout.ItemRole.FieldRole, self.ResizeInterpolationSelector)


        self.gridLayout.addLayout(self.AdvancedLayoutInput3, 1, 1, 1, 1)

        self.AdvancedLayoutInputs2 = QFormLayout()
        self.AdvancedLayoutInputs2.setObjectName(u"AdvancedLayoutInputs2")
        self.CaptionDropoutRateEnable = QCheckBox(self.DatasetSubAdvancedTab)
        self.CaptionDropoutRateEnable.setObjectName(u"CaptionDropoutRateEnable")

        self.AdvancedLayoutInputs2.setWidget(0, QFormLayout.ItemRole.LabelRole, self.CaptionDropoutRateEnable)

        self.CaptionDropoutRateInput = DoubleSpinBox(self.DatasetSubAdvancedTab)
        self.CaptionDropoutRateInput.setObjectName(u"CaptionDropoutRateInput")
        self.CaptionDropoutRateInput.setEnabled(False)
        sizePolicy1.setHeightForWidth(self.CaptionDropoutRateInput.sizePolicy().hasHeightForWidth())
        self.CaptionDropoutRateInput.setSizePolicy(sizePolicy1)
        self.CaptionDropoutRateInput.setDecimals(4)
        self.CaptionDropoutRateInput.setMinimum(0.000100000000000)
        self.CaptionDropoutRateInput.setMaximum(1.000000000000000)
        self.CaptionDropoutRateInput.setSingleStep(0.100000000000000)

        self.AdvancedLayoutInputs2.setWidget(0, QFormLayout.ItemRole.FieldRole, self.CaptionDropoutRateInput)

        self.CaptionTagDropoutRateInput = DoubleSpinBox(self.DatasetSubAdvancedTab)
        self.CaptionTagDropoutRateInput.setObjectName(u"CaptionTagDropoutRateInput")
        self.CaptionTagDropoutRateInput.setEnabled(False)
        sizePolicy1.setHeightForWidth(self.CaptionTagDropoutRateInput.sizePolicy().hasHeightForWidth())
        self.CaptionTagDropoutRateInput.setSizePolicy(sizePolicy1)
        self.CaptionTagDropoutRateInput.setDecimals(4)
        self.CaptionTagDropoutRateInput.setMinimum(0.000100000000000)
        self.CaptionTagDropoutRateInput.setMaximum(1.000000000000000)
        self.CaptionTagDropoutRateInput.setSingleStep(0.100000000000000)

        self.AdvancedLayoutInputs2.setWidget(1, QFormLayout.ItemRole.FieldRole, self.CaptionTagDropoutRateInput)

        self.CaptionTagDropoutRateEnable = QCheckBox(self.DatasetSubAdvancedTab)
        self.CaptionTagDropoutRateEnable.setObjectName(u"CaptionTagDropoutRateEnable")

        self.AdvancedLayoutInputs2.setWidget(1, QFormLayout.ItemRole.LabelRole, self.CaptionTagDropoutRateEnable)


        self.gridLayout.addLayout(self.AdvancedLayoutInputs2, 1, 0, 1, 1)

        self.gridLayout.setRowStretch(0, 1)
        self.DatasetSubTabView.addTab(self.DatasetSubAdvancedTab, "")
        self.DatasetArgsTab = QWidget()
        self.DatasetArgsTab.setObjectName(u"DatasetArgsTab")
        self.verticalLayout_2 = QVBoxLayout(self.DatasetArgsTab)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.AddDatasetArgButton = QPushButton(self.DatasetArgsTab)
        self.AddDatasetArgButton.setObjectName(u"AddDatasetArgButton")

        self.horizontalLayout.addWidget(self.AddDatasetArgButton)

        self.ClearDatasetArgsButton = QPushButton(self.DatasetArgsTab)
        self.ClearDatasetArgsButton.setObjectName(u"ClearDatasetArgsButton")
        sizePolicy2.setHeightForWidth(self.ClearDatasetArgsButton.sizePolicy().hasHeightForWidth())
        self.ClearDatasetArgsButton.setSizePolicy(sizePolicy2)

        self.horizontalLayout.addWidget(self.ClearDatasetArgsButton)


        self.verticalLayout_2.addLayout(self.horizontalLayout)

        self.DatasetArgScrollArea = QScrollArea(self.DatasetArgsTab)
        self.DatasetArgScrollArea.setObjectName(u"DatasetArgScrollArea")
        self.DatasetArgScrollArea.setWidgetResizable(True)
        self.DatasetArgScrollAreaWidget = QWidget()
        self.DatasetArgScrollAreaWidget.setObjectName(u"DatasetArgScrollAreaWidget")
        self.DatasetArgScrollAreaWidget.setGeometry(QRect(0, 0, 679, 115))
        self.verticalLayout_3 = QVBoxLayout(self.DatasetArgScrollAreaWidget)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.DatasetArgScrollArea.setWidget(self.DatasetArgScrollAreaWidget)

        self.verticalLayout_2.addWidget(self.DatasetArgScrollArea)

        self.DatasetSubTabView.addTab(self.DatasetArgsTab, "")

        self.verticalLayout.addWidget(self.DatasetSubTabView)


        self.retranslateUi(DatasetSubForm)

        self.DatasetSubTabView.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(DatasetSubForm)
    # setupUi

    def retranslateUi(self, DatasetSubForm):
        DatasetSubForm.setWindowTitle(QCoreApplication.translate("DatasetSubForm", u"Form", None))
        self.TrainFolderLabel.setText(QCoreApplication.translate("DatasetSubForm", u"Dataset Folder:", None))
        self.TrainFolderSelector.setText("")
        self.NumRepeatsLabel.setText(QCoreApplication.translate("DatasetSubForm", u"Number of Repeats:", None))
        self.KeepTokensEnable.setText(QCoreApplication.translate("DatasetSubForm", u"Keep Tokens:", None))
        self.CaptionExtensionLabel.setText(QCoreApplication.translate("DatasetSubForm", u"Caption Extension:", None))
        self.CaptionExtensionSelector.setItemText(0, QCoreApplication.translate("DatasetSubForm", u".txt", None))
        self.CaptionExtensionSelector.setItemText(1, QCoreApplication.translate("DatasetSubForm", u".caption", None))

        self.CaptionPrefixEnable.setText(QCoreApplication.translate("DatasetSubForm", u"Caption Prefix:", None))
        self.CaptionSuffixEnable.setText(QCoreApplication.translate("DatasetSubForm", u"Caption Suffix:", None))
        self.ShuffleCaptionsEnable.setText(QCoreApplication.translate("DatasetSubForm", u"Shuffle Captions", None))
        self.WildcardEnable.setText(QCoreApplication.translate("DatasetSubForm", u"Enable Wildcard", None))
        self.KeepTokensSeparatorEnable.setText(QCoreApplication.translate("DatasetSubForm", u"Keep Tokens Separator:", None))
        self.DatasetSubTabView.setTabText(self.DatasetSubTabView.indexOf(self.DatasetSubGeneralTab), QCoreApplication.translate("DatasetSubForm", u"Basic", None))
        self.FlipAugmentEnable.setText(QCoreApplication.translate("DatasetSubForm", u"Flip Augment", None))
        self.ColorAugmentEnable.setText(QCoreApplication.translate("DatasetSubForm", u"Color Augment", None))
        self.RandomCropEnable.setText(QCoreApplication.translate("DatasetSubForm", u"Random Crop", None))
        self.RegulationImagesEnable.setText(QCoreApplication.translate("DatasetSubForm", u"Regulation Images", None))
        self.TokenWarmupStepLabel.setText(QCoreApplication.translate("DatasetSubForm", u"Token Warmup Step:", None))
        self.CaptionDropoutEveryEnable.setText(QCoreApplication.translate("DatasetSubForm", u"Caption Dropout Every", None))
        self.CaptionDroputEveryEpochLabel.setText(QCoreApplication.translate("DatasetSubForm", u"Epoch(s)", None))
        self.ResizeInterpolationLabel.setText(QCoreApplication.translate("DatasetSubForm", u"Resize Interpolation:", None))
        self.ResizeInterpolationSelector.setItemText(0, QCoreApplication.translate("DatasetSubForm", u"Area", None))
        self.ResizeInterpolationSelector.setItemText(1, QCoreApplication.translate("DatasetSubForm", u"Lanczos", None))
        self.ResizeInterpolationSelector.setItemText(2, QCoreApplication.translate("DatasetSubForm", u"Nearest", None))
        self.ResizeInterpolationSelector.setItemText(3, QCoreApplication.translate("DatasetSubForm", u"Bilinear", None))
        self.ResizeInterpolationSelector.setItemText(4, QCoreApplication.translate("DatasetSubForm", u"Linear", None))
        self.ResizeInterpolationSelector.setItemText(5, QCoreApplication.translate("DatasetSubForm", u"Bicubic", None))
        self.ResizeInterpolationSelector.setItemText(6, QCoreApplication.translate("DatasetSubForm", u"Cubic", None))

        self.CaptionDropoutRateEnable.setText(QCoreApplication.translate("DatasetSubForm", u"Caption Dropout Rate:", None))
        self.CaptionTagDropoutRateEnable.setText(QCoreApplication.translate("DatasetSubForm", u"Caption Tag Dropout Rate:", None))
        self.DatasetSubTabView.setTabText(self.DatasetSubTabView.indexOf(self.DatasetSubAdvancedTab), QCoreApplication.translate("DatasetSubForm", u"Advanced", None))
        self.AddDatasetArgButton.setText(QCoreApplication.translate("DatasetSubForm", u"Add Dataset Arg", None))
        self.ClearDatasetArgsButton.setText("")
        self.DatasetSubTabView.setTabText(self.DatasetSubTabView.indexOf(self.DatasetArgsTab), QCoreApplication.translate("DatasetSubForm", u"User Args", None))
    # retranslateUi

