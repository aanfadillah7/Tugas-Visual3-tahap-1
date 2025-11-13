import mysql.connector

class crud:
    def __init__(self):
        self.koneksiDB=mysql.connector.connect(
            host='localhost',
            user='root',
            password='',
            database='db_hukum'
        )

    def simpanPelanggan(self, ID, NAMA, ALAMAT, EMAIL, TELP):
        alamat=self.koneksiDB.cursor()
        alamat.execute("insert into Pelanggan(ID_Pelanggan, Nama, Alamat, Email, Telp) VALUE(%s,%s,%s,%s,%s)",
        (ID, NAMA, ALAMAT, EMAIL, TELP))
        self.koneksiDB.commit()
        alamat.close()

    def ubahPelanggan(self, ID, NAMA, ALAMAT, EMAIL, TELP):
        alamat=self.koneksiDB.cursor()
        alamat.execute("update Pelanggan set Nama=%s, Alamat=%s, Email=%s, Telp=%s where ID_Pelanggan=%s",
        (NAMA, ALAMAT, EMAIL, TELP, ID))
        self.koneksiDB.commit()
        alamat.close()

    def dataPelanggan(self):
        alamat=self.koneksiDB.cursor(dictionary=True)
        alamat.execute("SELECT * FROM Pelanggan order by ID_Pelanggan asc")
        return alamat.fetchall()

    def hapusPelanggan(self, ID):
        alamat=self.koneksiDB.cursor()
        alamat.execute("delete from Pelanggan where ID_Pelanggan=%s", (ID,))
        self.koneksiDB.commit()
        alamat.close()

    def simpanKonsultan(self, NIP, TELP, EMAIL, ALAMAT, NAMA):
        alamat=self.koneksiDB.cursor()
        alamat.execute("insert into Konsultan(NIP_Konsultan, Telp, Email, Alamat, Nama) VALUE(%s,%s,%s,%s,%s)",
        (NIP, TELP, EMAIL, ALAMAT, NAMA))
        self.koneksiDB.commit()
        alamat.close()

    def ubahKonsultan(self, NIP, TELP, EMAIL, ALAMAT, NAMA):
        alamat=self.koneksiDB.cursor()
        alamat.execute("update Konsultan set Telp=%s, Email=%s, Alamat=%s, Nama=%s where NIP_Konsultan=%s",
        (TELP, EMAIL, ALAMAT, NAMA, NIP))
        self.koneksiDB.commit()
        alamat.close()

    def dataKonsultan(self):
        alamat=self.koneksiDB.cursor(dictionary=True)
        alamat.execute("SELECT * FROM Konsultan order by NIP_Konsultan asc")
        return alamat.fetchall()

    def hapusKonsultan(self, NIP):
        alamat=self.koneksiDB.cursor()
        alamat.execute("delete from Konsultan where NIP_Konsultan=%s", (NIP,))
        self.koneksiDB.commit()
        alamat.close()

    def simpanLayanan(self, ID_LAYANAN, ID_JADWAL, NAMA, NIP_KONSULTAN):
        alamat=self.koneksiDB.cursor()
        alamat.execute("insert into Konsultasi_dan_Layanan_Hukum(ID_Layanan, ID_Jadwal, Nama, NIP_konsultan) VALUE(%s,%s,%s,%s)",
        (ID_LAYANAN, ID_JADWAL, NAMA, NIP_KONSULTAN))
        self.koneksiDB.commit()
        alamat.close()

    def ubahLayanan(self, ID_LAYANAN, ID_JADWAL, NAMA, NIP_KONSULTAN):
        alamat=self.koneksiDB.cursor()
        alamat.execute("update Konsultasi_dan_Layanan_Hukum set ID_Jadwal=%s, Nama=%s, NIP_konsultan=%s where ID_Layanan=%s",
        (ID_JADWAL, NAMA, NIP_KONSULTAN, ID_LAYANAN))
        self.koneksiDB.commit()
        alamat.close()

    def dataLayanan(self):
        alamat=self.koneksiDB.cursor(dictionary=True)
        alamat.execute("SELECT * FROM Konsultasi_dan_Layanan_Hukum order by ID_Layanan asc")
        return alamat.fetchall()

    def hapusLayanan(self, ID_LAYANAN):
        alamat=self.koneksiDB.cursor()
        alamat.execute("delete from Konsultasi_dan_Layanan_Hukum where ID_Layanan=%s", (ID_LAYANAN,))
        self.koneksiDB.commit()
        alamat.close()

    def simpanPembayaran(self, ID_BAYAR, ID_LAYANAN, ID_PELANGGAN, NAMA, REPORT):
        alamat=self.koneksiDB.cursor()
        alamat.execute("insert into Pembayaran(ID_Pembayaran, ID_Layanan, ID_Pelanggan, Nama, Report_Pembayaran) VALUE(%s,%s,%s,%s,%s)",
        (ID_BAYAR, ID_LAYANAN, ID_PELANGGAN, NAMA, REPORT))
        self.koneksiDB.commit()
        alamat.close()

    def ubahPembayaran(self, ID_BAYAR, ID_LAYANAN, ID_PELANGGAN, NAMA, REPORT):
        alamat=self.koneksiDB.cursor()
        alamat.execute("update Pembayaran set ID_Layanan=%s, ID_Pelanggan=%s, Nama=%s, Report_Pembayaran=%s where ID_Pembayaran=%s",
        (ID_LAYANAN, ID_PELANGGAN, NAMA, REPORT, ID_BAYAR))
        self.koneksiDB.commit()
        alamat.close()

    def dataPembayaran(self):
        alamat=self.koneksiDB.cursor(dictionary=True)
        alamat.execute("SELECT * FROM Pembayaran order by ID_Pembayaran asc")
        return alamat.fetchall()

    def hapusPembayaran(self, ID_BAYAR):
        alamat=self.koneksiDB.cursor()
        alamat.execute("delete from Pembayaran where ID_Pembayaran=%s", (ID_BAYAR,))
        self.koneksiDB.commit()
        alamat.close()
