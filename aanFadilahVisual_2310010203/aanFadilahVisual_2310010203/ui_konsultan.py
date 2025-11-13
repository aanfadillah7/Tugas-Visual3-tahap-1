# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'konsultan.ui'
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

class Ui_FormKonsultan(object):
    def setupUi(self, FormKonsultan):
        if not FormKonsultan.objectName():
            FormKonsultan.setObjectName(u"FormKonsultan")
        FormKonsultan.resize(704, 600)
        self.formLayoutWidget = QWidget(FormKonsultan)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(50, 20, 431, 180))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.label1 = QLabel(self.formLayoutWidget)
        self.label1.setObjectName(u"label1")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label1)

        self.editNIP_Konsultan = QLineEdit(self.formLayoutWidget)
        self.editNIP_Konsultan.setObjectName(u"editNIP_Konsultan")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.editNIP_Konsultan)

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

        self.btnSimpan = QPushButton(FormKonsultan)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(60, 220, 90, 29))
        self.btnHapus = QPushButton(FormKonsultan)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(170, 220, 90, 29))
        self.btnUbah = QPushButton(FormKonsultan)
        self.btnUbah.setObjectName(u"btnUbah")
        self.btnUbah.setGeometry(QRect(280, 220, 90, 29))
        self.btnBersih = QPushButton(FormKonsultan)
        self.btnBersih.setObjectName(u"btnBersih")
        self.btnBersih.setGeometry(QRect(390, 220, 90, 29))
        self.tabelKonsultan = QTableWidget(FormKonsultan)
        if (self.tabelKonsultan.columnCount() < 5):
            self.tabelKonsultan.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabelKonsultan.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabelKonsultan.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tabelKonsultan.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tabelKonsultan.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tabelKonsultan.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.tabelKonsultan.setObjectName(u"tabelKonsultan")
        self.tabelKonsultan.setGeometry(QRect(50, 270, 551, 261))

        self.retranslateUi(FormKonsultan)

        QMetaObject.connectSlotsByName(FormKonsultan)
    # setupUi

    def retranslateUi(self, FormKonsultan):
        FormKonsultan.setWindowTitle(QCoreApplication.translate("FormKonsultan", u"Form Data Konsultan", None))
        self.label1.setText(QCoreApplication.translate("FormKonsultan", u"NIP Konsultan", None))
        self.label2.setText(QCoreApplication.translate("FormKonsultan", u"Nama", None))
        self.label3.setText(QCoreApplication.translate("FormKonsultan", u"Alamat", None))
        self.label4.setText(QCoreApplication.translate("FormKonsultan", u"Email", None))
        self.label5.setText(QCoreApplication.translate("FormKonsultan", u"No Telp", None))
        self.btnSimpan.setText(QCoreApplication.translate("FormKonsultan", u"Simpan", None))
        self.btnHapus.setText(QCoreApplication.translate("FormKonsultan", u"Hapus", None))
        self.btnUbah.setText(QCoreApplication.translate("FormKonsultan", u"Ubah", None))
        self.btnBersih.setText(QCoreApplication.translate("FormKonsultan", u"Bersih", None))
        ___qtablewidgetitem = self.tabelKonsultan.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("FormKonsultan", u"NIP", None));
        ___qtablewidgetitem1 = self.tabelKonsultan.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("FormKonsultan", u"Nama", None));
        ___qtablewidgetitem2 = self.tabelKonsultan.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("FormKonsultan", u"Alamat", None));
        ___qtablewidgetitem3 = self.tabelKonsultan.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("FormKonsultan", u"Email", None));
        ___qtablewidgetitem4 = self.tabelKonsultan.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("FormKonsultan", u"Telp", None));
    # retranslateUi

