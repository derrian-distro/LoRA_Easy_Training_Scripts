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
from PySide6.QtWidgets import (QApplication, QCheckBox, QFormLayout, QHBoxLayout,
    QLabel, QPushButton, QScrollArea, QSizePolicy,
    QSplitter, QTabWidget, QVBoxLayout, QWidget)

from Replacers.SpinBox import SpinBox

class Ui_DatasetForm(object):
    def setupUi(self, DatasetForm):
        if not DatasetForm.objectName():
            DatasetForm.setObjectName(u"DatasetForm")
        DatasetForm.resize(680, 781)
        self.verticalLayout_6 = QVBoxLayout(DatasetForm)
        self.verticalLayout_6.setSpacing(0)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.splitter = QSplitter(DatasetForm)
        self.splitter.setObjectName(u"splitter")
        self.splitter.setOrientation(Qt.Orientation.Vertical)
        self.widget = QWidget(self.splitter)
        self.widget.setObjectName(u"widget")
        self.verticalLayout = QVBoxLayout(self.widget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.formLayout_2 = QFormLayout()
        self.formLayout_2.setObjectName(u"formLayout_2")
        self.formLayout_2.setContentsMargins(-1, -1, -1, 0)
        self.formLayout = QFormLayout()
        self.formLayout.setObjectName(u"formLayout")
        self.MinimumImageResolutionEnable = QCheckBox(self.widget)
        self.MinimumImageResolutionEnable.setObjectName(u"MinimumImageResolutionEnable")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.MinimumImageResolutionEnable)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.MinimumWidthResolutionLabel = QLabel(self.widget)
        self.MinimumWidthResolutionLabel.setObjectName(u"MinimumWidthResolutionLabel")
        self.MinimumWidthResolutionLabel.setEnabled(False)

        self.horizontalLayout_2.addWidget(self.MinimumWidthResolutionLabel)

        self.MinimumWidthResolutionInput = SpinBox(self.widget)
        self.MinimumWidthResolutionInput.setObjectName(u"MinimumWidthResolutionInput")
        self.MinimumWidthResolutionInput.setEnabled(False)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.MinimumWidthResolutionInput.sizePolicy().hasHeightForWidth())
        self.MinimumWidthResolutionInput.setSizePolicy(sizePolicy)
        self.MinimumWidthResolutionInput.setMaximum(99999)
        self.MinimumWidthResolutionInput.setValue(1024)

        self.horizontalLayout_2.addWidget(self.MinimumWidthResolutionInput)

        self.MinimumHeightResolutionLabel = QLabel(self.widget)
        self.MinimumHeightResolutionLabel.setObjectName(u"MinimumHeightResolutionLabel")
        self.MinimumHeightResolutionLabel.setEnabled(False)

        self.horizontalLayout_2.addWidget(self.MinimumHeightResolutionLabel)

        self.MinimumHeightResolutionInput = SpinBox(self.widget)
        self.MinimumHeightResolutionInput.setObjectName(u"MinimumHeightResolutionInput")
        self.MinimumHeightResolutionInput.setEnabled(False)
        sizePolicy.setHeightForWidth(self.MinimumHeightResolutionInput.sizePolicy().hasHeightForWidth())
        self.MinimumHeightResolutionInput.setSizePolicy(sizePolicy)
        self.MinimumHeightResolutionInput.setMaximum(99999)
        self.MinimumHeightResolutionInput.setValue(1024)

        self.horizontalLayout_2.addWidget(self.MinimumHeightResolutionInput)


        self.formLayout.setLayout(0, QFormLayout.ItemRole.FieldRole, self.horizontalLayout_2)


        self.formLayout_2.setLayout(0, QFormLayout.ItemRole.SpanningRole, self.formLayout)

        self.BucketResolutionLabel = QLabel(self.widget)
        self.BucketResolutionLabel.setObjectName(u"BucketResolutionLabel")

        self.formLayout_2.setWidget(1, QFormLayout.ItemRole.LabelRole, self.BucketResolutionLabel)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.BucketResolutionMinLabel = QLabel(self.widget)
        self.BucketResolutionMinLabel.setObjectName(u"BucketResolutionMinLabel")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.BucketResolutionMinLabel.sizePolicy().hasHeightForWidth())
        self.BucketResolutionMinLabel.setSizePolicy(sizePolicy1)

        self.horizontalLayout_3.addWidget(self.BucketResolutionMinLabel)

        self.BucketResolutionMinInput = SpinBox(self.widget)
        self.BucketResolutionMinInput.setObjectName(u"BucketResolutionMinInput")
        sizePolicy.setHeightForWidth(self.BucketResolutionMinInput.sizePolicy().hasHeightForWidth())
        self.BucketResolutionMinInput.setSizePolicy(sizePolicy)
        self.BucketResolutionMinInput.setMinimum(0)
        self.BucketResolutionMinInput.setMaximum(99999)
        self.BucketResolutionMinInput.setValue(512)

        self.horizontalLayout_3.addWidget(self.BucketResolutionMinInput)

        self.BucketResolutionMaxLabel = QLabel(self.widget)
        self.BucketResolutionMaxLabel.setObjectName(u"BucketResolutionMaxLabel")
        sizePolicy1.setHeightForWidth(self.BucketResolutionMaxLabel.sizePolicy().hasHeightForWidth())
        self.BucketResolutionMaxLabel.setSizePolicy(sizePolicy1)

        self.horizontalLayout_3.addWidget(self.BucketResolutionMaxLabel)

        self.BucketResolutionMaxInput = SpinBox(self.widget)
        self.BucketResolutionMaxInput.setObjectName(u"BucketResolutionMaxInput")
        sizePolicy.setHeightForWidth(self.BucketResolutionMaxInput.sizePolicy().hasHeightForWidth())
        self.BucketResolutionMaxInput.setSizePolicy(sizePolicy)
        self.BucketResolutionMaxInput.setMinimum(0)
        self.BucketResolutionMaxInput.setMaximum(99999)
        self.BucketResolutionMaxInput.setValue(2048)

        self.horizontalLayout_3.addWidget(self.BucketResolutionMaxInput)


        self.formLayout_2.setLayout(1, QFormLayout.ItemRole.FieldRole, self.horizontalLayout_3)

        self.NoUpscaleEnable = QCheckBox(self.widget)
        self.NoUpscaleEnable.setObjectName(u"NoUpscaleEnable")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.NoUpscaleEnable.sizePolicy().hasHeightForWidth())
        self.NoUpscaleEnable.setSizePolicy(sizePolicy2)

        self.formLayout_2.setWidget(2, QFormLayout.ItemRole.LabelRole, self.NoUpscaleEnable)

        self.formLayout_6 = QFormLayout()
        self.formLayout_6.setObjectName(u"formLayout_6")
        self.BucketResolutionStepLabel = QLabel(self.widget)
        self.BucketResolutionStepLabel.setObjectName(u"BucketResolutionStepLabel")

        self.formLayout_6.setWidget(0, QFormLayout.ItemRole.LabelRole, self.BucketResolutionStepLabel)

        self.BucketResolutionStepInput = SpinBox(self.widget)
        self.BucketResolutionStepInput.setObjectName(u"BucketResolutionStepInput")
        sizePolicy.setHeightForWidth(self.BucketResolutionStepInput.sizePolicy().hasHeightForWidth())
        self.BucketResolutionStepInput.setSizePolicy(sizePolicy)
        self.BucketResolutionStepInput.setMinimum(1)
        self.BucketResolutionStepInput.setMaximum(9999)
        self.BucketResolutionStepInput.setValue(64)

        self.formLayout_6.setWidget(0, QFormLayout.ItemRole.FieldRole, self.BucketResolutionStepInput)


        self.formLayout_2.setLayout(2, QFormLayout.ItemRole.FieldRole, self.formLayout_6)


        self.verticalLayout.addLayout(self.formLayout_2)

        self.splitter.addWidget(self.widget)
        self.widget_2 = QWidget(self.splitter)
        self.widget_2.setObjectName(u"widget_2")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(1)
        sizePolicy3.setHeightForWidth(self.widget_2.sizePolicy().hasHeightForWidth())
        self.widget_2.setSizePolicy(sizePolicy3)
        self.verticalLayout_5 = QVBoxLayout(self.widget_2)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.DatasetTabView = QTabWidget(self.widget_2)
        self.DatasetTabView.setObjectName(u"DatasetTabView")
        self.DatasetTab = QWidget()
        self.DatasetTab.setObjectName(u"DatasetTab")
        self.formLayout_3 = QFormLayout(self.DatasetTab)
        self.formLayout_3.setObjectName(u"formLayout_3")
        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.formLayout_5 = QFormLayout()
        self.formLayout_5.setObjectName(u"formLayout_5")
        self.ResolutionLabel = QLabel(self.DatasetTab)
        self.ResolutionLabel.setObjectName(u"ResolutionLabel")

        self.formLayout_5.setWidget(0, QFormLayout.ItemRole.LabelRole, self.ResolutionLabel)

        self.ResolutionInput = SpinBox(self.DatasetTab)
        self.ResolutionInput.setObjectName(u"ResolutionInput")
        sizePolicy.setHeightForWidth(self.ResolutionInput.sizePolicy().hasHeightForWidth())
        self.ResolutionInput.setSizePolicy(sizePolicy)
        self.ResolutionInput.setMinimum(1)
        self.ResolutionInput.setMaximum(99999)
        self.ResolutionInput.setValue(1024)

        self.formLayout_5.setWidget(0, QFormLayout.ItemRole.FieldRole, self.ResolutionInput)


        self.horizontalLayout_6.addLayout(self.formLayout_5)

        self.formLayout_4 = QFormLayout()
        self.formLayout_4.setObjectName(u"formLayout_4")
        self.BatchSizeLabel = QLabel(self.DatasetTab)
        self.BatchSizeLabel.setObjectName(u"BatchSizeLabel")

        self.formLayout_4.setWidget(0, QFormLayout.ItemRole.LabelRole, self.BatchSizeLabel)

        self.BatchSizeInput = SpinBox(self.DatasetTab)
        self.BatchSizeInput.setObjectName(u"BatchSizeInput")
        sizePolicy.setHeightForWidth(self.BatchSizeInput.sizePolicy().hasHeightForWidth())
        self.BatchSizeInput.setSizePolicy(sizePolicy)
        self.BatchSizeInput.setMinimum(1)

        self.formLayout_4.setWidget(0, QFormLayout.ItemRole.FieldRole, self.BatchSizeInput)


        self.horizontalLayout_6.addLayout(self.formLayout_4)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.CreateDatasetButton = QPushButton(self.DatasetTab)
        self.CreateDatasetButton.setObjectName(u"CreateDatasetButton")

        self.horizontalLayout_5.addWidget(self.CreateDatasetButton)

        self.ClearDatasetsButton = QPushButton(self.DatasetTab)
        self.ClearDatasetsButton.setObjectName(u"ClearDatasetsButton")

        self.horizontalLayout_5.addWidget(self.ClearDatasetsButton)

        self.horizontalLayout_5.setStretch(0, 1)

        self.horizontalLayout_6.addLayout(self.horizontalLayout_5)

        self.horizontalLayout_6.setStretch(2, 1)

        self.formLayout_3.setLayout(0, QFormLayout.ItemRole.SpanningRole, self.horizontalLayout_6)

        self.DatasetScrollArea = QScrollArea(self.DatasetTab)
        self.DatasetScrollArea.setObjectName(u"DatasetScrollArea")
        self.DatasetScrollArea.setWidgetResizable(True)
        self.DatasetScrollAreaWidget = QWidget()
        self.DatasetScrollAreaWidget.setObjectName(u"DatasetScrollAreaWidget")
        self.DatasetScrollAreaWidget.setGeometry(QRect(0, 0, 646, 543))
        self.verticalLayout_2 = QVBoxLayout(self.DatasetScrollAreaWidget)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.DatasetScrollArea.setWidget(self.DatasetScrollAreaWidget)

        self.formLayout_3.setWidget(1, QFormLayout.ItemRole.SpanningRole, self.DatasetScrollArea)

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
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.ClearGeneralDatasetButton.sizePolicy().hasHeightForWidth())
        self.ClearGeneralDatasetButton.setSizePolicy(sizePolicy4)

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

        self.verticalLayout_5.addWidget(self.DatasetTabView)

        self.splitter.addWidget(self.widget_2)

        self.verticalLayout_6.addWidget(self.splitter)


        self.retranslateUi(DatasetForm)

        self.DatasetTabView.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(DatasetForm)
    # setupUi

    def retranslateUi(self, DatasetForm):
        DatasetForm.setWindowTitle(QCoreApplication.translate("DatasetForm", u"Form", None))
        self.MinimumImageResolutionEnable.setText(QCoreApplication.translate("DatasetForm", u"Minimum Image Resolution:", None))
        self.MinimumWidthResolutionLabel.setText(QCoreApplication.translate("DatasetForm", u"W:", None))
        self.MinimumHeightResolutionLabel.setText(QCoreApplication.translate("DatasetForm", u"H:", None))
        self.BucketResolutionLabel.setText(QCoreApplication.translate("DatasetForm", u"Bucket Resolution:", None))
        self.BucketResolutionMinLabel.setText(QCoreApplication.translate("DatasetForm", u"Min:", None))
        self.BucketResolutionMaxLabel.setText(QCoreApplication.translate("DatasetForm", u"Max:", None))
        self.NoUpscaleEnable.setText(QCoreApplication.translate("DatasetForm", u"Don't Upscale Images", None))
        self.BucketResolutionStepLabel.setText(QCoreApplication.translate("DatasetForm", u"Bucket Resolution Step:", None))
        self.ResolutionLabel.setText(QCoreApplication.translate("DatasetForm", u"Resolution:", None))
        self.BatchSizeLabel.setText(QCoreApplication.translate("DatasetForm", u"Batch Size:", None))
        self.CreateDatasetButton.setText(QCoreApplication.translate("DatasetForm", u"Create Dataset", None))
        self.ClearDatasetsButton.setText("")
        self.DatasetTabView.setTabText(self.DatasetTabView.indexOf(self.DatasetTab), QCoreApplication.translate("DatasetForm", u"Datasets", None))
        self.AddGeneralDatasetButton.setText(QCoreApplication.translate("DatasetForm", u"Add General Dataset Arg", None))
        self.ClearGeneralDatasetButton.setText("")
        self.DatasetTabView.setTabText(self.DatasetTabView.indexOf(self.DatasetUserArgsTab), QCoreApplication.translate("DatasetForm", u"General Dataset Args", None))
    # retranslateUi

