# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'scc2026DlqmBb.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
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
from PySide6.QtWidgets import (QApplication, QFrame, QGridLayout, QHBoxLayout,
    QLabel, QProgressBar, QPushButton, QScrollArea,
    QSizePolicy, QSpacerItem, QStackedWidget, QTextBrowser,
    QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(925, 869)
        Form.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0.5, y1:0, x2:0.5, y2:1, stop:0 rgba(11, 11, 11, 255), stop:1 rgba(73, 73, 73, 255));\n"
"color: rgb(255, 255, 255);")
        self.gridLayout = QGridLayout(Form)
        self.gridLayout.setSpacing(0)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.stackedWidget = QStackedWidget(Form)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.page = QWidget()
        self.page.setObjectName(u"page")
        self.gridLayout_2 = QGridLayout(self.page)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.label_2 = QLabel(self.page)
        self.label_2.setObjectName(u"label_2")
        font = QFont()
        font.setPointSize(25)
        font.setBold(True)
        self.label_2.setFont(font)
        self.label_2.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);\n"
"color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(224, 27, 36, 255), stop:1 rgba(51, 209, 122, 255));")
        self.label_2.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.gridLayout_2.addWidget(self.label_2, 2, 1, 1, 1)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_2.addItem(self.verticalSpacer_2, 5, 1, 1, 1)

        self.label_4 = QLabel(self.page)
        self.label_4.setObjectName(u"label_4")
        font1 = QFont()
        font1.setPointSize(62)
        self.label_4.setFont(font1)
        self.label_4.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);\n"
"color: rgb(153, 193, 241);")
        self.label_4.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout_2.addWidget(self.label_4, 3, 1, 1, 2)

        self.label_3 = QLabel(self.page)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setFont(font)
        self.label_3.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);\n"
"color: rgb(224, 27, 36);")

        self.gridLayout_2.addWidget(self.label_3, 2, 2, 1, 1)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_2.addItem(self.verticalSpacer, 0, 1, 1, 1)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_2.addItem(self.horizontalSpacer_2, 1, 3, 1, 1)

        self.label = QLabel(self.page)
        self.label.setObjectName(u"label")
        font2 = QFont()
        font2.setPointSize(40)
        font2.setWeight(QFont.ExtraLight)
        font2.setItalic(True)
        self.label.setFont(font2)
        self.label.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout_2.addWidget(self.label, 1, 1, 1, 2)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_2.addItem(self.horizontalSpacer, 1, 0, 1, 1)

        self.enter = QPushButton(self.page)
        self.enter.setObjectName(u"enter")
        font3 = QFont()
        font3.setPointSize(26)
        font3.setBold(False)
        self.enter.setFont(font3)

        self.gridLayout_2.addWidget(self.enter, 4, 1, 1, 2)

        self.stackedWidget.addWidget(self.page)
        self.page_2 = QWidget()
        self.page_2.setObjectName(u"page_2")
        self.gridLayout_3 = QGridLayout(self.page_2)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.frame = QFrame(self.page_2)
        self.frame.setObjectName(u"frame")
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_4 = QGridLayout(self.frame)
        self.gridLayout_4.setObjectName(u"gridLayout_4")
        self.gridLayout_4.setContentsMargins(0, 0, 0, -1)
        self.life = QPushButton(self.frame)
        self.life.setObjectName(u"life")
        font4 = QFont()
        font4.setPointSize(20)
        font4.setWeight(QFont.Light)
        self.life.setFont(font4)
        self.life.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")
        icon = QIcon()
        icon.addFile(u"/home/sand/.cache/scc2026/ic_heart.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.life.setIcon(icon)
        self.life.setIconSize(QSize(48, 48))

        self.gridLayout_4.addWidget(self.life, 4, 0, 1, 1)

        self.lateron = QPushButton(self.frame)
        self.lateron.setObjectName(u"lateron")
        self.lateron.setFont(font4)
        self.lateron.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")
        icon1 = QIcon()
        icon1.addFile(u"/home/sand/.cache/scc2026/Frame 103.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.lateron.setIcon(icon1)
        self.lateron.setIconSize(QSize(48, 48))

        self.gridLayout_4.addWidget(self.lateron, 6, 0, 1, 1)

        self.verticalSpacer_4 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_4.addItem(self.verticalSpacer_4, 5, 0, 1, 1)

        self.music = QPushButton(self.frame)
        self.music.setObjectName(u"music")
        self.music.setFont(font4)
        self.music.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")
        icon2 = QIcon()
        icon2.addFile(u"/home/sand/.cache/scc2026/ic_speaker.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.music.setIcon(icon2)
        self.music.setIconSize(QSize(48, 48))

        self.gridLayout_4.addWidget(self.music, 2, 0, 1, 1)

        self.renders = QPushButton(self.frame)
        self.renders.setObjectName(u"renders")
        self.renders.setFont(font4)
        self.renders.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")
        icon3 = QIcon()
        icon3.addFile(u"/home/sand/.cache/scc2026/ic_renders.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.renders.setIcon(icon3)
        self.renders.setIconSize(QSize(48, 48))

        self.gridLayout_4.addWidget(self.renders, 3, 0, 1, 1)

        self.software = QPushButton(self.frame)
        self.software.setObjectName(u"software")
        self.software.setFont(font4)
        self.software.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")
        icon4 = QIcon()
        icon4.addFile(u"/home/sand/.cache/scc2026/apps_tr.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.software.setIcon(icon4)
        self.software.setIconSize(QSize(48, 48))

        self.gridLayout_4.addWidget(self.software, 1, 0, 1, 1)

        self.frame_2 = QFrame(self.frame)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0.5, y1:0, x2:0.5, y2:1, stop:0 rgba(17, 17, 17, 255), stop:0.485437 rgba(60, 60, 60, 255), stop:0.490291 rgba(72, 72, 72, 255), stop:1 rgba(15, 15, 15, 255));")
        self.frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout = QHBoxLayout(self.frame_2)
        self.horizontalLayout.setSpacing(4)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(9, 9, 9, 9)
        self.label_6 = QLabel(self.frame_2)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setMinimumSize(QSize(64, 64))
        self.label_6.setMaximumSize(QSize(64, 64))
        self.label_6.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")
        self.label_6.setPixmap(QPixmap(u"/home/sand/.cache/scc2026/sandle (christmas).png"))
        self.label_6.setScaledContents(True)

        self.horizontalLayout.addWidget(self.label_6)

        self.label_5 = QLabel(self.frame_2)
        self.label_5.setObjectName(u"label_5")
        font5 = QFont()
        font5.setPointSize(25)
        font5.setWeight(QFont.ExtraLight)
        font5.setItalic(True)
        self.label_5.setFont(font5)
        self.label_5.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")

        self.horizontalLayout.addWidget(self.label_5)


        self.gridLayout_4.addWidget(self.frame_2, 0, 0, 1, 1)

        self.offload = QPushButton(self.frame)
        self.offload.setObjectName(u"offload")
        font6 = QFont()
        font6.setBold(False)
        self.offload.setFont(font6)
        self.offload.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0.5, y1:0, x2:0.5, y2:1, stop:0 rgba(17, 17, 17, 255), stop:0.485437 rgba(60, 60, 60, 255), stop:0.490291 rgba(72, 72, 72, 255), stop:1 rgba(15, 15, 15, 255));")

        self.gridLayout_4.addWidget(self.offload, 7, 0, 1, 1)


        self.gridLayout_3.addWidget(self.frame, 0, 0, 1, 1)

        self.stackedWidget_2 = QStackedWidget(self.page_2)
        self.stackedWidget_2.setObjectName(u"stackedWidget_2")
        self.page_3 = QWidget()
        self.page_3.setObjectName(u"page_3")
        self.gridLayout_5 = QGridLayout(self.page_3)
        self.gridLayout_5.setObjectName(u"gridLayout_5")
        self.label_7 = QLabel(self.page_3)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setFont(font5)
        self.label_7.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")
        self.label_7.setTextFormat(Qt.TextFormat.PlainText)
        self.label_7.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.gridLayout_5.addWidget(self.label_7, 0, 0, 1, 1)

        self.stackedWidget_2.addWidget(self.page_3)
        self.page_4 = QWidget()
        self.page_4.setObjectName(u"page_4")
        self.gridLayout_6 = QGridLayout(self.page_4)
        self.gridLayout_6.setSpacing(0)
        self.gridLayout_6.setObjectName(u"gridLayout_6")
        self.gridLayout_6.setContentsMargins(-1, 0, 0, 0)
        self.scrollArea = QScrollArea(self.page_4)
        self.scrollArea.setObjectName(u"scrollArea")
        self.scrollArea.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.scrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 637, 1186))
        self.gridLayout_9 = QGridLayout(self.scrollAreaWidgetContents)
        self.gridLayout_9.setObjectName(u"gridLayout_9")
        self.frame_7 = QFrame(self.scrollAreaWidgetContents)
        self.frame_7.setObjectName(u"frame_7")
        self.frame_7.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0.5, y1:0, x2:0.5, y2:1, stop:0 rgba(17, 17, 17, 255), stop:0.485437 rgba(60, 60, 60, 255), stop:0.490291 rgba(72, 72, 72, 255), stop:1 rgba(15, 15, 15, 255));")
        self.frame_7.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_7.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_12 = QGridLayout(self.frame_7)
        self.gridLayout_12.setObjectName(u"gridLayout_12")
        self.label_22 = QLabel(self.frame_7)
        self.label_22.setObjectName(u"label_22")
        font7 = QFont()
        font7.setPointSize(14)
        font7.setBold(True)
        self.label_22.setFont(font7)
        self.label_22.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")

        self.gridLayout_12.addWidget(self.label_22, 0, 1, 1, 1)

        self.label_23 = QLabel(self.frame_7)
        self.label_23.setObjectName(u"label_23")
        self.label_23.setMinimumSize(QSize(72, 72))
        self.label_23.setMaximumSize(QSize(72, 72))
        self.label_23.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")
        self.label_23.setPixmap(QPixmap(u"/home/sand/.cache/scc2026/SandName(1).png"))
        self.label_23.setScaledContents(True)

        self.gridLayout_12.addWidget(self.label_23, 0, 0, 1, 1)

        self.label_24 = QLabel(self.frame_7)
        self.label_24.setObjectName(u"label_24")
        font8 = QFont()
        font8.setFamilies([u"Adwaita Mono"])
        self.label_24.setFont(font8)
        self.label_24.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")

        self.gridLayout_12.addWidget(self.label_24, 1, 0, 1, 2)


        self.gridLayout_9.addWidget(self.frame_7, 5, 0, 1, 1)

        self.label_25 = QLabel(self.scrollAreaWidgetContents)
        self.label_25.setObjectName(u"label_25")
        font9 = QFont()
        font9.setPointSize(29)
        font9.setWeight(QFont.ExtraLight)
        font9.setItalic(True)
        self.label_25.setFont(font9)
        self.label_25.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")

        self.gridLayout_9.addWidget(self.label_25, 7, 0, 1, 1)

        self.frame_9 = QFrame(self.scrollAreaWidgetContents)
        self.frame_9.setObjectName(u"frame_9")
        self.frame_9.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0.5, y1:0, x2:0.5, y2:1, stop:0 rgba(17, 17, 17, 255), stop:0.485437 rgba(60, 60, 60, 255), stop:0.490291 rgba(72, 72, 72, 255), stop:1 rgba(15, 15, 15, 255));")
        self.frame_9.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_9.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_14 = QGridLayout(self.frame_9)
        self.gridLayout_14.setObjectName(u"gridLayout_14")
        self.label_29 = QLabel(self.frame_9)
        self.label_29.setObjectName(u"label_29")
        self.label_29.setFont(font7)
        self.label_29.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")

        self.gridLayout_14.addWidget(self.label_29, 0, 1, 1, 1)

        self.label_30 = QLabel(self.frame_9)
        self.label_30.setObjectName(u"label_30")
        self.label_30.setMinimumSize(QSize(72, 72))
        self.label_30.setMaximumSize(QSize(72, 72))
        self.label_30.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")
        self.label_30.setPixmap(QPixmap(u"../../../../../home/sand/.cache/scc2026/diginum.png"))
        self.label_30.setScaledContents(True)

        self.gridLayout_14.addWidget(self.label_30, 0, 0, 1, 1)

        self.label_31 = QLabel(self.frame_9)
        self.label_31.setObjectName(u"label_31")
        self.label_31.setFont(font8)
        self.label_31.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")

        self.gridLayout_14.addWidget(self.label_31, 1, 0, 1, 2)


        self.gridLayout_9.addWidget(self.frame_9, 9, 0, 1, 1)

        self.frame_8 = QFrame(self.scrollAreaWidgetContents)
        self.frame_8.setObjectName(u"frame_8")
        self.frame_8.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0.5, y1:0, x2:0.5, y2:1, stop:0 rgba(17, 17, 17, 255), stop:0.485437 rgba(60, 60, 60, 255), stop:0.490291 rgba(72, 72, 72, 255), stop:1 rgba(15, 15, 15, 255));")
        self.frame_8.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_8.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_13 = QGridLayout(self.frame_8)
        self.gridLayout_13.setObjectName(u"gridLayout_13")
        self.label_26 = QLabel(self.frame_8)
        self.label_26.setObjectName(u"label_26")
        self.label_26.setFont(font7)
        self.label_26.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")

        self.gridLayout_13.addWidget(self.label_26, 0, 1, 1, 1)

        self.label_27 = QLabel(self.frame_8)
        self.label_27.setObjectName(u"label_27")
        self.label_27.setMinimumSize(QSize(72, 72))
        self.label_27.setMaximumSize(QSize(72, 72))
        self.label_27.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")
        self.label_27.setPixmap(QPixmap(u"../../../../../home/sand/.cache/scc2026/sanddice.png"))
        self.label_27.setScaledContents(True)

        self.gridLayout_13.addWidget(self.label_27, 0, 0, 1, 1)

        self.label_28 = QLabel(self.frame_8)
        self.label_28.setObjectName(u"label_28")
        self.label_28.setFont(font8)
        self.label_28.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")

        self.gridLayout_13.addWidget(self.label_28, 1, 0, 1, 2)


        self.gridLayout_9.addWidget(self.frame_8, 8, 0, 1, 1)

        self.label_15 = QLabel(self.scrollAreaWidgetContents)
        self.label_15.setObjectName(u"label_15")
        self.label_15.setFont(font9)
        self.label_15.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")

        self.gridLayout_9.addWidget(self.label_15, 3, 0, 1, 1)

        self.frame_10 = QFrame(self.scrollAreaWidgetContents)
        self.frame_10.setObjectName(u"frame_10")
        self.frame_10.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0.5, y1:0, x2:0.5, y2:1, stop:0 rgba(17, 17, 17, 255), stop:0.485437 rgba(60, 60, 60, 255), stop:0.490291 rgba(72, 72, 72, 255), stop:1 rgba(15, 15, 15, 255));")
        self.frame_10.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_10.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_15 = QGridLayout(self.frame_10)
        self.gridLayout_15.setObjectName(u"gridLayout_15")
        self.label_34 = QLabel(self.frame_10)
        self.label_34.setObjectName(u"label_34")
        self.label_34.setFont(font8)
        self.label_34.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")

        self.gridLayout_15.addWidget(self.label_34, 1, 0, 1, 2)

        self.label_33 = QLabel(self.frame_10)
        self.label_33.setObjectName(u"label_33")
        self.label_33.setMinimumSize(QSize(72, 72))
        self.label_33.setMaximumSize(QSize(72, 72))
        self.label_33.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")
        self.label_33.setPixmap(QPixmap(u"../../../../../home/sand/.cache/scc2026/mintedit.png"))
        self.label_33.setScaledContents(True)

        self.gridLayout_15.addWidget(self.label_33, 0, 0, 1, 1)

        self.label_32 = QLabel(self.frame_10)
        self.label_32.setObjectName(u"label_32")
        self.label_32.setFont(font7)
        self.label_32.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")

        self.gridLayout_15.addWidget(self.label_32, 0, 1, 1, 1)

        self.label_19 = QLabel(self.frame_10)
        self.label_19.setObjectName(u"label_19")
        self.label_19.setStyleSheet(u"background-color: 0")
        self.label_19.setTextFormat(Qt.TextFormat.MarkdownText)

        self.gridLayout_15.addWidget(self.label_19, 2, 0, 1, 2)


        self.gridLayout_9.addWidget(self.frame_10, 10, 0, 1, 1)

        self.label_8 = QLabel(self.scrollAreaWidgetContents)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setFont(font9)
        self.label_8.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")

        self.gridLayout_9.addWidget(self.label_8, 0, 0, 1, 1)

        self.frame_5 = QFrame(self.scrollAreaWidgetContents)
        self.frame_5.setObjectName(u"frame_5")
        self.frame_5.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0.5, y1:0, x2:0.5, y2:1, stop:0 rgba(17, 17, 17, 255), stop:0.485437 rgba(60, 60, 60, 255), stop:0.490291 rgba(72, 72, 72, 255), stop:1 rgba(15, 15, 15, 255));")
        self.frame_5.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_5.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_10 = QGridLayout(self.frame_5)
        self.gridLayout_10.setObjectName(u"gridLayout_10")
        self.label_16 = QLabel(self.frame_5)
        self.label_16.setObjectName(u"label_16")
        self.label_16.setFont(font7)
        self.label_16.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")

        self.gridLayout_10.addWidget(self.label_16, 0, 1, 1, 1)

        self.label_17 = QLabel(self.frame_5)
        self.label_17.setObjectName(u"label_17")
        self.label_17.setMinimumSize(QSize(72, 72))
        self.label_17.setMaximumSize(QSize(72, 72))
        self.label_17.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")
        self.label_17.setPixmap(QPixmap(u"../../../../../home/sand/.cache/scc2026/sandkey.png"))
        self.label_17.setScaledContents(True)

        self.gridLayout_10.addWidget(self.label_17, 0, 0, 1, 1)

        self.label_18 = QLabel(self.frame_5)
        self.label_18.setObjectName(u"label_18")
        self.label_18.setFont(font8)
        self.label_18.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")

        self.gridLayout_10.addWidget(self.label_18, 1, 0, 1, 2)


        self.gridLayout_9.addWidget(self.frame_5, 4, 0, 1, 1)

        self.frame_4 = QFrame(self.scrollAreaWidgetContents)
        self.frame_4.setObjectName(u"frame_4")
        self.frame_4.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0.5, y1:0, x2:0.5, y2:1, stop:0 rgba(17, 17, 17, 255), stop:0.485437 rgba(60, 60, 60, 255), stop:0.490291 rgba(72, 72, 72, 255), stop:1 rgba(15, 15, 15, 255));")
        self.frame_4.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_4.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_8 = QGridLayout(self.frame_4)
        self.gridLayout_8.setObjectName(u"gridLayout_8")
        self.label_12 = QLabel(self.frame_4)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setFont(font7)
        self.label_12.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")

        self.gridLayout_8.addWidget(self.label_12, 0, 1, 1, 1)

        self.label_13 = QLabel(self.frame_4)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setMinimumSize(QSize(72, 72))
        self.label_13.setMaximumSize(QSize(72, 72))
        self.label_13.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")
        self.label_13.setPixmap(QPixmap(u"/home/sand/.cache/scc2026/Blokes.png"))
        self.label_13.setScaledContents(True)

        self.gridLayout_8.addWidget(self.label_13, 0, 0, 1, 1)

        self.label_14 = QLabel(self.frame_4)
        self.label_14.setObjectName(u"label_14")
        self.label_14.setFont(font8)
        self.label_14.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")

        self.gridLayout_8.addWidget(self.label_14, 1, 0, 1, 2)


        self.gridLayout_9.addWidget(self.frame_4, 2, 0, 1, 1)

        self.frame_3 = QFrame(self.scrollAreaWidgetContents)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0.5, y1:0, x2:0.5, y2:1, stop:0 rgba(17, 17, 17, 255), stop:0.485437 rgba(60, 60, 60, 255), stop:0.490291 rgba(72, 72, 72, 255), stop:1 rgba(15, 15, 15, 255));")
        self.frame_3.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_3.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_7 = QGridLayout(self.frame_3)
        self.gridLayout_7.setObjectName(u"gridLayout_7")
        self.label_10 = QLabel(self.frame_3)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setFont(font7)
        self.label_10.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")

        self.gridLayout_7.addWidget(self.label_10, 0, 1, 1, 1)

        self.label_9 = QLabel(self.frame_3)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setMinimumSize(QSize(72, 72))
        self.label_9.setMaximumSize(QSize(72, 72))
        self.label_9.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")
        self.label_9.setPixmap(QPixmap(u"/home/sand/.cache/scc2026/sandchroma.png"))
        self.label_9.setScaledContents(True)

        self.gridLayout_7.addWidget(self.label_9, 0, 0, 1, 1)

        self.label_11 = QLabel(self.frame_3)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setFont(font8)
        self.label_11.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")

        self.gridLayout_7.addWidget(self.label_11, 1, 0, 1, 2)


        self.gridLayout_9.addWidget(self.frame_3, 1, 0, 1, 1)

        self.verticalSpacer_3 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_9.addItem(self.verticalSpacer_3, 6, 0, 1, 1)

        self.label_20 = QLabel(self.scrollAreaWidgetContents)
        self.label_20.setObjectName(u"label_20")
        self.label_20.setStyleSheet(u"background-color: 0")
        self.label_20.setTextFormat(Qt.TextFormat.MarkdownText)
        self.label_20.setOpenExternalLinks(True)

        self.gridLayout_9.addWidget(self.label_20, 11, 0, 1, 1)

        self.scrollArea.setWidget(self.scrollAreaWidgetContents)

        self.gridLayout_6.addWidget(self.scrollArea, 4, 0, 1, 1)

        self.stackedWidget_2.addWidget(self.page_4)
        self.page_5 = QWidget()
        self.page_5.setObjectName(u"page_5")
        self.gridLayout_11 = QGridLayout(self.page_5)
        self.gridLayout_11.setObjectName(u"gridLayout_11")
        self.label_21 = QLabel(self.page_5)
        self.label_21.setObjectName(u"label_21")
        self.label_21.setFont(font5)
        self.label_21.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")
        self.label_21.setTextFormat(Qt.TextFormat.PlainText)
        self.label_21.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.gridLayout_11.addWidget(self.label_21, 0, 0, 1, 1)

        self.frame_6 = QFrame(self.page_5)
        self.frame_6.setObjectName(u"frame_6")
        self.frame_6.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0.5, y1:0, x2:0.5, y2:1, stop:0 rgba(87, 75, 16, 255), stop:1 rgba(0, 0, 0, 255));")
        self.frame_6.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_6.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_16 = QGridLayout(self.frame_6)
        self.gridLayout_16.setObjectName(u"gridLayout_16")
        self.label_35 = QLabel(self.frame_6)
        self.label_35.setObjectName(u"label_35")
        self.label_35.setMinimumSize(QSize(351, 351))
        self.label_35.setMaximumSize(QSize(351, 351))
        self.label_35.setPixmap(QPixmap(u"/home/sand/.cache/scc2026/Lemonde.jpg"))
        self.label_35.setScaledContents(True)

        self.gridLayout_16.addWidget(self.label_35, 0, 0, 1, 1)

        self.label_36 = QLabel(self.frame_6)
        self.label_36.setObjectName(u"label_36")
        self.label_36.setStyleSheet(u"background-color: 0")
        self.label_36.setTextFormat(Qt.TextFormat.MarkdownText)
        self.label_36.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout_16.addWidget(self.label_36, 0, 1, 1, 1)


        self.gridLayout_11.addWidget(self.frame_6, 1, 0, 1, 1)

        self.verticalSpacer_5 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_11.addItem(self.verticalSpacer_5, 3, 0, 1, 1)

        self.frame_11 = QFrame(self.page_5)
        self.frame_11.setObjectName(u"frame_11")
        self.frame_11.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0.5, y1:0, x2:0.5, y2:1, stop:0 rgba(20, 43, 108, 255), stop:1 rgba(0, 0, 0, 255));")
        self.frame_11.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_11.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_17 = QGridLayout(self.frame_11)
        self.gridLayout_17.setObjectName(u"gridLayout_17")
        self.progressBar = QProgressBar(self.frame_11)
        self.progressBar.setObjectName(u"progressBar")
        self.progressBar.setMaximum(30)
        self.progressBar.setValue(13)

        self.gridLayout_17.addWidget(self.progressBar, 1, 1, 1, 1)

        self.label_37 = QLabel(self.frame_11)
        self.label_37.setObjectName(u"label_37")
        self.label_37.setMinimumSize(QSize(351, 351))
        self.label_37.setMaximumSize(QSize(351, 351))
        self.label_37.setPixmap(QPixmap(u"/home/sand/.cache/scc2026/sandTestMix.jpg"))
        self.label_37.setScaledContents(True)

        self.gridLayout_17.addWidget(self.label_37, 0, 0, 1, 1)

        self.label_39 = QLabel(self.frame_11)
        self.label_39.setObjectName(u"label_39")
        font10 = QFont()
        font10.setItalic(True)
        self.label_39.setFont(font10)
        self.label_39.setStyleSheet(u"background-color: 0")

        self.gridLayout_17.addWidget(self.label_39, 1, 0, 1, 1)

        self.label_38 = QLabel(self.frame_11)
        self.label_38.setObjectName(u"label_38")
        self.label_38.setStyleSheet(u"background-color: 0")
        self.label_38.setTextFormat(Qt.TextFormat.MarkdownText)
        self.label_38.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout_17.addWidget(self.label_38, 0, 1, 1, 1)


        self.gridLayout_11.addWidget(self.frame_11, 2, 0, 1, 1)

        self.stackedWidget_2.addWidget(self.page_5)
        self.page_6 = QWidget()
        self.page_6.setObjectName(u"page_6")
        self.gridLayout_18 = QGridLayout(self.page_6)
        self.gridLayout_18.setObjectName(u"gridLayout_18")
        self.scrollArea_2 = QScrollArea(self.page_6)
        self.scrollArea_2.setObjectName(u"scrollArea_2")
        self.scrollArea_2.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.scrollArea_2.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.scrollArea_2.setWidgetResizable(True)
        self.scrollAreaWidgetContents_2 = QWidget()
        self.scrollAreaWidgetContents_2.setObjectName(u"scrollAreaWidgetContents_2")
        self.scrollAreaWidgetContents_2.setGeometry(QRect(0, 0, 628, 3246))
        self.gridLayout_19 = QGridLayout(self.scrollAreaWidgetContents_2)
        self.gridLayout_19.setObjectName(u"gridLayout_19")
        self.label_49 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_49.setObjectName(u"label_49")
        font11 = QFont()
        font11.setPointSize(17)
        font11.setWeight(QFont.ExtraLight)
        font11.setItalic(True)
        self.label_49.setFont(font11)
        self.label_49.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")
        self.label_49.setTextFormat(Qt.TextFormat.PlainText)
        self.label_49.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.gridLayout_19.addWidget(self.label_49, 12, 0, 1, 1)

        self.label_47 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_47.setObjectName(u"label_47")
        self.label_47.setMinimumSize(QSize(605, 340))
        self.label_47.setMaximumSize(QSize(605, 340))
        self.label_47.setPixmap(QPixmap(u"../../../.cache/scc2026/IMG_27_09_2026_16_25_0.png"))
        self.label_47.setScaledContents(True)

        self.gridLayout_19.addWidget(self.label_47, 11, 0, 1, 1)

        self.label_46 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_46.setObjectName(u"label_46")
        self.label_46.setMinimumSize(QSize(605, 340))
        self.label_46.setMaximumSize(QSize(605, 340))
        self.label_46.setPixmap(QPixmap(u"../../../.cache/scc2026/IMG_27_09_2026_16_26_24.png"))
        self.label_46.setScaledContents(True)

        self.gridLayout_19.addWidget(self.label_46, 9, 0, 1, 1)

        self.label_43 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_43.setObjectName(u"label_43")
        self.label_43.setMinimumSize(QSize(605, 340))
        self.label_43.setMaximumSize(QSize(605, 340))
        self.label_43.setPixmap(QPixmap(u"../../../.cache/scc2026/IMG_27_09_2026_16_27_25.png"))
        self.label_43.setScaledContents(True)

        self.gridLayout_19.addWidget(self.label_43, 5, 0, 1, 1)

        self.verticalSpacer_6 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_19.addItem(self.verticalSpacer_6, 16, 0, 1, 1)

        self.label_44 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_44.setObjectName(u"label_44")
        self.label_44.setMinimumSize(QSize(605, 340))
        self.label_44.setMaximumSize(QSize(605, 340))
        self.label_44.setPixmap(QPixmap(u"../../../.cache/scc2026/IMG_27_09_2026_16_27_12.png"))
        self.label_44.setScaledContents(True)

        self.gridLayout_19.addWidget(self.label_44, 6, 0, 1, 1)

        self.label_48 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_48.setObjectName(u"label_48")
        self.label_48.setFont(font11)
        self.label_48.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")
        self.label_48.setTextFormat(Qt.TextFormat.PlainText)
        self.label_48.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.gridLayout_19.addWidget(self.label_48, 1, 0, 1, 1)

        self.label_50 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_50.setObjectName(u"label_50")
        self.label_50.setMinimumSize(QSize(605, 340))
        self.label_50.setMaximumSize(QSize(605, 340))
        self.label_50.setPixmap(QPixmap(u"../../../.cache/scc2026/Screenshot_20260928_213028.png"))
        self.label_50.setScaledContents(True)

        self.gridLayout_19.addWidget(self.label_50, 14, 0, 1, 1)

        self.label_41 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_41.setObjectName(u"label_41")
        self.label_41.setMinimumSize(QSize(605, 340))
        self.label_41.setMaximumSize(QSize(605, 340))
        self.label_41.setPixmap(QPixmap(u"../../../.cache/scc2026/IMG_27_09_2026_16_27_58.png"))
        self.label_41.setScaledContents(True)

        self.gridLayout_19.addWidget(self.label_41, 2, 0, 1, 1)

        self.label_42 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_42.setObjectName(u"label_42")
        self.label_42.setMinimumSize(QSize(605, 340))
        self.label_42.setMaximumSize(QSize(605, 340))
        self.label_42.setPixmap(QPixmap(u"../../../.cache/scc2026/IMG_27_09_2026_16_27_48.png"))
        self.label_42.setScaledContents(True)

        self.gridLayout_19.addWidget(self.label_42, 3, 0, 1, 1)

        self.label_45 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_45.setObjectName(u"label_45")
        self.label_45.setMinimumSize(QSize(605, 340))
        self.label_45.setMaximumSize(QSize(605, 340))
        self.label_45.setPixmap(QPixmap(u"../../../.cache/scc2026/IMG_27_09_2026_16_25_32.png"))
        self.label_45.setScaledContents(True)

        self.gridLayout_19.addWidget(self.label_45, 8, 0, 1, 1)

        self.label_40 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_40.setObjectName(u"label_40")
        self.label_40.setFont(font5)
        self.label_40.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")
        self.label_40.setTextFormat(Qt.TextFormat.PlainText)
        self.label_40.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.gridLayout_19.addWidget(self.label_40, 0, 0, 1, 1)

        self.label_51 = QLabel(self.scrollAreaWidgetContents_2)
        self.label_51.setObjectName(u"label_51")
        self.label_51.setMinimumSize(QSize(605, 340))
        self.label_51.setMaximumSize(QSize(605, 340))
        self.label_51.setPixmap(QPixmap(u"../../../.cache/scc2026/Screenshot_20260928_212937.png"))
        self.label_51.setScaledContents(True)

        self.gridLayout_19.addWidget(self.label_51, 13, 0, 1, 1)

        self.scrollArea_2.setWidget(self.scrollAreaWidgetContents_2)

        self.gridLayout_18.addWidget(self.scrollArea_2, 3, 0, 1, 1)

        self.stackedWidget_2.addWidget(self.page_6)
        self.page_7 = QWidget()
        self.page_7.setObjectName(u"page_7")
        self.gridLayout_20 = QGridLayout(self.page_7)
        self.gridLayout_20.setObjectName(u"gridLayout_20")
        self.label_53 = QLabel(self.page_7)
        self.label_53.setObjectName(u"label_53")
        self.label_53.setFont(font11)
        self.label_53.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")
        self.label_53.setTextFormat(Qt.TextFormat.PlainText)
        self.label_53.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.gridLayout_20.addWidget(self.label_53, 1, 0, 1, 1)

        self.label_52 = QLabel(self.page_7)
        self.label_52.setObjectName(u"label_52")
        self.label_52.setFont(font5)
        self.label_52.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")
        self.label_52.setTextFormat(Qt.TextFormat.PlainText)
        self.label_52.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.gridLayout_20.addWidget(self.label_52, 0, 0, 1, 1)

        self.verticalSpacer_7 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_20.addItem(self.verticalSpacer_7, 2, 0, 1, 1)

        self.stackedWidget_2.addWidget(self.page_7)
        self.page_8 = QWidget()
        self.page_8.setObjectName(u"page_8")
        self.gridLayout_21 = QGridLayout(self.page_8)
        self.gridLayout_21.setObjectName(u"gridLayout_21")
        self.label_54 = QLabel(self.page_8)
        self.label_54.setObjectName(u"label_54")
        self.label_54.setFont(font5)
        self.label_54.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")
        self.label_54.setTextFormat(Qt.TextFormat.PlainText)
        self.label_54.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.gridLayout_21.addWidget(self.label_54, 0, 0, 1, 1)

        self.textBrowser = QTextBrowser(self.page_8)
        self.textBrowser.setObjectName(u"textBrowser")

        self.gridLayout_21.addWidget(self.textBrowser, 1, 0, 1, 1)

        self.label_55 = QLabel(self.page_8)
        self.label_55.setObjectName(u"label_55")
        self.label_55.setStyleSheet(u"background-color: rgba(0, 0, 0, 0);")
        self.label_55.setTextFormat(Qt.TextFormat.MarkdownText)

        self.gridLayout_21.addWidget(self.label_55, 2, 0, 1, 1)

        self.stackedWidget_2.addWidget(self.page_8)

        self.gridLayout_3.addWidget(self.stackedWidget_2, 0, 1, 1, 1)

        self.stackedWidget.addWidget(self.page_2)

        self.gridLayout.addWidget(self.stackedWidget, 0, 0, 1, 1)


        self.retranslateUi(Form)

        self.stackedWidget.setCurrentIndex(0)
        self.stackedWidget_2.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"Christmas", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"2026", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"Cracker", None))
        self.label.setText(QCoreApplication.translate("Form", u"sandpotnoodles", None))
        self.enter.setText(QCoreApplication.translate("Form", u"\U0001f440 Let's have a look!", None))
        self.life.setText(QCoreApplication.translate("Form", u"My Life?", None))
        self.lateron.setText(QCoreApplication.translate("Form", u"2027", None))
        self.music.setText(QCoreApplication.translate("Form", u"Music", None))
        self.renders.setText(QCoreApplication.translate("Form", u"Renders", None))
        self.software.setText(QCoreApplication.translate("Form", u"Software", None))
        self.label_6.setText("")
        self.label_5.setText(QCoreApplication.translate("Form", u"SCC2026", None))
        self.offload.setText(QCoreApplication.translate("Form", u"Offload", None))
        self.label_7.setText(QCoreApplication.translate("Form", u"It's been a good year for me!!", None))
        self.label_22.setText(QCoreApplication.translate("Form", u"SandName", None))
        self.label_23.setText("")
        self.label_24.setText(QCoreApplication.translate("Form", u"Made a batch-renaming app, then forgot about it for a while\n"
" and now I plan on releasing it this mounth", None))
        self.label_25.setText(QCoreApplication.translate("Form", u"...Then I learned C++...", None))
        self.label_29.setText(QCoreApplication.translate("Form", u"Diginum (C++)", None))
        self.label_30.setText("")
        self.label_31.setText(QCoreApplication.translate("Form", u"Then Diginum was next\n"
"It was pretty much the same", None))
        self.label_26.setText(QCoreApplication.translate("Form", u"SandDice (C++)", None))
        self.label_27.setText("")
        self.label_28.setText(QCoreApplication.translate("Form", u"First I rewrote SandDice\n"
"And honestly made it 10x better", None))
        self.label_15.setText(QCoreApplication.translate("Form", u"But this year I...", None))
        self.label_34.setText(QCoreApplication.translate("Form", u"Then I made a text editor that I had not already made before", None))
        self.label_33.setText("")
        self.label_32.setText(QCoreApplication.translate("Form", u"MintEdit", None))
        self.label_19.setText(QCoreApplication.translate("Form", u"**Fun fact:** This was originially made in Python before I re-wrote it in C++", None))
        self.label_8.setText(QCoreApplication.translate("Form", u"Coming Soon...", None))
        self.label_16.setText(QCoreApplication.translate("Form", u"SandKey", None))
        self.label_17.setText("")
        self.label_18.setText(QCoreApplication.translate("Form", u"Made a simple encryption algoithm\n"
"With by a simple Qt6 appfor moblie and desktop", None))
        self.label_12.setText(QCoreApplication.translate("Form", u"Blokes", None))
        self.label_13.setText("")
        self.label_14.setText(QCoreApplication.translate("Form", u"A contacts app, with my eyemint design language", None))
        self.label_10.setText(QCoreApplication.translate("Form", u"SandChroma", None))
        self.label_9.setText("")
        self.label_11.setText(QCoreApplication.translate("Form", u"A simple app to get RGB, HEX and HSL values of a selected color\n"
"Hopefully I'll write this one in C++", None))
        self.label_20.setText(QCoreApplication.translate("Form", u"[...and there's more stuff here (ignore SILTA, that's for a pull request)](https://github.com/ActuallySandPotNoodles?tab=repositories)", None))
        self.label_21.setText(QCoreApplication.translate("Form", u"Made some music this year", None))
        self.label_35.setText("")
        self.label_36.setText(QCoreApplication.translate("Form", u"# Lemonade\n"
"\n"
"May 2026\n"
"\n"
"**A bit like a sequal to .sand**\n"
"\n"
"I quite like this one\n"
"\n"
"\n"
"\n"
"[Bandcamp exclusive](https://sandpotnoodles.bandcamp.com/album/lemonade)", None))
        self.progressBar.setFormat(QCoreApplication.translate("Form", u"%p% done so far", None))
        self.label_37.setText("")
        self.label_39.setText(QCoreApplication.translate("Form", u"13 out of 30 songs done do far", None))
        self.label_38.setText(QCoreApplication.translate("Form", u"# sandTestMix\n"
"\n"
"not done yet\n"
"\n"
"**Some tunes**\n"
"\n"
"I really like this one so far\n"
"\n"
"\n"
"\n"
"[Bandcamp exclusive](https://sandpotnoodles.bandcamp.com/album/lemonade)", None))
        self.label_49.setText(QCoreApplication.translate("Form", u"The Manditory Blender screenshots to prove this isn't AI", None))
        self.label_47.setText("")
        self.label_46.setText("")
        self.label_43.setText("")
        self.label_44.setText("")
        self.label_48.setText(QCoreApplication.translate("Form", u"Mirror on grass", None))
        self.label_50.setText("")
        self.label_41.setText("")
        self.label_42.setText("")
        self.label_45.setText("")
        self.label_40.setText(QCoreApplication.translate("Form", u"Made some cool renders this year", None))
        self.label_51.setText("")
        self.label_53.setText(QCoreApplication.translate("Form", u"still single tho...", None))
        self.label_52.setText(QCoreApplication.translate("Form", u"none ya buisness", None))
        self.label_54.setText(QCoreApplication.translate("Form", u"What about next year?", None))
        self.textBrowser.setHtml(QCoreApplication.translate("Form", u"<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:'Adwaita Sans'; font-size:11pt; font-weight:400; font-style:normal;\">\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:24pt; font-style:italic;\">well... let's get started there</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">so... where should i start</p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\""
                        "><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:18pt;\">Mountain Planet</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">I actually want to finish my strange Bryce3D 4.0 animation thing that I started ages ago, made entirely on a Windows XP-era laptop (made by Advent)</p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:18pt;\">sandpotnoodles.uk</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">I actually need a website for some of the services my software may use (epkg +"
                        " bunnyfacts)</p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:18pt;\">Linux stuff</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">Well... quite a lot of stuff I want to do there...</p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:16pt;\">sandeOS + irridiumOS</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">Yes... I w"
                        "ant to make a LFS-based distro for some reason...</p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">and then make another distro based on that LFS one.</p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">My idea for sandeOS is that it wil have it's own package manager.</p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">yes...</p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">that's all I"
                        " know so far</p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:16pt;\">blueshroom (or vistira, i don't actually have a name for it yet)</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">desktop environment? ...uh that won't be easy</p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">but <span style=\" font-weight:700;\">maybe</span></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-i"
                        "ndent:0; text-indent:0px;\"><span style=\" font-size:18pt;\">Lowyard</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">i actually need to finish lowyard at some point</p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:18pt;\">LiminX</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">I want to make a liminal space exploration game at some point, probably using Source SDK Base 2013 Signleplayer</p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">Hopefully I can release it by the end of 2027</p>\n"
"<p style=\""
                        "-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><br /></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:18pt;\">Livin' and Lovin'</span></p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">if not this year, i actually need to get a girlfriend at somepoint...</p>\n"
"<p style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">yeah</p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-size:18pt;\"><br /></p>\n"
"<p style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-size:18pt;\"><br /></p></body"
                        "></html>", None))
        self.label_55.setText(QCoreApplication.translate("Form", u"yeah... i have **a lot** of stuff i want to do", None))
    # retranslateUi

