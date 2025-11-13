import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile

from pelanggan import Pelanggan
from konsultan import Konsultan
from layanan import Layanan
from pembayaran import Pembayaran

class HalamanUtama(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        fileformutama = QFile("main.ui")
        fileformutama.open(QFile.ReadOnly)
        formloader = QUiLoader()
        self.formutama = formloader.load(fileformutama, self)
        self.setMenuBar(self.formutama.menuBar())
        self.resize(self.formutama.size())

        self.formutama.actionPelanggan.triggered.connect(self.bukapelanggan)
        self.formutama.actionKonsultan.triggered.connect(self.bukakonsultan)
        self.formutama.actionLayanan.triggered.connect(self.bukalayanan)
        self.formutama.actionPembayaran.triggered.connect(self.bukapembayaran)

    def bukapelanggan(self):
        self.formpelanggan = Pelanggan()
        self.formpelanggan.show()

    def bukakonsultan(self):
        self.formkonsultan = Konsultan()
        self.formkonsultan.show()

    def bukalayanan(self):
        self.formlayanan = Layanan()
        self.formlayanan.show()

    def bukapembayaran(self):
         self.formpembayaran = Pembayaran()
         self.formpembayaran.show()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = HalamanUtama()
    widget.show()
    sys.exit(app.exec())
