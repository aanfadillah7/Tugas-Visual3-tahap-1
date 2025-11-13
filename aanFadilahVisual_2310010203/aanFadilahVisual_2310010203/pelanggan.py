# This Python file uses the following encoding: utf-8
import sys
from PySide6.QtWidgets import QApplication, QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud import crud

class Pelanggan(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        filenya = QFile("pelanggan.ui")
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
        self.halaman.editID_Pelanggan.clear()
        self.halaman.editNama.clear()
        self.halaman.editAlamat.clear()
        self.halaman.editEmail.clear()
        self.halaman.editTelp.clear()

    def doSimpan(self):
        if not self.halaman.editID_Pelanggan.text().strip():
            QMessageBox.information(None, "Informasi", "ID Pelanggan Belum di isi")
            self.halaman.editID_Pelanggan.setFocus()
        elif not self.halaman.editNama.text().strip():
            QMessageBox.information(None, "Informasi", "Nama Belum di isi")
            self.halaman.editNama.setFocus()
        else:
            validasi = QMessageBox.information(None, "Informasi", "Apakah anda yakin menyimpan data ini?",
                                             QMessageBox.Yes | QMessageBox.No)
            if validasi == QMessageBox.Yes:
                tempID = self.halaman.editID_Pelanggan.text()
                tempNama = self.halaman.editNama.text()
                tempAlamat = self.halaman.editAlamat.text()
                tempEmail = self.halaman.editEmail.text()
                tempTelp = self.halaman.editTelp.text()

                self.aksi.simpanPelanggan(tempID, tempNama, tempAlamat, tempEmail, tempTelp)
                QMessageBox.information(None, "Informasi", "Data Berhasil di simpan")
                self.tampilData()
                self.doBersih()

    def doUbah(self):
        tempID = self.halaman.editID_Pelanggan.text()
        tempNama = self.halaman.editNama.text()
        tempAlamat = self.halaman.editAlamat.text()
        tempEmail = self.halaman.editEmail.text()
        tempTelp = self.halaman.editTelp.text()

        self.aksi.ubahPelanggan(tempID, tempNama, tempAlamat, tempEmail, tempTelp)
        QMessageBox.information(None, "Informasi", "Data Berhasil di ubah")
        self.tampilData()
        self.doBersih()

    def doHapus(self):
        validasi = QMessageBox.information(None, "Informasi", "Yakin hapus data ini?", QMessageBox.Yes | QMessageBox.No)
        if validasi == QMessageBox.Yes:
            tempID = self.halaman.editID_Pelanggan.text()
            self.aksi.hapusPelanggan(tempID)
            QMessageBox.information(None, "Informasi", "Data Berhasil di Hapus")
            self.tampilData()
            self.doBersih()

    def tampilData(self):
        self.halaman.tabelPelanggan.setRowCount(0)
        data = self.aksi.dataPelanggan()
        for i, r in enumerate(data):
            self.halaman.tabelPelanggan.insertRow(i)
            self.halaman.tabelPelanggan.setItem(i, 0, QTableWidgetItem(str(r["ID_Pelanggan"])))
            self.halaman.tabelPelanggan.setItem(i, 1, QTableWidgetItem(str(r["Nama"])))
            self.halaman.tabelPelanggan.setItem(i, 2, QTableWidgetItem(str(r["Alamat"])))
            self.halaman.tabelPelanggan.setItem(i, 3, QTableWidgetItem(str(r["Email"])))
            self.halaman.tabelPelanggan.setItem(i, 4, QTableWidgetItem(str(r["Telp"])))
