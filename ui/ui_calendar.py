# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'calendar.ui'
##
## Created by: Qt User Interface Compiler version 6.10.2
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
from PySide6.QtWidgets import (QApplication, QCalendarWidget, QCheckBox, QHBoxLayout,
    QLayout, QMainWindow, QMenuBar, QPushButton,
    QRadioButton, QSizePolicy, QStatusBar, QVBoxLayout,
    QWidget)

class Ui_Calendar(object):
    def setupUi(self, Calendar):
        if not Calendar.objectName():
            Calendar.setObjectName(u"Calendar")
        Calendar.resize(497, 522)
        font = QFont()
        font.setBold(False)
        font.setItalic(False)
        font.setUnderline(False)
        font.setStrikeOut(False)
        Calendar.setFont(font)
        Calendar.setMouseTracking(False)
        icon = QIcon()
        iconThemeName = u"Calendar"
        if QIcon.hasThemeIcon(iconThemeName):
            icon = QIcon.fromTheme(iconThemeName)
        else:
            icon.addFile(u"../src/resources/icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)

        Calendar.setWindowIcon(icon)
        Calendar.setLocale(QLocale(QLocale.C, QLocale.AnyCountry))
        self.centralwidget = QWidget(Calendar)
        self.centralwidget.setObjectName(u"centralwidget")
        self.layoutWidget = QWidget(self.centralwidget)
        self.layoutWidget.setObjectName(u"layoutWidget")
        self.layoutWidget.setGeometry(QRect(30, 18, 441, 451))
        self.verticalLayout = QVBoxLayout(self.layoutWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setSizeConstraint(QLayout.SetMaximumSize)
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.radioButtonDay = QRadioButton(self.layoutWidget)
        self.radioButtonDay.setObjectName(u"radioButtonDay")

        self.horizontalLayout.addWidget(self.radioButtonDay)

        self.radioButtonNight = QRadioButton(self.layoutWidget)
        self.radioButtonNight.setObjectName(u"radioButtonNight")

        self.horizontalLayout.addWidget(self.radioButtonNight)

        self.radioButtonDayOff = QRadioButton(self.layoutWidget)
        self.radioButtonDayOff.setObjectName(u"radioButtonDayOff")

        self.horizontalLayout.addWidget(self.radioButtonDayOff)

        self.checkBoxCustomise = QCheckBox(self.layoutWidget)
        self.checkBoxCustomise.setObjectName(u"checkBoxCustomise")

        self.horizontalLayout.addWidget(self.checkBoxCustomise)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.calendarWidget = QCalendarWidget(self.layoutWidget)
        self.calendarWidget.setObjectName(u"calendarWidget")

        self.verticalLayout.addWidget(self.calendarWidget)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.pushButtonReset = QPushButton(self.layoutWidget)
        self.pushButtonReset.setObjectName(u"pushButtonReset")

        self.horizontalLayout_2.addWidget(self.pushButtonReset)

        self.pushButtonDone = QPushButton(self.layoutWidget)
        self.pushButtonDone.setObjectName(u"pushButtonDone")

        self.horizontalLayout_2.addWidget(self.pushButtonDone)


        self.verticalLayout.addLayout(self.horizontalLayout_2)

        Calendar.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(Calendar)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 497, 19))
        Calendar.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(Calendar)
        self.statusbar.setObjectName(u"statusbar")
        Calendar.setStatusBar(self.statusbar)

        self.retranslateUi(Calendar)

        QMetaObject.connectSlotsByName(Calendar)
    # setupUi

    def retranslateUi(self, Calendar):
        Calendar.setWindowTitle(QCoreApplication.translate("Calendar", u"Calculate your work schedule", None))
        self.radioButtonDay.setText(QCoreApplication.translate("Calendar", u"Day", None))
        self.radioButtonNight.setText(QCoreApplication.translate("Calendar", u"Night", None))
        self.radioButtonDayOff.setText(QCoreApplication.translate("Calendar", u"Day off", None))
        self.checkBoxCustomise.setText(QCoreApplication.translate("Calendar", u"Customise", None))
        self.pushButtonReset.setText(QCoreApplication.translate("Calendar", u"reset", None))
        self.pushButtonDone.setText(QCoreApplication.translate("Calendar", u"Done", None))
    # retranslateUi

