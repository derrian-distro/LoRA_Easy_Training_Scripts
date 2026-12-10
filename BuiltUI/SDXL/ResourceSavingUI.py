# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ResourceSavingUI.ui'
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QFormLayout,
    QGridLayout, QLabel, QSizePolicy, QWidget)

from Replacers.ComboBox import ComboBox
from Replacers.SpinBox import SpinBox

class Ui_ResourceSavingForm(object):
    def setupUi(self, ResourceSavingForm):
        if not ResourceSavingForm.objectName():
            ResourceSavingForm.setObjectName(u"ResourceSavingForm")
        ResourceSavingForm.resize(637, 167)
        self.gridLayout = QGridLayout(ResourceSavingForm)
        self.gridLayout.setObjectName(u"gridLayout")
        self.ResourceSavingLayout1 = QFormLayout()
        self.ResourceSavingLayout1.setObjectName(u"ResourceSavingLayout1")
        self.CacheLatentsLabel = QLabel(ResourceSavingForm)
        self.CacheLatentsLabel.setObjectName(u"CacheLatentsLabel")

        self.ResourceSavingLayout1.setWidget(0, QFormLayout.ItemRole.LabelRole, self.CacheLatentsLabel)

        self.CacheLatentsSelector = ComboBox(ResourceSavingForm)
        self.CacheLatentsSelector.addItem("")
        self.CacheLatentsSelector.addItem("")
        self.CacheLatentsSelector.addItem("")
        self.CacheLatentsSelector.setObjectName(u"CacheLatentsSelector")

        self.ResourceSavingLayout1.setWidget(0, QFormLayout.ItemRole.FieldRole, self.CacheLatentsSelector)

        self.FullPrecisionLabel = QLabel(ResourceSavingForm)
        self.FullPrecisionLabel.setObjectName(u"FullPrecisionLabel")

        self.ResourceSavingLayout1.setWidget(3, QFormLayout.ItemRole.LabelRole, self.FullPrecisionLabel)

        self.FullPrecisionSelector = ComboBox(ResourceSavingForm)
        self.FullPrecisionSelector.addItem("")
        self.FullPrecisionSelector.addItem("")
        self.FullPrecisionSelector.addItem("")
        self.FullPrecisionSelector.setObjectName(u"FullPrecisionSelector")

        self.ResourceSavingLayout1.setWidget(3, QFormLayout.ItemRole.FieldRole, self.FullPrecisionSelector)

        self.FP8Label = QLabel(ResourceSavingForm)
        self.FP8Label.setObjectName(u"FP8Label")

        self.ResourceSavingLayout1.setWidget(4, QFormLayout.ItemRole.LabelRole, self.FP8Label)

        self.FP8Selector = ComboBox(ResourceSavingForm)
        self.FP8Selector.addItem("")
        self.FP8Selector.addItem("")
        self.FP8Selector.addItem("")
        self.FP8Selector.setObjectName(u"FP8Selector")

        self.ResourceSavingLayout1.setWidget(4, QFormLayout.ItemRole.FieldRole, self.FP8Selector)

        self.MixedPrecisionLabel = QLabel(ResourceSavingForm)
        self.MixedPrecisionLabel.setObjectName(u"MixedPrecisionLabel")

        self.ResourceSavingLayout1.setWidget(2, QFormLayout.ItemRole.LabelRole, self.MixedPrecisionLabel)

        self.MixedPrecisionSelector = ComboBox(ResourceSavingForm)
        self.MixedPrecisionSelector.addItem("")
        self.MixedPrecisionSelector.addItem("")
        self.MixedPrecisionSelector.addItem("")
        self.MixedPrecisionSelector.setObjectName(u"MixedPrecisionSelector")

        self.ResourceSavingLayout1.setWidget(2, QFormLayout.ItemRole.FieldRole, self.MixedPrecisionSelector)

        self.CacheTextEncoderLabel = QLabel(ResourceSavingForm)
        self.CacheTextEncoderLabel.setObjectName(u"CacheTextEncoderLabel")

        self.ResourceSavingLayout1.setWidget(1, QFormLayout.ItemRole.LabelRole, self.CacheTextEncoderLabel)

        self.CacheTextEncoderSelector = QComboBox(ResourceSavingForm)
        self.CacheTextEncoderSelector.addItem("")
        self.CacheTextEncoderSelector.addItem("")
        self.CacheTextEncoderSelector.addItem("")
        self.CacheTextEncoderSelector.setObjectName(u"CacheTextEncoderSelector")

        self.ResourceSavingLayout1.setWidget(1, QFormLayout.ItemRole.FieldRole, self.CacheTextEncoderSelector)


        self.gridLayout.addLayout(self.ResourceSavingLayout1, 0, 0, 1, 1)

        self.ResourceSavingLayout2 = QFormLayout()
        self.ResourceSavingLayout2.setObjectName(u"ResourceSavingLayout2")
        self.MemoryEffectiveAttentionEnable = QCheckBox(ResourceSavingForm)
        self.MemoryEffectiveAttentionEnable.setObjectName(u"MemoryEffectiveAttentionEnable")

        self.ResourceSavingLayout2.setWidget(2, QFormLayout.ItemRole.SpanningRole, self.MemoryEffectiveAttentionEnable)

        self.GradientCheckpointingEnable = QCheckBox(ResourceSavingForm)
        self.GradientCheckpointingEnable.setObjectName(u"GradientCheckpointingEnable")

        self.ResourceSavingLayout2.setWidget(3, QFormLayout.ItemRole.SpanningRole, self.GradientCheckpointingEnable)

        self.GradientAccumulationStepsLabel = QLabel(ResourceSavingForm)
        self.GradientAccumulationStepsLabel.setObjectName(u"GradientAccumulationStepsLabel")

        self.ResourceSavingLayout2.setWidget(4, QFormLayout.ItemRole.LabelRole, self.GradientAccumulationStepsLabel)

        self.GradientAccumulationStepsInput = SpinBox(ResourceSavingForm)
        self.GradientAccumulationStepsInput.setObjectName(u"GradientAccumulationStepsInput")
        self.GradientAccumulationStepsInput.setMinimum(1)

        self.ResourceSavingLayout2.setWidget(4, QFormLayout.ItemRole.FieldRole, self.GradientAccumulationStepsInput)

        self.FusedBackwardsPassEnable = QCheckBox(ResourceSavingForm)
        self.FusedBackwardsPassEnable.setObjectName(u"FusedBackwardsPassEnable")

        self.ResourceSavingLayout2.setWidget(0, QFormLayout.ItemRole.SpanningRole, self.FusedBackwardsPassEnable)

        self.SdpaEnable = QCheckBox(ResourceSavingForm)
        self.SdpaEnable.setObjectName(u"SdpaEnable")
        self.SdpaEnable.setChecked(True)

        self.ResourceSavingLayout2.setWidget(1, QFormLayout.ItemRole.SpanningRole, self.SdpaEnable)


        self.gridLayout.addLayout(self.ResourceSavingLayout2, 0, 1, 1, 1)


        self.retranslateUi(ResourceSavingForm)

        QMetaObject.connectSlotsByName(ResourceSavingForm)
    # setupUi

    def retranslateUi(self, ResourceSavingForm):
        ResourceSavingForm.setWindowTitle(QCoreApplication.translate("ResourceSavingForm", u"Form", None))
        self.CacheLatentsLabel.setText(QCoreApplication.translate("ResourceSavingForm", u"Cache Latents:", None))
        self.CacheLatentsSelector.setItemText(0, QCoreApplication.translate("ResourceSavingForm", u"None", None))
        self.CacheLatentsSelector.setItemText(1, QCoreApplication.translate("ResourceSavingForm", u"Yes", None))
        self.CacheLatentsSelector.setItemText(2, QCoreApplication.translate("ResourceSavingForm", u"Yes + to Disk", None))

#if QT_CONFIG(tooltip)
        self.FullPrecisionLabel.setToolTip(QCoreApplication.translate("ResourceSavingForm", u"<html><head/><body><p>Generally speaking, this should only ever be used if you cannot train the model without it, this degrades quality a lot</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.FullPrecisionLabel.setText(QCoreApplication.translate("ResourceSavingForm", u"Full Precision:", None))
        self.FullPrecisionSelector.setItemText(0, QCoreApplication.translate("ResourceSavingForm", u"Default", None))
        self.FullPrecisionSelector.setItemText(1, QCoreApplication.translate("ResourceSavingForm", u"BF16", None))
        self.FullPrecisionSelector.setItemText(2, QCoreApplication.translate("ResourceSavingForm", u"FP16", None))

#if QT_CONFIG(tooltip)
        self.FullPrecisionSelector.setToolTip(QCoreApplication.translate("ResourceSavingForm", u"<html><head/><body><p>Generally speaking, this should only ever be used if you cannot train the model without it, this degrades quality a lot</p></body></html>", None))
#endif // QT_CONFIG(tooltip)
        self.FP8Label.setText(QCoreApplication.translate("ResourceSavingForm", u"FP8:", None))
        self.FP8Selector.setItemText(0, QCoreApplication.translate("ResourceSavingForm", u"None", None))
        self.FP8Selector.setItemText(1, QCoreApplication.translate("ResourceSavingForm", u"Base Model (Unet + Text Encoder)", None))
        self.FP8Selector.setItemText(2, QCoreApplication.translate("ResourceSavingForm", u"Unet Only", None))

        self.MixedPrecisionLabel.setText(QCoreApplication.translate("ResourceSavingForm", u"Mixed Precision:", None))
        self.MixedPrecisionSelector.setItemText(0, QCoreApplication.translate("ResourceSavingForm", u"BF16", None))
        self.MixedPrecisionSelector.setItemText(1, QCoreApplication.translate("ResourceSavingForm", u"FP16", None))
        self.MixedPrecisionSelector.setItemText(2, QCoreApplication.translate("ResourceSavingForm", u"None", None))

        self.CacheTextEncoderLabel.setText(QCoreApplication.translate("ResourceSavingForm", u"Cache TE:", None))
        self.CacheTextEncoderSelector.setItemText(0, QCoreApplication.translate("ResourceSavingForm", u"None", None))
        self.CacheTextEncoderSelector.setItemText(1, QCoreApplication.translate("ResourceSavingForm", u"Yes", None))
        self.CacheTextEncoderSelector.setItemText(2, QCoreApplication.translate("ResourceSavingForm", u"Yes + to Disk", None))

        self.MemoryEffectiveAttentionEnable.setText(QCoreApplication.translate("ResourceSavingForm", u"Memory Effective Attention", None))
        self.GradientCheckpointingEnable.setText(QCoreApplication.translate("ResourceSavingForm", u"Gradient Checkpointing", None))
        self.GradientAccumulationStepsLabel.setText(QCoreApplication.translate("ResourceSavingForm", u"Gradient Accumulation Steps:", None))
        self.FusedBackwardsPassEnable.setText(QCoreApplication.translate("ResourceSavingForm", u"Fused Backwards Pass", None))
        self.SdpaEnable.setText(QCoreApplication.translate("ResourceSavingForm", u"sdpa", None))
    # retranslateUi

