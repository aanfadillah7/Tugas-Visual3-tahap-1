# This Python file uses the following encoding: utf-8
import sys
from PySide6.QtWidgets import QApplication, QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud import crud

class Pembayaran(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        filenya = QFile("pembayaran.ui")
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
        self.halaman.editID_Pembayaran.clear()
        self.halaman.editID_Layanan.clear()
        self.halaman.editID_Pelanggan.clear()
        self.halaman.editNama.clear()
        self.halaman.comboReport.setCurrentIndex(0)

    def doSimpan(self):
        if not self.halaman.editID_Pembayaran.text().strip():
            QMessageBox.information(None, "Informasi", "ID Pembayaran Belum di isi")
            self.halaman.editID_Pembayaran.setFocus()
        else:
            validasi = QMessageBox.information(None, "Informasi", "Apakah anda yakin menyimpan data ini?",
                                             QMessageBox.Yes | QMessageBox.No)
            if validasi == QMessageBox.Yes:
                tempIDBayar = self.halaman.editID_Pembayaran.text()
                tempIDLayanan = self.halaman.editID_Layanan.text()
                tempIDPelanggan = self.halaman.editID_Pelanggan.text()
                tempNama = self.halaman.editNama.text()
                tempReport = self.halaman.comboReport.currentText()

                self.aksi.simpanPembayaran(tempIDBayar, tempIDLayanan, tempIDPelanggan, tempNama, tempReport)
                QMessageBox.information(None, "Informasi", "Data Berhasil di simpan")
                self.tampilData()
                self.doBersih()

    def doUbah(self):
        tempIDBayar = self.halaman.editID_Pembayaran.text()
        tempIDLayanan = self.halaman.editID_Layanan.text()
        tempIDPelanggan = self.halaman.editID_Pelanggan.text()
        tempNama = self.halaman.editNama.text()
        tempReport = self.halaman.comboReport.currentText()

        self.aksi.ubahPembayaran(tempIDBayar, tempIDLayanan, tempIDPelanggan, tempNama, tempReport)
        QMessageBox.information(None, "Informasi", "Data Berhasil di ubah")
        self.tampilData()
        self.doBersih()

    def doHapus(self):
        validasi = QMessageBox.information(None, "Informasi", "Yakin hapus data ini?", QMessageBox.Yes | QMessageBox.No)
        if validasi == QMessageBox.Yes:
            tempIDBayar = self.halaman.editID_Pembayaran.text()
            self.aksi.hapusPembayaran(tempIDBayar)
            QMessageBox.information(None, "Informasi", "Data Berhasil di Hapus")
            self.tampilData()
            self.doBersih()

    def tampilData(self):
        self.halaman.tabelPembayaran.setRowCount(0)
        data = self.aksi.dataPembayaran()
        for i, r in enumerate(data):
            self.halaman.tabelPembayaran.insertRow(i)
            self.halaman.tabelPembayaran.setItem(i, 0, QTableWidgetItem(str(r["ID_Pembayaran"])))
            self.halaman.tabelPembayaran.setItem(i, 1, QTableWidgetItem(str(r["ID_Layanan"])))
            self.halaman.tabelPembayaran.setItem(i, 2, QTableWidgetItem(str(r["ID_Pelanggan"])))
            self.halaman.tabelPembayaran.setItem(i, 3, QTableWidgetItem(str(r["Nama"])))
            self.halaman.tabelPembayaran.setItem(i, 4, QTableWidgetItem(str(r["Report_Pembayaran"])))
