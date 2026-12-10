# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'DatasetUI.ui'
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
from PySide6.QtWidgets import (QApplication, QFormLayout, QHBoxLayout, QLineEdit,
    QPushButton, QScrollArea, QSizePolicy, QVBoxLayout,
    QWidget)

class Ui_DatasetForm(object):
    def setupUi(self, DatasetForm):
        if not DatasetForm.objectName():
            DatasetForm.setObjectName(u"DatasetForm")
        DatasetForm.resize(680, 690)
        self.formLayout = QFormLayout(DatasetForm)
        self.formLayout.setObjectName(u"formLayout")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.SubsetNameInput = QLineEdit(DatasetForm)
        self.SubsetNameInput.setObjectName(u"SubsetNameInput")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.SubsetNameInput.sizePolicy().hasHeightForWidth())
        self.SubsetNameInput.setSizePolicy(sizePolicy)

        self.horizontalLayout.addWidget(self.SubsetNameInput)

        self.AddNewSubsetButton = QPushButton(DatasetForm)
        self.AddNewSubsetButton.setObjectName(u"AddNewSubsetButton")

        self.horizontalLayout.addWidget(self.AddNewSubsetButton)

        self.ClearSubsetsButton = QPushButton(DatasetForm)
        self.ClearSubsetsButton.setObjectName(u"ClearSubsetsButton")
        sizePolicy.setHeightForWidth(self.ClearSubsetsButton.sizePolicy().hasHeightForWidth())
        self.ClearSubsetsButton.setSizePolicy(sizePolicy)

        self.horizontalLayout.addWidget(self.ClearSubsetsButton)


        self.formLayout.setLayout(0, QFormLayout.ItemRole.SpanningRole, self.horizontalLayout)

        self.SubsetScrollArea = QScrollArea(DatasetForm)
        self.SubsetScrollArea.setObjectName(u"SubsetScrollArea")
        self.SubsetScrollArea.setWidgetResizable(True)
        self.SubsetScrollAreaWidget = QWidget()
        self.SubsetScrollAreaWidget.setObjectName(u"SubsetScrollAreaWidget")
        self.SubsetScrollAreaWidget.setGeometry(QRect(0, 0, 664, 632))
        self.verticalLayout = QVBoxLayout(self.SubsetScrollAreaWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.SubsetScrollArea.setWidget(self.SubsetScrollAreaWidget)

        self.formLayout.setWidget(1, QFormLayout.ItemRole.SpanningRole, self.SubsetScrollArea)


        self.retranslateUi(DatasetForm)

        QMetaObject.connectSlotsByName(DatasetForm)
    # setupUi

    def retranslateUi(self, DatasetForm):
        DatasetForm.setWindowTitle(QCoreApplication.translate("DatasetForm", u"Form", None))
        self.AddNewSubsetButton.setText(QCoreApplication.translate("DatasetForm", u"Add New Subset", None))
        self.ClearSubsetsButton.setText("")
    # retranslateUi

