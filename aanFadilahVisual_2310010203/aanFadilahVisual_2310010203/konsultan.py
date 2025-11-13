# This Python file uses the following encoding: utf-8
import sys
from PySide6.QtWidgets import QApplication, QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud import crud

class Konsultan(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        filenya = QFile("konsultan.ui")
        filenya.open(QFile.ReadOnly)

        unggahfile = QUiLoader()
        self.halaman = unggahfile.load(filenya, self)
        self.aksi = crud()
        self.tampilData()

        self.halaman.btnHapus.clicked.connect(self.doHapus)
        self.halaman.btnUbah.clicked.connect(self.doUbah)
        self.halaman.btnSimpan.clicked.connect(self.doSimpan)
        self.halaman.btnBersih.clicked.connect(self.doBersih)

    def doBersih(self):
        self.halaman.editNIP_Konsultan.clear()
        self.halaman.editNama.clear()
        self.halaman.editAlamat.clear()
        self.halaman.editEmail.clear()
        self.halaman.editTelp.clear()

    def doSimpan(self):
        if not self.halaman.editNIP_Konsultan.text().strip():
            QMessageBox.information(None, "Informasi", "NIP Konsultan Belum di isi")
            self.halaman.editNIP_Konsultan.setFocus()
        elif not self.halaman.editNama.text().strip():
            QMessageBox.information(None, "Informasi", "Nama Belum di isi")
            self.halaman.editNama.setFocus()
        else:
            validasi = QMessageBox.information(None, "Informasi", "Apakah anda yakin menyimpan data ini?",
                                             QMessageBox.Yes | QMessageBox.No)
            if validasi == QMessageBox.Yes:
                tempNIP = self.halaman.editNIP_Konsultan.text()
                tempTelp = self.halaman.editTelp.text()
                tempEmail = self.halaman.editEmail.text()
                tempAlamat = self.halaman.editAlamat.text()
                tempNama = self.halaman.editNama.text()

                self.aksi.simpanKonsultan(tempNIP, tempTelp, tempEmail, tempAlamat, tempNama)
                QMessageBox.information(None, "Informasi", "Data Berhasil di simpan")
                self.tampilData()
                self.doBersih()

    def doUbah(self):
        tempNIP = self.halaman.editNIP_Konsultan.text()
        tempTelp = self.halaman.editTelp.text()
        tempEmail = self.halaman.editEmail.text()
        tempAlamat = self.halaman.editAlamat.text()
        tempNama = self.halaman.editNama.text()

        self.aksi.ubahKonsultan(tempNIP, tempTelp, tempEmail, tempAlamat, tempNama)
        QMessageBox.information(None, "Informasi", "Data Berhasil di ubah")
        self.tampilData()
        self.doBersih()

    def doHapus(self):
        validasi = QMessageBox.information(None, "Informasi", "Yakin hapus data ini?", QMessageBox.Yes | QMessageBox.No)
        if validasi == QMessageBox.Yes:
            tempNIP = self.halaman.editNIP_Konsultan.text()
            self.aksi.hapusKonsultan(tempNIP)
            QMessageBox.information(None, "Informasi", "Data Berhasil di Hapus")
            self.tampilData()
            self.doBersih()

    def tampilData(self):
        self.halaman.tabelKonsultan.setRowCount(0)
        data = self.aksi.dataKonsultan()
        for i, r in enumerate(data):
            self.halaman.tabelKonsultan.insertRow(i)
            self.halaman.tabelKonsultan.setItem(i, 0, QTableWidgetItem(str(r["NIP_Konsultan"])))
            self.halaman.tabelKonsultan.setItem(i, 1, QTableWidgetItem(str(r["Nama"])))
            self.halaman.tabelKonsultan.setItem(i, 2, QTableWidgetItem(str(r["Alamat"])))
            self.halaman.tabelKonsultan.setItem(i, 3, QTableWidgetItem(str(r["Email"])))
            self.halaman.tabelKonsultan.setItem(i, 4, QTableWidgetItem(str(r["Telp"])))
