# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ArgItem.ui'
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
from PySide6.QtWidgets import (QApplication, QGridLayout, QLabel, QPushButton,
    QSizePolicy, QWidget)

from Replacers.DragDropLineEdit import DragDropLineEdit

class Ui_ArgItemForm(object):
    def setupUi(self, ArgItemForm):
        if not ArgItemForm.objectName():
            ArgItemForm.setObjectName(u"ArgItemForm")
        ArgItemForm.resize(400, 28)
        self.gridLayout = QGridLayout(ArgItemForm)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setVerticalSpacing(0)
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.ArgItemValue = DragDropLineEdit(ArgItemForm)
        self.ArgItemValue.setObjectName(u"ArgItemValue")

        self.gridLayout.addWidget(self.ArgItemValue, 0, 2, 1, 1)

        self.ArgItemName = DragDropLineEdit(ArgItemForm)
        self.ArgItemName.setObjectName(u"ArgItemName")

        self.gridLayout.addWidget(self.ArgItemName, 0, 0, 1, 1)

        self.ArgItemDeleteButton = QPushButton(ArgItemForm)
        self.ArgItemDeleteButton.setObjectName(u"ArgItemDeleteButton")

        self.gridLayout.addWidget(self.ArgItemDeleteButton, 0, 3, 1, 1)

        self.label = QLabel(ArgItemForm)
        self.label.setObjectName(u"label")

        self.gridLayout.addWidget(self.label, 0, 1, 1, 1)


        self.retranslateUi(ArgItemForm)

        QMetaObject.connectSlotsByName(ArgItemForm)
    # setupUi

    def retranslateUi(self, ArgItemForm):
        ArgItemForm.setWindowTitle(QCoreApplication.translate("ArgItemForm", u"Form", None))
        self.ArgItemDeleteButton.setText("")
        self.label.setText(QCoreApplication.translate("ArgItemForm", u"=", None))
    # retranslateUi

