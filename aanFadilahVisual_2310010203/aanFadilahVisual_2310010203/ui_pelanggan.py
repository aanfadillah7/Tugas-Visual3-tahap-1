# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'pelanggan.ui'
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

class Ui_FormPelanggan(object):
    def setupUi(self, FormPelanggan):
        if not FormPelanggan.objectName():
            FormPelanggan.setObjectName(u"FormPelanggan")
        FormPelanggan.resize(704, 600)
        self.formLayoutWidget = QWidget(FormPelanggan)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(50, 20, 431, 180))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.label1 = QLabel(self.formLayoutWidget)
        self.label1.setObjectName(u"label1")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label1)

        self.editID_Pelanggan = QLineEdit(self.formLayoutWidget)
        self.editID_Pelanggan.setObjectName(u"editID_Pelanggan")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.editID_Pelanggan)

        self.label2 = QLabel(self.formLayoutWidget)
        self.label2.setObjectName(u"label2")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label2)

        self.editNama = QLineEdit(self.formLayoutWidget)
        self.editNama.setObjectName(u"editNama")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.editNama)

        self.label3 = QLabel(self.formLayoutWidget)
        self.label3.setObjectName(u"label3")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label3)

        self.editAlamat = QLineEdit(self.formLayoutWidget)
        self.editAlamat.setObjectName(u"editAlamat")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.editAlamat)

        self.label4 = QLabel(self.formLayoutWidget)
        self.label4.setObjectName(u"label4")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.label4)

        self.editEmail = QLineEdit(self.formLayoutWidget)
        self.editEmail.setObjectName(u"editEmail")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.editEmail)

        self.label5 = QLabel(self.formLayoutWidget)
        self.label5.setObjectName(u"label5")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.label5)

        self.editTelp = QLineEdit(self.formLayoutWidget)
        self.editTelp.setObjectName(u"editTelp")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.editTelp)

        self.btnSimpan = QPushButton(FormPelanggan)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(60, 220, 90, 29))
        self.btnHapus = QPushButton(FormPelanggan)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(170, 220, 90, 29))
        self.btnUbah = QPushButton(FormPelanggan)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(280, 220, 90, 29))
        self.btnBersih = QPushButton(FormPelanggan)
        self.btnBersih.setObjectName(u"btnBersih")
        self.btnBersih.setGeometry(QRect(390, 220, 90, 29))
        self.tabelPelanggan = QTableWidget(FormPelanggan)
        if (self.tabelPelanggan.columnCount() < 5):
            self.tabelPelanggan.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabelPelanggan.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabelPelanggan.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tabelPelanggan.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tabelPelanggan.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tabelPelanggan.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.tabelPelanggan.setObjectName(u"tabelPelanggan")
        self.tabelPelanggan.setGeometry(QRect(50, 270, 551, 261))

        self.retranslateUi(FormPelanggan)

        QMetaObject.connectSlotsByName(FormPelanggan)
    # setupUi

    def retranslateUi(self, FormPelanggan):
        FormPelanggan.setWindowTitle(QCoreApplication.translate("FormPelanggan", u"Form Data Pelanggan", None))
        self.label1.setText(QCoreApplication.translate("FormPelanggan", u"ID Pelanggan", None))
        self.label2.setText(QCoreApplication.translate("FormPelanggan", u"Nama", None))
        self.label3.setText(QCoreApplication.translate("FormPelanggan", u"Alamat", None))
        self.label4.setText(QCoreApplication.translate("FormPelanggan", u"Email", None))
        self.label5.setText(QCoreApplication.translate("FormPelanggan", u"No Telp", None))
        self.btnSimpan.setText(QCoreApplication.translate("FormPelanggan", u"Simpan", None))
        self.btnHapus.setText(QCoreApplication.translate("FormPelanggan", u"Hapus", None))
        self.btnUbah.setText(QCoreApplication.translate("FormPelanggan", u"Ubah", None))
        self.btnBersih.setText(QCoreApplication.translate("FormPelanggan", u"Bersih", None))
        ___qtablewidgetitem = self.tabelPelanggan.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("FormPelanggan", u"ID", None));
        ___qtablewidgetitem1 = self.tabelPelanggan.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("FormPelanggan", u"Nama", None));
        ___qtablewidgetitem2 = self.tabelPelanggan.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("FormPelanggan", u"Alamat", None));
        ___qtablewidgetitem3 = self.tabelPelanggan.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("FormPelanggan", u"Email", None));
        ___qtablewidgetitem4 = self.tabelPelanggan.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("FormPelanggan", u"Telp", None));
    # retranslateUi

