# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QMainWindow, QMenu, QMenuBar,
    QSizePolicy, QStatusBar, QWidget)

class Ui_Main(object):
    def setupUi(self, Main):
        if not Main.objectName():
            Main.setObjectName(u"Main")
        Main.resize(800, 600)
        self.actionPelanggan = QAction(Main)
        self.actionPelanggan.setObjectName(u"actionPelanggan")
        self.actionKonsultan = QAction(Main)
        self.actionKonsultan.setObjectName(u"actionKonsultan")
        self.actionLayanan = QAction(Main)
        self.actionLayanan.setObjectName(u"actionLayanan")
        self.actionPembayaran = QAction(Main)
        self.actionPembayaran.setObjectName(u"actionPembayaran")
        self.centralwidget = QWidget(Main)
        self.centralwidget.setObjectName(u"centralwidget")
        Main.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(Main)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 17))
        self.menuHalaman = QMenu(self.menubar)
        self.menuHalaman.setObjectName(u"menuHalaman")
        Main.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(Main)
        self.statusbar.setObjectName(u"statusbar")
        Main.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuHalaman.menuAction())
        self.menuHalaman.addAction(self.actionPelanggan)
        self.menuHalaman.addAction(self.actionKonsultan)
        self.menuHalaman.addAction(self.actionLayanan)
        self.menuHalaman.addAction(self.actionPembayaran)

        self.retranslateUi(Main)

        QMetaObject.connectSlotsByName(Main)
    # setupUi

    def retranslateUi(self, Main):
        Main.setWindowTitle(QCoreApplication.translate("Main", u"Main", None))
        self.actionPelanggan.setText(QCoreApplication.translate("Main", u"Pelanggan", None))
        self.actionKonsultan.setText(QCoreApplication.translate("Main", u"Konsultan", None))
        self.actionLayanan.setText(QCoreApplication.translate("Main", u"Layanan Hukum", None))
        self.actionPembayaran.setText(QCoreApplication.translate("Main", u"Pembayaran", None))
        self.menuHalaman.setTitle(QCoreApplication.translate("Main", u"Halaman", None))
    # retranslateUi

