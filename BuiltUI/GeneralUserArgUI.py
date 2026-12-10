# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'GeneralUserArgUI.ui'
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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QPushButton, QScrollArea,
    QSizePolicy, QVBoxLayout, QWidget)

class Ui_GeneralUserArgForm(object):
    def setupUi(self, GeneralUserArgForm):
        if not GeneralUserArgForm.objectName():
            GeneralUserArgForm.setObjectName(u"GeneralUserArgForm")
        GeneralUserArgForm.resize(671, 278)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(GeneralUserArgForm.sizePolicy().hasHeightForWidth())
        GeneralUserArgForm.setSizePolicy(sizePolicy)
        GeneralUserArgForm.setMinimumSize(QSize(0, 278))
        self.verticalLayout = QVBoxLayout(GeneralUserArgForm)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.AddArgButton = QPushButton(GeneralUserArgForm)
        self.AddArgButton.setObjectName(u"AddArgButton")

        self.horizontalLayout.addWidget(self.AddArgButton)

        self.ClearArgsButton = QPushButton(GeneralUserArgForm)
        self.ClearArgsButton.setObjectName(u"ClearArgsButton")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.ClearArgsButton.sizePolicy().hasHeightForWidth())
        self.ClearArgsButton.setSizePolicy(sizePolicy1)

        self.horizontalLayout.addWidget(self.ClearArgsButton)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.GeneralInputScrollArea = QScrollArea(GeneralUserArgForm)
        self.GeneralInputScrollArea.setObjectName(u"GeneralInputScrollArea")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.GeneralInputScrollArea.sizePolicy().hasHeightForWidth())
        self.GeneralInputScrollArea.setSizePolicy(sizePolicy2)
        self.GeneralInputScrollArea.setWidgetResizable(True)
        self.GeneralScrollAreaWidget = QWidget()
        self.GeneralScrollAreaWidget.setObjectName(u"GeneralScrollAreaWidget")
        self.GeneralScrollAreaWidget.setGeometry(QRect(0, 0, 647, 217))
        self.verticalLayout_2 = QVBoxLayout(self.GeneralScrollAreaWidget)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.GeneralInputScrollArea.setWidget(self.GeneralScrollAreaWidget)

        self.verticalLayout.addWidget(self.GeneralInputScrollArea)


        self.retranslateUi(GeneralUserArgForm)

        QMetaObject.connectSlotsByName(GeneralUserArgForm)
    # setupUi

    def retranslateUi(self, GeneralUserArgForm):
        GeneralUserArgForm.setWindowTitle(QCoreApplication.translate("GeneralUserArgForm", u"Form", None))
        self.AddArgButton.setText(QCoreApplication.translate("GeneralUserArgForm", u"Add Arg", None))
        self.ClearArgsButton.setText("")
    # retranslateUi

