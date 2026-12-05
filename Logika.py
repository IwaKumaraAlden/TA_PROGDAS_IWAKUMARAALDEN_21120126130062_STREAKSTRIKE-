<<<<<<< HEAD
from datetime import date
import os

class StreakKegiatan:
    def __init__(self, nama_kegiatan="Belajar", tanggal_tercheck=None, best_streak=0):
        self.nama_kegiatan = nama_kegiatan
        if tanggal_tercheck is None:
            self.tanggal_tercheck = []
        else:
            self.tanggal_tercheck = list(tanggal_tercheck)
        self.current_streak = 0
        self.best_streak = best_streak

'''
=================================================main=================================================================
'''

def Objek_tanggal(teks_tanggal):
    bagian = teks_tanggal.strip().split("-")
    tahun = int(bagian[0])
    bulan = int(bagian[1])
    hari = int(bagian[2])
    return date(tahun, bulan, hari)


def format_tanggal(obj_tanggal):
    return obj_tanggal.strftime("%Y-%m-%d")


def hitung_streak(kegiatan):

    best_sebelumnya = kegiatan.best_streak
    rekor_baru = False

    if len(kegiatan.tanggal_tercheck) == 0:
        kegiatan.current_streak = 0
        kegiatan.best_streak = 0
        return False

    kumpulan_unik = set()
    for t in kegiatan.tanggal_tercheck:
        tgl_obj = Objek_tanggal(t)
        kumpulan_unik.add(format_tanggal(tgl_obj))

    daftar_urut = sorted(kumpulan_unik)
    kegiatan.tanggal_tercheck = daftar_urut

    runtunan = 1
    terbaik = 1
    tgl_sebelumnya = Objek_tanggal(daftar_urut[0])

    for i in range(1, len(daftar_urut)):
        tgl_sekarang = Objek_tanggal(daftar_urut[i])
        selisih = (tgl_sekarang - tgl_sebelumnya).days

        if selisih == 1:
            runtunan += 1
        else:
            runtunan = 1

        if runtunan > terbaik:
            terbaik = runtunan

        tgl_sebelumnya = tgl_sekarang

    hari_ini = date.today()
    jarak_ke_hari_ini = (hari_ini - tgl_sebelumnya).days

    if jarak_ke_hari_ini == 0 or jarak_ke_hari_ini == 1:
        kegiatan.current_streak = runtunan
    else:
        kegiatan.current_streak = 0

    if terbaik > kegiatan.best_streak:
        kegiatan.best_streak = terbaik

    if best_sebelumnya > 0 and kegiatan.best_streak > best_sebelumnya:
        rekor_baru = True

    return rekor_baru

def toggle_check_tanggal(kegiatan, iso_tgl):
    try:
        tgl_valid = format_tanggal(Objek_tanggal(iso_tgl))
        tgl_obj = Objek_tanggal(iso_tgl)
    except (ValueError, IndexError):
        return False, "Format tanggal tidak valid."

    hari_ini = date.today()
    if tgl_obj != hari_ini:
        return False, "Tidak bisa mencatat progres untuk tanggal di masa depan."
    if tgl_obj < date(hari_ini.year - 1, hari_ini.month, hari_ini.day):
        return False, "Tidak bisa mencatat progres untuk tanggal lebih dari 1 tahun yang lalu."

    if tgl_valid in kegiatan.tanggal_tercheck:
        kegiatan.tanggal_tercheck.remove(tgl_valid)
        pesan = f"Progres pada {tgl_valid} dibatalkan."
    else:
        kegiatan.tanggal_tercheck.append(tgl_valid)
        pesan = f"Progres pada {tgl_valid} berhasil dicatat."

    rekor_baru = hitung_streak(kegiatan)
    return True, pesan, rekor_baru

def simpan_data(kegiatan, nama_file="data_streak.txt"):
    """Menyimpan data kegiatan ke file teks (.txt)."""
    tanggal_gabung = ",".join(kegiatan.tanggal_tercheck)
    with open(nama_file, "w", encoding="utf-8") as f:
        f.write(f"nama_kegiatan={kegiatan.nama_kegiatan}\n")
        f.write(f"best_streak={kegiatan.best_streak}\n")
        f.write(f"tanggal={tanggal_gabung}\n")


def muat_data(nama_file="data_streak.txt", default_kegiatan="Latihan Coding"):
    """Memuat data kegiatan dari file teks (.txt), atau membuat baru jika belum ada."""
    if not os.path.exists(nama_file):
        kegiatan_baru = StreakKegiatan(nama_kegiatan=default_kegiatan)
        simpan_data(kegiatan_baru, nama_file)
        return kegiatan_baru

    nama = default_kegiatan
    best = 0
    daftar_tanggal = []

    with open(nama_file, "r", encoding="utf-8") as f:
        for baris in f:
            baris = baris.strip()
            if "=" not in baris:
                continue
            kunci, nilai = baris.split("=", 1)

            if kunci == "nama_kegiatan" and nilai:
                nama = nilai
            elif kunci == "best_streak":
                try:
                    best = int(nilai)
                except ValueError:
                    best = 0
            elif kunci == "tanggal" and nilai:
                daftar_tanggal = [t.strip() for t in nilai.split(",") if t.strip()]

    kegiatan = StreakKegiatan(
        nama_kegiatan=nama,
        tanggal_tercheck=daftar_tanggal,
        best_streak=best,
    )
    hitung_streak(kegiatan)
    return kegiatan
=======
from datetime import date

class StreakKegiatan:
    def __init__(self, nama_kegiatan="Belajar", tanggal_tercheck=None, best_streak=0):
        self.nama_kegiatan = nama_kegiatan
        if tanggal_tercheck is None:
            self.tanggal_tercheck = []
        else:
            self.tanggal_tercheck = list(tanggal_tercheck)
        self.current_streak = 0
        self.best_streak = best_streak

'''
=================================================main=================================================================
'''

def Objek_tanggal(teks_tanggal):
    bagian = teks_tanggal.strip().split("-")
    tahun = int(bagian[0])
    bulan = int(bagian[1])
    hari = int(bagian[2])
    return date(tahun, bulan, hari)


def format_tanggal(obj_tanggal):
    return obj_tanggal.strftime("%Y-%m-%d")


def hitung_streak(kegiatan):

    best_sebelumnya = kegiatan.best_streak
    rekor_baru = False

    if len(kegiatan.tanggal_tercheck) == 0:
        kegiatan.current_streak = 0
        kegiatan.best_streak = 0
        return False

    kumpulan_unik = set()
    for t in kegiatan.tanggal_tercheck:
        tgl_obj = Objek_tanggal(t)
        kumpulan_unik.add(format_tanggal(tgl_obj))

    daftar_urut = sorted(kumpulan_unik)
    kegiatan.tanggal_tercheck = daftar_urut

    runtunan = 1
    terbaik = 1
    tgl_sebelumnya = Objek_tanggal(daftar_urut[0])

    for i in range(1, len(daftar_urut)):
        tgl_sekarang = Objek_tanggal(daftar_urut[i])
        selisih = (tgl_sekarang - tgl_sebelumnya).days

        if selisih == 1:
            runtunan += 1
        else:
            runtunan = 1

        if runtunan > terbaik:
            terbaik = runtunan

        tgl_sebelumnya = tgl_sekarang

    hari_ini = date.today()
    jarak_ke_hari_ini = (hari_ini - tgl_sebelumnya).days

    if jarak_ke_hari_ini == 0 or jarak_ke_hari_ini == 1:
        kegiatan.current_streak = runtunan
    else:
        kegiatan.current_streak = 0

    if terbaik > kegiatan.best_streak:
        kegiatan.best_streak = terbaik

    if best_sebelumnya > 0 and kegiatan.best_streak > best_sebelumnya:
        rekor_baru = True

    return rekor_baru

def toggle_check_tanggal(kegiatan, iso_tgl):
    try:
        tgl_valid = format_tanggal(Objek_tanggal(iso_tgl))
    except (ValueError, IndexError):
        return False, "Format tanggal tidak valid."

    if tgl_valid in kegiatan.tanggal_tercheck:
        kegiatan.tanggal_tercheck.remove(tgl_valid)
        pesan = f"Progres pada {tgl_valid} dibatalkan."
    else:
        kegiatan.tanggal_tercheck.append(tgl_valid)
        pesan = f"Progres pada {tgl_valid} berhasil dicatat."

    rekor_baru = hitung_streak(kegiatan)
    return True, pesan, rekor_baru
>>>>>>> cf42eeca967786301bedce5dbe267e5e60830388
