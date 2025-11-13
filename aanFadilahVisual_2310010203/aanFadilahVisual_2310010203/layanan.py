# This Python file uses the following encoding: utf-8
import sys
from PySide6.QtWidgets import QApplication, QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from crud import crud

class Layanan(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        filenya = QFile("layanan.ui")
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
        self.halaman.editID_Layanan.clear()
        self.halaman.editID_Jadwal.clear()
        self.halaman.editNama.clear()
        self.halaman.editNIP_Konsultan.clear()

    def doSimpan(self):
        if not self.halaman.editID_Layanan.text().strip():
            QMessageBox.information(None, "Informasi", "ID Layanan Belum di isi")
            self.halaman.editID_Layanan.setFocus()
        else:
            validasi = QMessageBox.information(None, "Informasi", "Apakah anda yakin menyimpan data ini?",
                                             QMessageBox.Yes | QMessageBox.No)
            if validasi == QMessageBox.Yes:
                tempIDLayanan = self.halaman.editID_Layanan.text()
                tempIDJadwal = self.halaman.editID_Jadwal.text()
                tempNama = self.halaman.editNama.text()
                tempNIP = self.halaman.editNIP_Konsultan.text()

                self.aksi.simpanLayanan(tempIDLayanan, tempIDJadwal, tempNama, tempNIP)
                QMessageBox.information(None, "Informasi", "Data Berhasil di simpan")
                self.tampilData()
                self.doBersih()

    def doUbah(self):
        tempIDLayanan = self.halaman.editID_Layanan.text()
        tempIDJadwal = self.halaman.editID_Jadwal.text()
        tempNama = self.halaman.editNama.text()
        tempNIP = self.halaman.editNIP_Konsultan.text()

        self.aksi.ubahLayanan(tempIDLayanan, tempIDJadwal, tempNama, tempNIP)
        QMessageBox.information(None, "Informasi", "Data Berhasil di ubah")
        self.tampilData()
        self.doBersih()

    def doHapus(self):
        validasi = QMessageBox.information(None, "Informasi", "Yakin hapus data ini?", QMessageBox.Yes | QMessageBox.No)
        if validasi == QMessageBox.Yes:
            tempIDLayanan = self.halaman.editID_Layanan.text()
            self.aksi.hapusLayanan(tempIDLayanan)
            QMessageBox.information(None, "Informasi", "Data Berhasil di Hapus")
            self.tampilData()
            self.doBersih()

    def tampilData(self):
        self.halaman.tabelLayanan.setRowCount(0)
        data = self.aksi.dataLayanan()
        for i, r in enumerate(data):
            self.halaman.tabelLayanan.insertRow(i)
            self.halaman.tabelLayanan.setItem(i, 0, QTableWidgetItem(str(r["ID_Layanan"])))
            self.halaman.tabelLayanan.setItem(i, 1, QTableWidgetItem(str(r["ID_Jadwal"])))
            self.halaman.tabelLayanan.setItem(i, 2, QTableWidgetItem(str(r["Nama"])))
            self.halaman.tabelLayanan.setItem(i, 3, QTableWidgetItem(str(r["NIP_konsultan"])))
