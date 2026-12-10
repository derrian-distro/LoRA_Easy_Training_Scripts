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
    QHBoxLayout, QLabel, QSizePolicy, QSpinBox,
    QWidget)

from Replacers.ComboBox import ComboBox
from Replacers.SpinBox import SpinBox

class Ui_ResourceSavingForm(object):
    def setupUi(self, ResourceSavingForm):
        if not ResourceSavingForm.objectName():
            ResourceSavingForm.setObjectName(u"ResourceSavingForm")
        ResourceSavingForm.resize(753, 216)
        self.horizontalLayout = QHBoxLayout(ResourceSavingForm)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.formLayout = QFormLayout()
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setLabelAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.formLayout.setFormAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTop|Qt.AlignmentFlag.AlignTrailing)
        self.BlocksToSwapEnable = QCheckBox(ResourceSavingForm)
        self.BlocksToSwapEnable.setObjectName(u"BlocksToSwapEnable")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.BlocksToSwapEnable)

        self.BlocksToSwapInput = SpinBox(ResourceSavingForm)
        self.BlocksToSwapInput.setObjectName(u"BlocksToSwapInput")
        self.BlocksToSwapInput.setEnabled(False)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.BlocksToSwapInput.sizePolicy().hasHeightForWidth())
        self.BlocksToSwapInput.setSizePolicy(sizePolicy)
        self.BlocksToSwapInput.setMinimum(1)
        self.BlocksToSwapInput.setMaximum(999)

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.BlocksToSwapInput)

        self.TextEncoderBatchSizeEnable = QCheckBox(ResourceSavingForm)
        self.TextEncoderBatchSizeEnable.setObjectName(u"TextEncoderBatchSizeEnable")

        self.formLayout.setWidget(5, QFormLayout.ItemRole.LabelRole, self.TextEncoderBatchSizeEnable)

        self.TextEncoderBatchSizeInput = QSpinBox(ResourceSavingForm)
        self.TextEncoderBatchSizeInput.setObjectName(u"TextEncoderBatchSizeInput")
        self.TextEncoderBatchSizeInput.setEnabled(False)
        sizePolicy.setHeightForWidth(self.TextEncoderBatchSizeInput.sizePolicy().hasHeightForWidth())
        self.TextEncoderBatchSizeInput.setSizePolicy(sizePolicy)
        self.TextEncoderBatchSizeInput.setMinimum(1)
        self.TextEncoderBatchSizeInput.setMaximum(999)

        self.formLayout.setWidget(5, QFormLayout.ItemRole.FieldRole, self.TextEncoderBatchSizeInput)

        self.QwenImageVae2dEnable = QCheckBox(ResourceSavingForm)
        self.QwenImageVae2dEnable.setObjectName(u"QwenImageVae2dEnable")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.SpanningRole, self.QwenImageVae2dEnable)

        self.VaeDisableCacheEnable = QCheckBox(ResourceSavingForm)
        self.VaeDisableCacheEnable.setObjectName(u"VaeDisableCacheEnable")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.SpanningRole, self.VaeDisableCacheEnable)

        self.VaeChunkSizeInput = SpinBox(ResourceSavingForm)
        self.VaeChunkSizeInput.setObjectName(u"VaeChunkSizeInput")
        self.VaeChunkSizeInput.setEnabled(False)
        sizePolicy.setHeightForWidth(self.VaeChunkSizeInput.sizePolicy().hasHeightForWidth())
        self.VaeChunkSizeInput.setSizePolicy(sizePolicy)
        self.VaeChunkSizeInput.setMaximum(999)
        self.VaeChunkSizeInput.setValue(16)

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.VaeChunkSizeInput)

        self.VaeChunkSizeEnable = QCheckBox(ResourceSavingForm)
        self.VaeChunkSizeEnable.setObjectName(u"VaeChunkSizeEnable")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.VaeChunkSizeEnable)

        self.AttentionModeSelector = ComboBox(ResourceSavingForm)
        self.AttentionModeSelector.addItem("")
        self.AttentionModeSelector.addItem("")
        self.AttentionModeSelector.addItem("")
        self.AttentionModeSelector.addItem("")
        self.AttentionModeSelector.setObjectName(u"AttentionModeSelector")
        self.AttentionModeSelector.setEnabled(True)
        sizePolicy.setHeightForWidth(self.AttentionModeSelector.sizePolicy().hasHeightForWidth())
        self.AttentionModeSelector.setSizePolicy(sizePolicy)

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.AttentionModeSelector)

        self.AttentionModeLabel = QLabel(ResourceSavingForm)
        self.AttentionModeLabel.setObjectName(u"AttentionModeLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.AttentionModeLabel)


        self.horizontalLayout.addLayout(self.formLayout)

        self.formLayout_2 = QFormLayout()
        self.formLayout_2.setObjectName(u"formLayout_2")
        self.formLayout_2.setLabelAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.GradientCheckpointingEnable = QCheckBox(ResourceSavingForm)
        self.GradientCheckpointingEnable.setObjectName(u"GradientCheckpointingEnable")

        self.formLayout_2.setWidget(1, QFormLayout.ItemRole.SpanningRole, self.GradientCheckpointingEnable)

        self.FullBf16TrainingEnable = QCheckBox(ResourceSavingForm)
        self.FullBf16TrainingEnable.setObjectName(u"FullBf16TrainingEnable")

        self.formLayout_2.setWidget(2, QFormLayout.ItemRole.SpanningRole, self.FullBf16TrainingEnable)

        self.CacheLatentsLabel = QLabel(ResourceSavingForm)
        self.CacheLatentsLabel.setObjectName(u"CacheLatentsLabel")

        self.formLayout_2.setWidget(3, QFormLayout.ItemRole.LabelRole, self.CacheLatentsLabel)

        self.CacheLatentsSelector = ComboBox(ResourceSavingForm)
        self.CacheLatentsSelector.addItem("")
        self.CacheLatentsSelector.addItem("")
        self.CacheLatentsSelector.addItem("")
        self.CacheLatentsSelector.setObjectName(u"CacheLatentsSelector")
        sizePolicy.setHeightForWidth(self.CacheLatentsSelector.sizePolicy().hasHeightForWidth())
        self.CacheLatentsSelector.setSizePolicy(sizePolicy)

        self.formLayout_2.setWidget(3, QFormLayout.ItemRole.FieldRole, self.CacheLatentsSelector)

        self.CacheTextEncoderLabel = QLabel(ResourceSavingForm)
        self.CacheTextEncoderLabel.setObjectName(u"CacheTextEncoderLabel")

        self.formLayout_2.setWidget(4, QFormLayout.ItemRole.LabelRole, self.CacheTextEncoderLabel)

        self.CacheTextEncoderSelector = QComboBox(ResourceSavingForm)
        self.CacheTextEncoderSelector.addItem("")
        self.CacheTextEncoderSelector.addItem("")
        self.CacheTextEncoderSelector.addItem("")
        self.CacheTextEncoderSelector.setObjectName(u"CacheTextEncoderSelector")
        sizePolicy.setHeightForWidth(self.CacheTextEncoderSelector.sizePolicy().hasHeightForWidth())
        self.CacheTextEncoderSelector.setSizePolicy(sizePolicy)

        self.formLayout_2.setWidget(4, QFormLayout.ItemRole.FieldRole, self.CacheTextEncoderSelector)

        self.GradientAccumulationStepsLabel = QLabel(ResourceSavingForm)
        self.GradientAccumulationStepsLabel.setObjectName(u"GradientAccumulationStepsLabel")

        self.formLayout_2.setWidget(5, QFormLayout.ItemRole.LabelRole, self.GradientAccumulationStepsLabel)

        self.GradientAccumulationStepsInput = SpinBox(ResourceSavingForm)
        self.GradientAccumulationStepsInput.setObjectName(u"GradientAccumulationStepsInput")
        sizePolicy.setHeightForWidth(self.GradientAccumulationStepsInput.sizePolicy().hasHeightForWidth())
        self.GradientAccumulationStepsInput.setSizePolicy(sizePolicy)
        self.GradientAccumulationStepsInput.setMinimum(1)

        self.formLayout_2.setWidget(5, QFormLayout.ItemRole.FieldRole, self.GradientAccumulationStepsInput)

        self.SplitAttentionEnable = QCheckBox(ResourceSavingForm)
        self.SplitAttentionEnable.setObjectName(u"SplitAttentionEnable")

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.SpanningRole, self.SplitAttentionEnable)


        self.horizontalLayout.addLayout(self.formLayout_2)


        self.retranslateUi(ResourceSavingForm)

        QMetaObject.connectSlotsByName(ResourceSavingForm)
    # setupUi

    def retranslateUi(self, ResourceSavingForm):
        ResourceSavingForm.setWindowTitle(QCoreApplication.translate("ResourceSavingForm", u"Form", None))
        self.BlocksToSwapEnable.setText(QCoreApplication.translate("ResourceSavingForm", u"Blocks To Swap:", None))
        self.TextEncoderBatchSizeEnable.setText(QCoreApplication.translate("ResourceSavingForm", u"TE Batch Size:", None))
        self.QwenImageVae2dEnable.setText(QCoreApplication.translate("ResourceSavingForm", u"2D VAE", None))
        self.VaeDisableCacheEnable.setText(QCoreApplication.translate("ResourceSavingForm", u"Disable VAE Cache", None))
        self.VaeChunkSizeEnable.setText(QCoreApplication.translate("ResourceSavingForm", u"VAE Chunk Size:", None))
        self.AttentionModeSelector.setItemText(0, QCoreApplication.translate("ResourceSavingForm", u"Torch", None))
        self.AttentionModeSelector.setItemText(1, QCoreApplication.translate("ResourceSavingForm", u"Xformers", None))
        self.AttentionModeSelector.setItemText(2, QCoreApplication.translate("ResourceSavingForm", u"Flash", None))
        self.AttentionModeSelector.setItemText(3, QCoreApplication.translate("ResourceSavingForm", u"Sdpa", None))

        self.AttentionModeLabel.setText(QCoreApplication.translate("ResourceSavingForm", u"Attention Mode:", None))
        self.GradientCheckpointingEnable.setText(QCoreApplication.translate("ResourceSavingForm", u"Gradient Checkpointing", None))
        self.FullBf16TrainingEnable.setText(QCoreApplication.translate("ResourceSavingForm", u"Full BF16 Training", None))
        self.CacheLatentsLabel.setText(QCoreApplication.translate("ResourceSavingForm", u"Cache Latents:", None))
        self.CacheLatentsSelector.setItemText(0, QCoreApplication.translate("ResourceSavingForm", u"None", None))
        self.CacheLatentsSelector.setItemText(1, QCoreApplication.translate("ResourceSavingForm", u"Yes", None))
        self.CacheLatentsSelector.setItemText(2, QCoreApplication.translate("ResourceSavingForm", u"Yes + to Disk", None))

        self.CacheTextEncoderLabel.setText(QCoreApplication.translate("ResourceSavingForm", u"Cache TE:", None))
        self.CacheTextEncoderSelector.setItemText(0, QCoreApplication.translate("ResourceSavingForm", u"None", None))
        self.CacheTextEncoderSelector.setItemText(1, QCoreApplication.translate("ResourceSavingForm", u"Yes", None))
        self.CacheTextEncoderSelector.setItemText(2, QCoreApplication.translate("ResourceSavingForm", u"Yes + to Disk", None))

        self.GradientAccumulationStepsLabel.setText(QCoreApplication.translate("ResourceSavingForm", u"Gradiant Acc:", None))
        self.SplitAttentionEnable.setText(QCoreApplication.translate("ResourceSavingForm", u"Split Attention", None))
    # retranslateUi

