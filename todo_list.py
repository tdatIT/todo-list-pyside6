# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'todolist.ui'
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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QHeaderView, QLineEdit,
    QMainWindow, QPushButton, QSizePolicy, QStatusBar,
    QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(464, 424)
        icon = QIcon(QIcon.fromTheme(QIcon.ThemeIcon.FolderOpen))
        MainWindow.setWindowIcon(icon)
        MainWindow.setStyleSheet(u"QPushButton {\n"
"	padding: 6px 12px;\n"
"	font-weight:  bold;\n"
"}")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.widget = QWidget(self.centralwidget)
        self.widget.setObjectName(u"widget")
        self.widget.setGeometry(QRect(60, 40, 346, 296))
        self.verticalLayout = QVBoxLayout(self.widget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.txtTask = QLineEdit(self.widget)
        self.txtTask.setObjectName(u"txtTask")

        self.horizontalLayout.addWidget(self.txtTask)

        self.btnSearch = QPushButton(self.widget)
        self.btnSearch.setObjectName(u"btnSearch")

        self.horizontalLayout.addWidget(self.btnSearch)

        self.btnAdd = QPushButton(self.widget)
        self.btnAdd.setObjectName(u"btnAdd")

        self.horizontalLayout.addWidget(self.btnAdd)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.tblTask = QTableWidget(self.widget)
        self.tblTask.setObjectName(u"tblTask")

        self.horizontalLayout_2.addWidget(self.tblTask)


        self.verticalLayout.addLayout(self.horizontalLayout_2)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.btnDone = QPushButton(self.widget)
        self.btnDone.setObjectName(u"btnDone")

        self.horizontalLayout_3.addWidget(self.btnDone)

        self.btnEdit = QPushButton(self.widget)
        self.btnEdit.setObjectName(u"btnEdit")

        self.horizontalLayout_3.addWidget(self.btnEdit)

        self.btnDelete = QPushButton(self.widget)
        self.btnDelete.setObjectName(u"btnDelete")

        self.horizontalLayout_3.addWidget(self.btnDelete)

        self.btnExport = QPushButton(self.widget)
        self.btnExport.setObjectName(u"btnExport")

        self.horizontalLayout_3.addWidget(self.btnExport)


        self.verticalLayout.addLayout(self.horizontalLayout_3)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.btnSearch.setText(QCoreApplication.translate("MainWindow", u"Search", None))
        self.btnAdd.setText(QCoreApplication.translate("MainWindow", u"Add", None))
        self.btnDone.setText(QCoreApplication.translate("MainWindow", u"Done", None))
        self.btnEdit.setText(QCoreApplication.translate("MainWindow", u"Edit", None))
        self.btnDelete.setText(QCoreApplication.translate("MainWindow", u"Delete", None))
        self.btnExport.setText(QCoreApplication.translate("MainWindow", u"Export", None))
    # retranslateUi

