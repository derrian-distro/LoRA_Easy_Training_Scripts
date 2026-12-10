# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'GeneralUI.ui'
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QFormLayout, QGroupBox,
    QHBoxLayout, QLabel, QPushButton, QSizePolicy,
    QWidget)

from Replacers.ComboBox import ComboBox
from Replacers.DragDropLineEdit import DragDropLineEdit
from Replacers.SpinBox import SpinBox

class Ui_GeneralForm(object):
    def setupUi(self, GeneralForm):
        if not GeneralForm.objectName():
            GeneralForm.setObjectName(u"GeneralForm")
        GeneralForm.resize(753, 218)
        self.formLayout_4 = QFormLayout(GeneralForm)
        self.formLayout_4.setObjectName(u"formLayout_4")
        self.ModelGroupBox = QGroupBox(GeneralForm)
        self.ModelGroupBox.setObjectName(u"ModelGroupBox")
        self.formLayout = QFormLayout(self.ModelGroupBox)
        self.formLayout.setObjectName(u"formLayout")
        self.BaseModelLabel = QLabel(self.ModelGroupBox)
        self.BaseModelLabel.setObjectName(u"BaseModelLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.BaseModelLabel)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.BaseModelInput = DragDropLineEdit(self.ModelGroupBox)
        self.BaseModelInput.setObjectName(u"BaseModelInput")

        self.horizontalLayout.addWidget(self.BaseModelInput)

        self.BaseModelSelector = QPushButton(self.ModelGroupBox)
        self.BaseModelSelector.setObjectName(u"BaseModelSelector")

        self.horizontalLayout.addWidget(self.BaseModelSelector)


        self.formLayout.setLayout(0, QFormLayout.ItemRole.FieldRole, self.horizontalLayout)

        self.QwenModelLabel = QLabel(self.ModelGroupBox)
        self.QwenModelLabel.setObjectName(u"QwenModelLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.QwenModelLabel)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.QwenModelInput = DragDropLineEdit(self.ModelGroupBox)
        self.QwenModelInput.setObjectName(u"QwenModelInput")

        self.horizontalLayout_2.addWidget(self.QwenModelInput)

        self.QwenModelSelector = QPushButton(self.ModelGroupBox)
        self.QwenModelSelector.setObjectName(u"QwenModelSelector")

        self.horizontalLayout_2.addWidget(self.QwenModelSelector)


        self.formLayout.setLayout(1, QFormLayout.ItemRole.FieldRole, self.horizontalLayout_2)

        self.VAELabel = QLabel(self.ModelGroupBox)
        self.VAELabel.setObjectName(u"VAELabel")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.VAELabel)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.VAEInput = DragDropLineEdit(self.ModelGroupBox)
        self.VAEInput.setObjectName(u"VAEInput")
        self.VAEInput.setEnabled(True)

        self.horizontalLayout_3.addWidget(self.VAEInput)

        self.VAESelector = QPushButton(self.ModelGroupBox)
        self.VAESelector.setObjectName(u"VAESelector")
        self.VAESelector.setEnabled(True)

        self.horizontalLayout_3.addWidget(self.VAESelector)


        self.formLayout.setLayout(2, QFormLayout.ItemRole.FieldRole, self.horizontalLayout_3)


        self.formLayout_4.setWidget(0, QFormLayout.ItemRole.SpanningRole, self.ModelGroupBox)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.NoHalfVaeToggle = QCheckBox(GeneralForm)
        self.NoHalfVaeToggle.setObjectName(u"NoHalfVaeToggle")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.NoHalfVaeToggle.sizePolicy().hasHeightForWidth())
        self.NoHalfVaeToggle.setSizePolicy(sizePolicy)

        self.horizontalLayout_4.addWidget(self.NoHalfVaeToggle)

        self.formLayout_2 = QFormLayout()
        self.formLayout_2.setObjectName(u"formLayout_2")
        self.SeedLabel = QLabel(GeneralForm)
        self.SeedLabel.setObjectName(u"SeedLabel")

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.LabelRole, self.SeedLabel)

        self.SeedInput = SpinBox(GeneralForm)
        self.SeedInput.setObjectName(u"SeedInput")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.SeedInput.sizePolicy().hasHeightForWidth())
        self.SeedInput.setSizePolicy(sizePolicy1)
        self.SeedInput.setMaximum(999999999)
        self.SeedInput.setValue(0)

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.FieldRole, self.SeedInput)


        self.horizontalLayout_4.addLayout(self.formLayout_2)

        self.formLayout_3 = QFormLayout()
        self.formLayout_3.setObjectName(u"formLayout_3")
        self.MaxTrainSelector = ComboBox(GeneralForm)
        self.MaxTrainSelector.addItem("")
        self.MaxTrainSelector.addItem("")
        self.MaxTrainSelector.setObjectName(u"MaxTrainSelector")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.MaxTrainSelector.sizePolicy().hasHeightForWidth())
        self.MaxTrainSelector.setSizePolicy(sizePolicy2)

        self.formLayout_3.setWidget(0, QFormLayout.ItemRole.LabelRole, self.MaxTrainSelector)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.MaxTrainLabel = QLabel(GeneralForm)
        self.MaxTrainLabel.setObjectName(u"MaxTrainLabel")

        self.horizontalLayout_5.addWidget(self.MaxTrainLabel)

        self.MaxTrainInput = SpinBox(GeneralForm)
        self.MaxTrainInput.setObjectName(u"MaxTrainInput")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.MinimumExpanding, QSizePolicy.Policy.Fixed)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.MaxTrainInput.sizePolicy().hasHeightForWidth())
        self.MaxTrainInput.setSizePolicy(sizePolicy3)
        self.MaxTrainInput.setMinimum(1)
        self.MaxTrainInput.setMaximum(999999999)

        self.horizontalLayout_5.addWidget(self.MaxTrainInput)


        self.formLayout_3.setLayout(0, QFormLayout.ItemRole.FieldRole, self.horizontalLayout_5)


        self.horizontalLayout_4.addLayout(self.formLayout_3)


        self.formLayout_4.setLayout(1, QFormLayout.ItemRole.SpanningRole, self.horizontalLayout_4)


        self.retranslateUi(GeneralForm)

        QMetaObject.connectSlotsByName(GeneralForm)
    # setupUi

    def retranslateUi(self, GeneralForm):
        GeneralForm.setWindowTitle(QCoreApplication.translate("GeneralForm", u"Form", None))
        self.ModelGroupBox.setTitle(QCoreApplication.translate("GeneralForm", u"Model", None))
        self.BaseModelLabel.setText(QCoreApplication.translate("GeneralForm", u"Base Model:", None))
        self.BaseModelSelector.setText("")
        self.QwenModelLabel.setText(QCoreApplication.translate("GeneralForm", u"Qwen Model:", None))
        self.QwenModelSelector.setText("")
        self.VAELabel.setText(QCoreApplication.translate("GeneralForm", u"VAE:", None))
        self.VAESelector.setText("")
        self.NoHalfVaeToggle.setText(QCoreApplication.translate("GeneralForm", u"No Half Vae", None))
#if QT_CONFIG(tooltip)
        self.SeedLabel.setToolTip(QCoreApplication.translate("GeneralForm", u"<html><head/><body><p>Seeds range from 0 -&gt; 999999999 (the maximum allowed by the designer software)</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.SeedLabel.setText(QCoreApplication.translate("GeneralForm", u"Seed:", None))
#if QT_CONFIG(tooltip)
        self.SeedInput.setToolTip(QCoreApplication.translate("GeneralForm", u"<html><head/><body><p>Seeds range from 0 -&gt; 999999999 (the maximum allowed by the designer software)</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.MaxTrainSelector.setItemText(0, QCoreApplication.translate("GeneralForm", u"Epochs", None))
        self.MaxTrainSelector.setItemText(1, QCoreApplication.translate("GeneralForm", u"Steps", None))

        self.MaxTrainLabel.setText(QCoreApplication.translate("GeneralForm", u"To Train:", None))
    # retranslateUi

