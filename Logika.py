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