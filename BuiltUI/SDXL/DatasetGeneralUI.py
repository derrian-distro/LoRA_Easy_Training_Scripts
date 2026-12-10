# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'DatasetGeneralUI.ui'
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
    QHBoxLayout, QLabel, QLayout, QLineEdit,
    QPushButton, QScrollArea, QSizePolicy, QSplitter,
    QTabWidget, QVBoxLayout, QWidget)

from Replacers.SpinBox import SpinBox

class Ui_DatasetForm(object):
    def setupUi(self, DatasetForm):
        if not DatasetForm.objectName():
            DatasetForm.setObjectName(u"DatasetForm")
        DatasetForm.resize(689, 659)
        self.verticalLayout_5 = QVBoxLayout(DatasetForm)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(0, -1, 0, -1)
        self.DatasetGeneralSplitter = QSplitter(DatasetForm)
        self.DatasetGeneralSplitter.setObjectName(u"DatasetGeneralSplitter")
        self.DatasetGeneralSplitter.setOrientation(Qt.Orientation.Vertical)
        self.verticalLayoutWidget = QWidget(self.DatasetGeneralSplitter)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.DatasetGeneralTopLayout = QFormLayout(self.verticalLayoutWidget)
        self.DatasetGeneralTopLayout.setObjectName(u"DatasetGeneralTopLayout")
        self.DatasetGeneralTopLayout.setSizeConstraint(QLayout.SizeConstraint.SetDefaultConstraint)
        self.DatasetGeneralTopLayout.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.AllNonFixedFieldsGrow)
        self.DatasetGeneralTopLayout.setContentsMargins(0, 0, 0, 3)
        self.DatasetGeneralLayout1 = QGridLayout()
        self.DatasetGeneralLayout1.setObjectName(u"DatasetGeneralLayout1")
        self.MinimumImageResolutionLayout = QFormLayout()
        self.MinimumImageResolutionLayout.setObjectName(u"MinimumImageResolutionLayout")
        self.MinimumImageResolutionEnable = QCheckBox(self.verticalLayoutWidget)
        self.MinimumImageResolutionEnable.setObjectName(u"MinimumImageResolutionEnable")

        self.MinimumImageResolutionLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.MinimumImageResolutionEnable)

        self.WidthHeightResolutionLayout = QHBoxLayout()
        self.WidthHeightResolutionLayout.setObjectName(u"WidthHeightResolutionLayout")
        self.WidthResolutionLayout = QFormLayout()
        self.WidthResolutionLayout.setObjectName(u"WidthResolutionLayout")
        self.WidthResolutionLabel = QLabel(self.verticalLayoutWidget)
        self.WidthResolutionLabel.setObjectName(u"WidthResolutionLabel")
        self.WidthResolutionLabel.setEnabled(False)

        self.WidthResolutionLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.WidthResolutionLabel)

        self.WidthResolutionInput = SpinBox(self.verticalLayoutWidget)
        self.WidthResolutionInput.setObjectName(u"WidthResolutionInput")
        self.WidthResolutionInput.setEnabled(False)
        self.WidthResolutionInput.setMaximum(99999)
        self.WidthResolutionInput.setValue(1024)

        self.WidthResolutionLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.WidthResolutionInput)


        self.WidthHeightResolutionLayout.addLayout(self.WidthResolutionLayout)

        self.HeightResolutionLayout = QFormLayout()
        self.HeightResolutionLayout.setObjectName(u"HeightResolutionLayout")
        self.HeightResolutionLabel = QLabel(self.verticalLayoutWidget)
        self.HeightResolutionLabel.setObjectName(u"HeightResolutionLabel")
        self.HeightResolutionLabel.setEnabled(False)

        self.HeightResolutionLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.HeightResolutionLabel)

        self.HeightResolutionInput = SpinBox(self.verticalLayoutWidget)
        self.HeightResolutionInput.setObjectName(u"HeightResolutionInput")
        self.HeightResolutionInput.setEnabled(False)
        self.HeightResolutionInput.setMaximum(99999)
        self.HeightResolutionInput.setValue(1024)

        self.HeightResolutionLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.HeightResolutionInput)


        self.WidthHeightResolutionLayout.addLayout(self.HeightResolutionLayout)


        self.MinimumImageResolutionLayout.setLayout(0, QFormLayout.ItemRole.FieldRole, self.WidthHeightResolutionLayout)


        self.DatasetGeneralLayout1.addLayout(self.MinimumImageResolutionLayout, 0, 1, 1, 1)

        self.BatchSizeLayout1 = QFormLayout()
        self.BatchSizeLayout1.setObjectName(u"BatchSizeLayout1")
        self.BatchSizeLabel = QLabel(self.verticalLayoutWidget)
        self.BatchSizeLabel.setObjectName(u"BatchSizeLabel")

        self.BatchSizeLayout1.setWidget(0, QFormLayout.ItemRole.LabelRole, self.BatchSizeLabel)

        self.BatchSizeInput = SpinBox(self.verticalLayoutWidget)
        self.BatchSizeInput.setObjectName(u"BatchSizeInput")
        self.BatchSizeInput.setMinimum(1)
        self.BatchSizeInput.setMaximum(999)

        self.BatchSizeLayout1.setWidget(0, QFormLayout.ItemRole.FieldRole, self.BatchSizeInput)


        self.DatasetGeneralLayout1.addLayout(self.BatchSizeLayout1, 0, 0, 1, 1)


        self.DatasetGeneralTopLayout.setLayout(0, QFormLayout.ItemRole.SpanningRole, self.DatasetGeneralLayout1)

        self.DatasetGeneralLayout2 = QHBoxLayout()
        self.DatasetGeneralLayout2.setObjectName(u"DatasetGeneralLayout2")
        self.NoUpscaleEnable = QCheckBox(self.verticalLayoutWidget)
        self.NoUpscaleEnable.setObjectName(u"NoUpscaleEnable")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.NoUpscaleEnable.sizePolicy().hasHeightForWidth())
        self.NoUpscaleEnable.setSizePolicy(sizePolicy)

        self.DatasetGeneralLayout2.addWidget(self.NoUpscaleEnable)

        self.BucketResolutionLayout = QFormLayout()
        self.BucketResolutionLayout.setObjectName(u"BucketResolutionLayout")
        self.BucketResolutionLabel = QLabel(self.verticalLayoutWidget)
        self.BucketResolutionLabel.setObjectName(u"BucketResolutionLabel")

        self.BucketResolutionLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.BucketResolutionLabel)

        self.BucketResolutionInputLayout = QHBoxLayout()
        self.BucketResolutionInputLayout.setObjectName(u"BucketResolutionInputLayout")
        self.BucketResolutionMinLabel = QLabel(self.verticalLayoutWidget)
        self.BucketResolutionMinLabel.setObjectName(u"BucketResolutionMinLabel")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.BucketResolutionMinLabel.sizePolicy().hasHeightForWidth())
        self.BucketResolutionMinLabel.setSizePolicy(sizePolicy1)

        self.BucketResolutionInputLayout.addWidget(self.BucketResolutionMinLabel)

        self.BucketResolutionMinInput = SpinBox(self.verticalLayoutWidget)
        self.BucketResolutionMinInput.setObjectName(u"BucketResolutionMinInput")
        self.BucketResolutionMinInput.setMinimum(0)
        self.BucketResolutionMinInput.setMaximum(99999)
        self.BucketResolutionMinInput.setValue(512)

        self.BucketResolutionInputLayout.addWidget(self.BucketResolutionMinInput)

        self.BucketResolutionMaxLabel = QLabel(self.verticalLayoutWidget)
        self.BucketResolutionMaxLabel.setObjectName(u"BucketResolutionMaxLabel")
        sizePolicy1.setHeightForWidth(self.BucketResolutionMaxLabel.sizePolicy().hasHeightForWidth())
        self.BucketResolutionMaxLabel.setSizePolicy(sizePolicy1)

        self.BucketResolutionInputLayout.addWidget(self.BucketResolutionMaxLabel)

        self.BucketResolutionMaxInput = SpinBox(self.verticalLayoutWidget)
        self.BucketResolutionMaxInput.setObjectName(u"BucketResolutionMaxInput")
        self.BucketResolutionMaxInput.setMinimum(0)
        self.BucketResolutionMaxInput.setMaximum(99999)
        self.BucketResolutionMaxInput.setValue(2048)

        self.BucketResolutionInputLayout.addWidget(self.BucketResolutionMaxInput)


        self.BucketResolutionLayout.setLayout(0, QFormLayout.ItemRole.FieldRole, self.BucketResolutionInputLayout)


        self.DatasetGeneralLayout2.addLayout(self.BucketResolutionLayout)

        self.DatasetGeneralLayout2.setStretch(1, 1)

        self.DatasetGeneralTopLayout.setLayout(1, QFormLayout.ItemRole.SpanningRole, self.DatasetGeneralLayout2)

        self.DatasetGeneralSplitter.addWidget(self.verticalLayoutWidget)
        self.verticalLayoutWidget_2 = QWidget(self.DatasetGeneralSplitter)
        self.verticalLayoutWidget_2.setObjectName(u"verticalLayoutWidget_2")
        self.SubDatasetLayout = QVBoxLayout(self.verticalLayoutWidget_2)
        self.SubDatasetLayout.setObjectName(u"SubDatasetLayout")
        self.SubDatasetLayout.setContentsMargins(0, 3, 0, 0)
        self.DatasetTabView = QTabWidget(self.verticalLayoutWidget_2)
        self.DatasetTabView.setObjectName(u"DatasetTabView")
        self.DatasetTab = QWidget()
        self.DatasetTab.setObjectName(u"DatasetTab")
        self.verticalLayout = QVBoxLayout(self.DatasetTab)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(4, -1, 4, -1)
        self.AddNewDatasetLayout = QHBoxLayout()
        self.AddNewDatasetLayout.setObjectName(u"AddNewDatasetLayout")
        self.DatasetNameInput = QLineEdit(self.DatasetTab)
        self.DatasetNameInput.setObjectName(u"DatasetNameInput")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.DatasetNameInput.sizePolicy().hasHeightForWidth())
        self.DatasetNameInput.setSizePolicy(sizePolicy2)

        self.AddNewDatasetLayout.addWidget(self.DatasetNameInput)

        self.AddNewDatasetButton = QPushButton(self.DatasetTab)
        self.AddNewDatasetButton.setObjectName(u"AddNewDatasetButton")
        sizePolicy.setHeightForWidth(self.AddNewDatasetButton.sizePolicy().hasHeightForWidth())
        self.AddNewDatasetButton.setSizePolicy(sizePolicy)

        self.AddNewDatasetLayout.addWidget(self.AddNewDatasetButton)

        self.ClearAllDatasetsButton = QPushButton(self.DatasetTab)
        self.ClearAllDatasetsButton.setObjectName(u"ClearAllDatasetsButton")
        sizePolicy2.setHeightForWidth(self.ClearAllDatasetsButton.sizePolicy().hasHeightForWidth())
        self.ClearAllDatasetsButton.setSizePolicy(sizePolicy2)

        self.AddNewDatasetLayout.addWidget(self.ClearAllDatasetsButton)


        self.verticalLayout.addLayout(self.AddNewDatasetLayout)

        self.DatasetScrollArea = QScrollArea(self.DatasetTab)
        self.DatasetScrollArea.setObjectName(u"DatasetScrollArea")
        self.DatasetScrollArea.setMinimumSize(QSize(0, 464))
        self.DatasetScrollArea.setWidgetResizable(True)
        self.DatasetScrollAreaWidget = QWidget()
        self.DatasetScrollAreaWidget.setObjectName(u"DatasetScrollAreaWidget")
        self.DatasetScrollAreaWidget.setGeometry(QRect(0, 0, 669, 461))
        self.verticalLayout_2 = QVBoxLayout(self.DatasetScrollAreaWidget)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.DatasetScrollArea.setWidget(self.DatasetScrollAreaWidget)

        self.verticalLayout.addWidget(self.DatasetScrollArea)

        self.DatasetTabView.addTab(self.DatasetTab, "")
        self.DatasetUserArgsTab = QWidget()
        self.DatasetUserArgsTab.setObjectName(u"DatasetUserArgsTab")
        self.verticalLayout_3 = QVBoxLayout(self.DatasetUserArgsTab)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.AddGeneralDatasetButton = QPushButton(self.DatasetUserArgsTab)
        self.AddGeneralDatasetButton.setObjectName(u"AddGeneralDatasetButton")

        self.horizontalLayout.addWidget(self.AddGeneralDatasetButton)

        self.ClearGeneralDatasetButton = QPushButton(self.DatasetUserArgsTab)
        self.ClearGeneralDatasetButton.setObjectName(u"ClearGeneralDatasetButton")
        sizePolicy2.setHeightForWidth(self.ClearGeneralDatasetButton.sizePolicy().hasHeightForWidth())
        self.ClearGeneralDatasetButton.setSizePolicy(sizePolicy2)

        self.horizontalLayout.addWidget(self.ClearGeneralDatasetButton)


        self.verticalLayout_3.addLayout(self.horizontalLayout)

        self.GeneralDatasetScrollArea = QScrollArea(self.DatasetUserArgsTab)
        self.GeneralDatasetScrollArea.setObjectName(u"GeneralDatasetScrollArea")
        self.GeneralDatasetScrollArea.setWidgetResizable(True)
        self.GeneralDatasetScrollAreaWidget = QWidget()
        self.GeneralDatasetScrollAreaWidget.setObjectName(u"GeneralDatasetScrollAreaWidget")
        self.GeneralDatasetScrollAreaWidget.setGeometry(QRect(0, 0, 100, 30))
        self.verticalLayout_4 = QVBoxLayout(self.GeneralDatasetScrollAreaWidget)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.GeneralDatasetScrollArea.setWidget(self.GeneralDatasetScrollAreaWidget)

        self.verticalLayout_3.addWidget(self.GeneralDatasetScrollArea)

        self.DatasetTabView.addTab(self.DatasetUserArgsTab, "")

        self.SubDatasetLayout.addWidget(self.DatasetTabView)

        self.DatasetGeneralSplitter.addWidget(self.verticalLayoutWidget_2)

        self.verticalLayout_5.addWidget(self.DatasetGeneralSplitter)


        self.retranslateUi(DatasetForm)

        self.DatasetTabView.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(DatasetForm)
    # setupUi

    def retranslateUi(self, DatasetForm):
        DatasetForm.setWindowTitle(QCoreApplication.translate("DatasetForm", u"Form", None))
        self.MinimumImageResolutionEnable.setText(QCoreApplication.translate("DatasetForm", u"Minimum Image Resolution:", None))
        self.WidthResolutionLabel.setText(QCoreApplication.translate("DatasetForm", u"W:", None))
        self.HeightResolutionLabel.setText(QCoreApplication.translate("DatasetForm", u"H:", None))
        self.BatchSizeLabel.setText(QCoreApplication.translate("DatasetForm", u"Batch Size:", None))
        self.NoUpscaleEnable.setText(QCoreApplication.translate("DatasetForm", u"Don't Upscale Images", None))
        self.BucketResolutionLabel.setText(QCoreApplication.translate("DatasetForm", u"Bucket Resolution:", None))
        self.BucketResolutionMinLabel.setText(QCoreApplication.translate("DatasetForm", u"Min:", None))
        self.BucketResolutionMaxLabel.setText(QCoreApplication.translate("DatasetForm", u"Max:", None))
        self.AddNewDatasetButton.setText(QCoreApplication.translate("DatasetForm", u"Add New Dataset", None))
        self.ClearAllDatasetsButton.setText("")
        self.DatasetTabView.setTabText(self.DatasetTabView.indexOf(self.DatasetTab), QCoreApplication.translate("DatasetForm", u"Datasets", None))
        self.AddGeneralDatasetButton.setText(QCoreApplication.translate("DatasetForm", u"Add General Dataset Arg", None))
        self.ClearGeneralDatasetButton.setText("")
        self.DatasetTabView.setTabText(self.DatasetTabView.indexOf(self.DatasetUserArgsTab), QCoreApplication.translate("DatasetForm", u"General Dataset Args", None))
    # retranslateUi

