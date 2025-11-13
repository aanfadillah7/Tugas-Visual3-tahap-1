# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'layanan.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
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
from PySide6.QtWidgets import (QApplication, QFormLayout, QHeaderView, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QTableWidget,
    QTableWidgetItem, QWidget)

class Ui_FormLayanan(object):
    def setupUi(self, FormLayanan):
        if not FormLayanan.objectName():
            FormLayanan.setObjectName(u"FormLayanan")
        FormLayanan.resize(704, 550)
        self.formLayoutWidget = QWidget(FormLayanan)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(50, 40, 431, 140))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.label1 = QLabel(self.formLayoutWidget)
        self.label1.setObjectName(u"label1")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label1)

        self.editID_Layanan = QLineEdit(self.formLayoutWidget)
        self.editID_Layanan.setObjectName(u"editID_Layanan")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.editID_Layanan)

        self.label2 = QLabel(self.formLayoutWidget)
        self.label2.setObjectName(u"label2")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label2)

        self.editID_Jadwal = QLineEdit(self.formLayoutWidget)
        self.editID_Jadwal.setObjectName(u"editID_Jadwal")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.editID_Jadwal)

        self.label3 = QLabel(self.formLayoutWidget)
        self.label3.setObjectName(u"label3")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label3)

        self.editNama = QLineEdit(self.formLayoutWidget)
        self.editNama.setObjectName(u"editNama")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.editNama)

        self.label4 = QLabel(self.formLayoutWidget)
        self.label4.setObjectName(u"label4")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.label4)

        self.editNIP_Konsultan = QLineEdit(self.formLayoutWidget)
        self.editNIP_Konsultan.setObjectName(u"editNIP_Konsultan")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.editNIP_Konsultan)

        self.btnSimpan = QPushButton(FormLayanan)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(60, 200, 90, 29))
        self.btnHapus = QPushButton(FormLayanan)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(170, 200, 90, 29))
        self.btnUbah = QPushButton(FormLayanan)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(280, 200, 90, 29))
        self.btnBersih = QPushButton(FormLayanan)
        self.btnBersih.setObjectName(u"btnBersih")
        self.btnBersih.setGeometry(QRect(390, 200, 90, 29))
        self.tabelLayanan = QTableWidget(FormLayanan)
        if (self.tabelLayanan.columnCount() < 4):
            self.tabelLayanan.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabelLayanan.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabelLayanan.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tabelLayanan.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tabelLayanan.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        self.tabelLayanan.setObjectName(u"tabelLayanan")
        self.tabelLayanan.setGeometry(QRect(50, 250, 551, 261))

        self.retranslateUi(FormLayanan)

        QMetaObject.connectSlotsByName(FormLayanan)
    # setupUi

    def retranslateUi(self, FormLayanan):
        FormLayanan.setWindowTitle(QCoreApplication.translate("FormLayanan", u"Form Layanan Hukum", None))
        self.label1.setText(QCoreApplication.translate("FormLayanan", u"ID Layanan", None))
        self.label2.setText(QCoreApplication.translate("FormLayanan", u"ID Jadwal", None))
        self.label3.setText(QCoreApplication.translate("FormLayanan", u"Nama Layanan", None))
        self.label4.setText(QCoreApplication.translate("FormLayanan", u"NIP Konsultan", None))
        self.btnSimpan.setText(QCoreApplication.translate("FormLayanan", u"Simpan", None))
        self.btnHapus.setText(QCoreApplication.translate("FormLayanan", u"Hapus", None))
        self.btnUbah.setText(QCoreApplication.translate("FormLayanan", u"Ubah", None))
        self.btnBersih.setText(QCoreApplication.translate("FormLayanan", u"Bersih", None))
        ___qtablewidgetitem = self.tabelLayanan.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("FormLayanan", u"ID Layanan", None));
        ___qtablewidgetitem1 = self.tabelLayanan.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("FormLayanan", u"ID Jadwal", None));
        ___qtablewidgetitem2 = self.tabelLayanan.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("FormLayanan", u"Nama", None));
        ___qtablewidgetitem3 = self.tabelLayanan.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("FormLayanan", u"NIP Konsultan", None));
    # retranslateUi

