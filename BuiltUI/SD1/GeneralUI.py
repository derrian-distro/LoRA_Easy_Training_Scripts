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
from PySide6.QtWidgets import (QApplication, QCheckBox, QFormLayout, QGridLayout,
    QGroupBox, QHBoxLayout, QLabel, QPushButton,
    QSizePolicy, QWidget)

from Replacers.ComboBox import ComboBox
from Replacers.DragDropLineEdit import DragDropLineEdit
from Replacers.SpinBox import SpinBox

class Ui_GeneralForm(object):
    def setupUi(self, GeneralForm):
        if not GeneralForm.objectName():
            GeneralForm.setObjectName(u"GeneralForm")
        GeneralForm.resize(680, 230)
        self.gridLayout_2 = QGridLayout(GeneralForm)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.GeneralLayout2 = QFormLayout()
        self.GeneralLayout2.setObjectName(u"GeneralLayout2")
        self.MaxTrainLayout = QHBoxLayout()
        self.MaxTrainLayout.setObjectName(u"MaxTrainLayout")
        self.MaxTrainSelector = ComboBox(GeneralForm)
        self.MaxTrainSelector.addItem("")
        self.MaxTrainSelector.addItem("")
        self.MaxTrainSelector.setObjectName(u"MaxTrainSelector")

        self.MaxTrainLayout.addWidget(self.MaxTrainSelector)

        self.MaxTrainInnerLayout = QFormLayout()
        self.MaxTrainInnerLayout.setObjectName(u"MaxTrainInnerLayout")
        self.MaxTrainLabel = QLabel(GeneralForm)
        self.MaxTrainLabel.setObjectName(u"MaxTrainLabel")

        self.MaxTrainInnerLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.MaxTrainLabel)

        self.MaxTrainInput = SpinBox(GeneralForm)
        self.MaxTrainInput.setObjectName(u"MaxTrainInput")
        self.MaxTrainInput.setMinimum(1)
        self.MaxTrainInput.setMaximum(999999999)

        self.MaxTrainInnerLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.MaxTrainInput)


        self.MaxTrainLayout.addLayout(self.MaxTrainInnerLayout)


        self.GeneralLayout2.setLayout(0, QFormLayout.ItemRole.SpanningRole, self.MaxTrainLayout)

        self.ClipSkipLabel = QLabel(GeneralForm)
        self.ClipSkipLabel.setObjectName(u"ClipSkipLabel")

        self.GeneralLayout2.setWidget(1, QFormLayout.ItemRole.LabelRole, self.ClipSkipLabel)

        self.ClipSkipInput = SpinBox(GeneralForm)
        self.ClipSkipInput.setObjectName(u"ClipSkipInput")
        self.ClipSkipInput.setValue(2)

        self.GeneralLayout2.setWidget(1, QFormLayout.ItemRole.FieldRole, self.ClipSkipInput)


        self.gridLayout_2.addLayout(self.GeneralLayout2, 1, 2, 1, 2)

        self.ModelGroupBox = QGroupBox(GeneralForm)
        self.ModelGroupBox.setObjectName(u"ModelGroupBox")
        self.formLayout = QFormLayout(self.ModelGroupBox)
        self.formLayout.setObjectName(u"formLayout")
        self.BaseModelLabel = QLabel(self.ModelGroupBox)
        self.BaseModelLabel.setObjectName(u"BaseModelLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.BaseModelLabel)

        self.BaseModelHorizontalLayout = QHBoxLayout()
        self.BaseModelHorizontalLayout.setObjectName(u"BaseModelHorizontalLayout")
        self.BaseModelInput = DragDropLineEdit(self.ModelGroupBox)
        self.BaseModelInput.setObjectName(u"BaseModelInput")

        self.BaseModelHorizontalLayout.addWidget(self.BaseModelInput)

        self.BaseModelSelector = QPushButton(self.ModelGroupBox)
        self.BaseModelSelector.setObjectName(u"BaseModelSelector")

        self.BaseModelHorizontalLayout.addWidget(self.BaseModelSelector)


        self.formLayout.setLayout(0, QFormLayout.ItemRole.FieldRole, self.BaseModelHorizontalLayout)

        self.VAEEnable = QCheckBox(self.ModelGroupBox)
        self.VAEEnable.setObjectName(u"VAEEnable")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.VAEEnable.sizePolicy().hasHeightForWidth())
        self.VAEEnable.setSizePolicy(sizePolicy)

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.VAEEnable)

        self.VAEHorizontalLayout = QHBoxLayout()
        self.VAEHorizontalLayout.setObjectName(u"VAEHorizontalLayout")
        self.VAEInput = DragDropLineEdit(self.ModelGroupBox)
        self.VAEInput.setObjectName(u"VAEInput")
        self.VAEInput.setEnabled(False)

        self.VAEHorizontalLayout.addWidget(self.VAEInput)

        self.VAESelector = QPushButton(self.ModelGroupBox)
        self.VAESelector.setObjectName(u"VAESelector")
        self.VAESelector.setEnabled(False)

        self.VAEHorizontalLayout.addWidget(self.VAESelector)


        self.formLayout.setLayout(1, QFormLayout.ItemRole.FieldRole, self.VAEHorizontalLayout)

        self.ExtraModelArgLayout = QHBoxLayout()
        self.ExtraModelArgLayout.setObjectName(u"ExtraModelArgLayout")
        self.NoHalfVaeToggle = QCheckBox(self.ModelGroupBox)
        self.NoHalfVaeToggle.setObjectName(u"NoHalfVaeToggle")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.NoHalfVaeToggle.sizePolicy().hasHeightForWidth())
        self.NoHalfVaeToggle.setSizePolicy(sizePolicy1)

        self.ExtraModelArgLayout.addWidget(self.NoHalfVaeToggle)

        self.VParamLayout = QFormLayout()
        self.VParamLayout.setObjectName(u"VParamLayout")
        self.VParamLabel = QLabel(self.ModelGroupBox)
        self.VParamLabel.setObjectName(u"VParamLabel")

        self.VParamLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.VParamLabel)

        self.VParamSelector = ComboBox(self.ModelGroupBox)
        self.VParamSelector.addItem("")
        self.VParamSelector.addItem("")
        self.VParamSelector.addItem("")
        self.VParamSelector.setObjectName(u"VParamSelector")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.VParamSelector.sizePolicy().hasHeightForWidth())
        self.VParamSelector.setSizePolicy(sizePolicy2)

        self.VParamLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.VParamSelector)


        self.ExtraModelArgLayout.addLayout(self.VParamLayout)


        self.formLayout.setLayout(2, QFormLayout.ItemRole.SpanningRole, self.ExtraModelArgLayout)


        self.gridLayout_2.addWidget(self.ModelGroupBox, 0, 0, 1, 4)

        self.GeneralLayout1 = QFormLayout()
        self.GeneralLayout1.setObjectName(u"GeneralLayout1")
        self.ResolutionLabel = QLabel(GeneralForm)
        self.ResolutionLabel.setObjectName(u"ResolutionLabel")

        self.GeneralLayout1.setWidget(0, QFormLayout.ItemRole.LabelRole, self.ResolutionLabel)

        self.ResolutionInput = SpinBox(GeneralForm)
        self.ResolutionInput.setObjectName(u"ResolutionInput")
        self.ResolutionInput.setMinimum(0)
        self.ResolutionInput.setMaximum(16777215)
        self.ResolutionInput.setValue(512)

        self.GeneralLayout1.setWidget(0, QFormLayout.ItemRole.FieldRole, self.ResolutionInput)

        self.SeedLabel = QLabel(GeneralForm)
        self.SeedLabel.setObjectName(u"SeedLabel")

        self.GeneralLayout1.setWidget(1, QFormLayout.ItemRole.LabelRole, self.SeedLabel)

        self.SeedInput = SpinBox(GeneralForm)
        self.SeedInput.setObjectName(u"SeedInput")
        self.SeedInput.setMaximum(999999999)
        self.SeedInput.setValue(0)

        self.GeneralLayout1.setWidget(1, QFormLayout.ItemRole.FieldRole, self.SeedInput)


        self.gridLayout_2.addLayout(self.GeneralLayout1, 1, 0, 1, 2)


        self.retranslateUi(GeneralForm)

        QMetaObject.connectSlotsByName(GeneralForm)
    # setupUi

    def retranslateUi(self, GeneralForm):
        GeneralForm.setWindowTitle(QCoreApplication.translate("GeneralForm", u"Form", None))
        self.MaxTrainSelector.setItemText(0, QCoreApplication.translate("GeneralForm", u"Epochs", None))
        self.MaxTrainSelector.setItemText(1, QCoreApplication.translate("GeneralForm", u"Steps", None))

        self.MaxTrainLabel.setText(QCoreApplication.translate("GeneralForm", u"To Train:", None))
        self.ClipSkipLabel.setText(QCoreApplication.translate("GeneralForm", u"Clip Skip:", None))
        self.ModelGroupBox.setTitle(QCoreApplication.translate("GeneralForm", u"Model", None))
        self.BaseModelLabel.setText(QCoreApplication.translate("GeneralForm", u"Base Model:", None))
        self.BaseModelSelector.setText("")
#if QT_CONFIG(tooltip)
        self.VAEEnable.setToolTip(QCoreApplication.translate("GeneralForm", u"<html><head/><body><p>Most of the time this is not required, however sometimes the VAE that a model comes with in SD1.X models is corrupted, and requires an external VAE</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.VAEEnable.setText(QCoreApplication.translate("GeneralForm", u"VAE:", None))
        self.VAESelector.setText("")
        self.NoHalfVaeToggle.setText(QCoreApplication.translate("GeneralForm", u"No Half Vae", None))
        self.VParamLabel.setText(QCoreApplication.translate("GeneralForm", u"V-Param:", None))
        self.VParamSelector.setItemText(0, QCoreApplication.translate("GeneralForm", u"None", None))
        self.VParamSelector.setItemText(1, QCoreApplication.translate("GeneralForm", u"V-Parameterization", None))
        self.VParamSelector.setItemText(2, QCoreApplication.translate("GeneralForm", u"V-Parameterization + Scale V-Pred Loss", None))

        self.ResolutionLabel.setText(QCoreApplication.translate("GeneralForm", u"Resolution:", None))
#if QT_CONFIG(tooltip)
        self.SeedLabel.setToolTip(QCoreApplication.translate("GeneralForm", u"<html><head/><body><p>Seeds range from 0 -&gt; 999999999 (the maximum allowed by the designer software)</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.SeedLabel.setText(QCoreApplication.translate("GeneralForm", u"Seed:", None))
#if QT_CONFIG(tooltip)
        self.SeedInput.setToolTip(QCoreApplication.translate("GeneralForm", u"<html><head/><body><p>Seeds range from 0 -&gt; 999999999 (the maximum allowed by the designer software)</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
    # retranslateUi

