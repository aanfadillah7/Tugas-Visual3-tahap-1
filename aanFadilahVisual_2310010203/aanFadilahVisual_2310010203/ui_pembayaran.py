# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'pembayaran.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFormLayout, QHeaderView,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QTableWidget, QTableWidgetItem, QWidget)

class Ui_FormPembayaran(object):
    def setupUi(self, FormPembayaran):
        if not FormPembayaran.objectName():
            FormPembayaran.setObjectName(u"FormPembayaran")
        FormPembayaran.resize(704, 600)
        self.formLayoutWidget = QWidget(FormPembayaran)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(50, 20, 431, 180))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.label1 = QLabel(self.formLayoutWidget)
        self.label1.setObjectName(u"label1")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label1)

        self.editID_Pembayaran = QLineEdit(self.formLayoutWidget)
        self.editID_Pembayaran.setObjectName(u"editID_Pembayaran")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.editID_Pembayaran)

        self.label2 = QLabel(self.formLayoutWidget)
        self.label2.setObjectName(u"label2")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label2)

        self.editID_Layanan = QLineEdit(self.formLayoutWidget)
        self.editID_Layanan.setObjectName(u"editID_Layanan")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.editID_Layanan)

        self.label3 = QLabel(self.formLayoutWidget)
        self.label3.setObjectName(u"label3")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label3)

        self.editID_Pelanggan = QLineEdit(self.formLayoutWidget)
        self.editID_Pelanggan.setObjectName(u"editID_Pelanggan")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.editID_Pelanggan)

        self.label4 = QLabel(self.formLayoutWidget)
        self.label4.setObjectName(u"label4")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.label4)

        self.editNama = QLineEdit(self.formLayoutWidget)
        self.editNama.setObjectName(u"editNama")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.editNama)

        self.label5 = QLabel(self.formLayoutWidget)
        self.label5.setObjectName(u"label5")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.label5)

        self.comboReport = QComboBox(self.formLayoutWidget)
        self.comboReport.addItem("")
        self.comboReport.addItem("")
        self.comboReport.addItem("")
        self.comboReport.setObjectName(u"comboReport")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.comboReport)

        self.btnSimpan = QPushButton(FormPembayaran)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(60, 220, 90, 29))
        self.btnHapus = QPushButton(FormPembayaran)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(170, 220, 90, 29))
        self.btnUbah = QPushButton(FormPembayaran)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(280, 220, 90, 29))
        self.btnBersih = QPushButton(FormPembayaran)
        self.btnBersih.setObjectName(u"btnBersih")
        self.btnBersih.setGeometry(QRect(390, 220, 90, 29))
        self.tabelPembayaran = QTableWidget(FormPembayaran)
        if (self.tabelPembayaran.columnCount() < 5):
            self.tabelPembayaran.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabelPembayaran.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabelPembayaran.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tabelPembayaran.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tabelPembayaran.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tabelPembayaran.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.tabelPembayaran.setObjectName(u"tabelPembayaran")
        self.tabelPembayaran.setGeometry(QRect(50, 270, 551, 261))

        self.retranslateUi(FormPembayaran)

        QMetaObject.connectSlotsByName(FormPembayaran)
    # setupUi

    def retranslateUi(self, FormPembayaran):
        FormPembayaran.setWindowTitle(QCoreApplication.translate("FormPembayaran", u"Form Pembayaran", None))
        self.label1.setText(QCoreApplication.translate("FormPembayaran", u"ID Pembayaran", None))
        self.label2.setText(QCoreApplication.translate("FormPembayaran", u"ID Layanan", None))
        self.label3.setText(QCoreApplication.translate("FormPembayaran", u"ID Pelanggan", None))
        self.label4.setText(QCoreApplication.translate("FormPembayaran", u"Nama", None))
        self.label5.setText(QCoreApplication.translate("FormPembayaran", u"Report Status", None))
        self.comboReport.setItemText(0, QCoreApplication.translate("FormPembayaran", u"Lunas", None))
        self.comboReport.setItemText(1, QCoreApplication.translate("FormPembayaran", u"Belum Lunas", None))
        self.comboReport.setItemText(2, QCoreApplication.translate("FormPembayaran", u"Batal", None))

        self.btnSimpan.setText(QCoreApplication.translate("FormPembayaran", u"Simpan", None))
        self.btnHapus.setText(QCoreApplication.translate("FormPembayaran", u"Hapus", None))
        self.btnUbah.setText(QCoreApplication.translate("FormPembayaran", u"Ubah", None))
        self.btnBersih.setText(QCoreApplication.translate("FormPembayaran", u"Bersih", None))
        ___qtablewidgetitem = self.tabelPembayaran.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("FormPembayaran", u"ID Pembayaran", None));
        ___qtablewidgetitem1 = self.tabelPembayaran.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("FormPembayaran", u"ID Layanan", None));
        ___qtablewidgetitem2 = self.tabelPembayaran.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("FormPembayaran", u"ID Pelanggan", None));
        ___qtablewidgetitem3 = self.tabelPembayaran.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("FormPembayaran", u"Nama", None));
        ___qtablewidgetitem4 = self.tabelPembayaran.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("FormPembayaran", u"Status", None));
    # retranslateUi

