<<<<<<< HEAD
import calendar
from datetime import date
import tkinter as tk
from tkinter import messagebox

from Logika import format_tanggal, toggle_check_tanggal, simpan_data

NAMA_BULAN = [
    "",
    "Januari",
    "Februari",
    "Maret",
    "April",
    "Mei",
    "Juni",
    "Juli",
    "Agustus",
    "September",
    "Oktober",
    "November",
    "Desember",
]
HARI_GRID = ["Sen", "Sel", "Rab", "Kam", "Jum", "Sab", "Min"]


class StreakStrikeApp:
    def __init__(self, root, kegiatan):
        self.root = root
        self.kegiatan = kegiatan

        root.title("Streak Strike!")
        root.geometry("620x520")
        root.resizable(True, True)

        hari_ini = date.today()
        self.tahun_aktif = hari_ini.year
        self.bulan_aktif = hari_ini.month

        # Judul & Nama Kegiatan
        tk.Label(root, text="Streak Strike!", font=("Arial", 16, "bold")).pack(pady=(12, 2))
        tk.Label(root, text=f"Kegiatan: {self.kegiatan.nama_kegiatan}", font=("Arial", 11)).pack(pady=(0, 8))

        # Info Current Streak & Best Streak
        frame_info = tk.Frame(root)
        frame_info.pack(pady=5)

        self.label_current = tk.Label(frame_info, text="Current Streak: 0 hari", font=("Arial", 11, "bold"))
        self.label_current.pack(side="left", padx=15)

        self.label_best = tk.Label(frame_info, text="Best Streak: 0 hari", font=("Arial", 11, "bold"))
        self.label_best.pack(side="left", padx=15)

        # Navigasi Bulan (< Bulan Lalu | Nama Bulan | Bulan Depan >)
        frame_nav = tk.Frame(root)
        frame_nav.pack(pady=(12, 6))

        tk.Button(frame_nav, text="< Bulan Lalu", command=self.bulan_lalu, width=12).pack(side="left", padx=8)

        self.label_bulan = tk.Label(frame_nav, text="", font=("Arial", 12, "bold"), width=18)
        self.label_bulan.pack(side="left", padx=8)

        tk.Button(frame_nav, text="Bulan Depan >", command=self.bulan_depan, width=12).pack(side="left", padx=8)

        # Wadah Grid Kalender
        self.frame_kalender = tk.Frame(root)
        self.frame_kalender.pack(pady=10)

        # Label Status di Bawah
        self.label_status = tk.Label(root, text="Klik tanggal pada kalender untuk check/uncheck.", fg="gray")
        self.label_status.pack(pady=(10, 5))

        # Tampilkan data awal ke layar
        self.update_tampilan()

    def bulan_lalu(self):
        if self.bulan_aktif == 1:
            self.bulan_aktif = 12
            self.tahun_aktif -= 1
        else:
            self.bulan_aktif -= 1
        self.gambar_kalender()

    def bulan_depan(self):
        if self.bulan_aktif == 12:
            self.bulan_aktif = 1
            self.tahun_aktif += 1
        else:
            self.bulan_aktif += 1
        self.gambar_kalender()

    def klik_tanggal(self, iso_tgl):
            berhasil, pesan, rekor_baru = toggle_check_tanggal(self.kegiatan, iso_tgl)
            if not berhasil:
                messagebox.showerror("Error", pesan)
                return

            simpan_data(self.kegiatan)

            if rekor_baru:
                self.label_status.config(
                    text=f"STRIKE!!! {pesan} Best Streak sekarang {self.kegiatan.best_streak} hari!",
                    fg="dark goldenrod",
                )
            else:
                self.label_status.config(text=pesan, fg="gray")

            self.update_tampilan(rekor_baru=rekor_baru)

            self.update_tampilan(rekor_baru=rekor_baru)

    def gambar_kalender(self):
        # Hapus isi kalender lama
        for widget in self.frame_kalender.winfo_children():
            widget.destroy()

        # Update judul bulan
        self.label_bulan.config(text=f"{NAMA_BULAN[self.bulan_aktif]} {self.tahun_aktif}")

        # Buat header nama hari (Sen - Min)
        for kolom in range(7):
            tk.Label(
                self.frame_kalender,
                text=HARI_GRID[kolom],
                font=("Arial", 10, "bold"),
                width=9,
            ).grid(row=0, column=kolom, padx=2, pady=4)

        hari_ini_iso = format_tanggal(date.today())
        minggu_bulan = calendar.monthcalendar(self.tahun_aktif, self.bulan_aktif)

        # Buat kotak tanggal per minggu
        for baris, minggu in enumerate(minggu_bulan, start=1):
            for kolom in range(7):
                tgl_angka = minggu[kolom]

                if tgl_angka == 0:
                    tk.Label(self.frame_kalender, text="", width=9, height=2).grid(
                        row=baris, column=kolom, padx=2, pady=2
                    )
                else:
                    iso_tgl = format_tanggal(date(self.tahun_aktif, self.bulan_aktif, tgl_angka))
                    sudah_check = iso_tgl in self.kegiatan.tanggal_tercheck
                    is_hari_ini = iso_tgl == hari_ini_iso

                    if sudah_check:
                        warna_bg = "lightgreen"
                        teks_tombol = f"{tgl_angka} ✓"
                    else:
                        warna_bg = "lightcoral"
                        teks_tombol = str(tgl_angka)

                    if is_hari_ini:
                        teks_tombol = teks_tombol + "\n(Hari ini)"

                    btn = tk.Button(
                        self.frame_kalender,
                        text=teks_tombol,
                        bg=warna_bg,
                        width=9,
                        height=2,
                        command=lambda t=iso_tgl: self.klik_tanggal(t),
                    )
                    btn.grid(row=baris, column=kolom, padx=2, pady=2)

    def update_tampilan(self, rekor_baru=False):
        streak = self.kegiatan.current_streak

        if streak >= 14:
            badge = " 🔥👑"
            warna = "dark goldenrod"
        elif streak >= 7:
            badge = " 🔥🔥"
            warna = "dark orange"
        elif streak >= 1:
            badge = " 🔥"
            warna = "green"
        else:
            badge = ""
            warna = "black"

        self.label_current.config(
            text=f"Current Streak: {streak} hari{badge}",
            fg=warna,
        )

        if rekor_baru:
            teks_best = f"!!!STRIKE!!! SEBANYAK {self.kegiatan.best_streak} hari"
            warna_best = "dark goldenrod"
        else:
            teks_best = f"Best Streak: {self.kegiatan.best_streak} hari"
            warna_best = "black"

        self.label_best.config(
            text=teks_best,
            fg=warna_best,
        )
=======
import calendar
from datetime import date
import tkinter as tk
from tkinter import messagebox

from Logika import format_tanggal, toggle_check_tanggal

NAMA_BULAN = [
    "",
    "Januari",
    "Februari",
    "Maret",
    "April",
    "Mei",
    "Juni",
    "Juli",
    "Agustus",
    "September",
    "Oktober",
    "November",
    "Desember",
]
HARI_GRID = ["Sen", "Sel", "Rab", "Kam", "Jum", "Sab", "Min"]


class StreakStrikeApp:
    def __init__(self, root, kegiatan):
        self.root = root
        self.kegiatan = kegiatan

        root.title("Streak Strike!")
        root.geometry("620x520")
        root.resizable(True, True)

        hari_ini = date.today()
        self.tahun_aktif = hari_ini.year
        self.bulan_aktif = hari_ini.month

        # Judul & Nama Kegiatan
        tk.Label(root, text="Streak Strike!", font=("Arial", 16, "bold")).pack(pady=(12, 2))
        tk.Label(root, text=f"Kegiatan: {self.kegiatan.nama_kegiatan}", font=("Arial", 11)).pack(pady=(0, 8))

        # Info Current Streak & Best Streak
        frame_info = tk.Frame(root)
        frame_info.pack(pady=5)

        self.label_current = tk.Label(frame_info, text="Current Streak: 0 hari", font=("Arial", 11, "bold"))
        self.label_current.pack(side="left", padx=15)

        self.label_best = tk.Label(frame_info, text="Best Streak: 0 hari", font=("Arial", 11, "bold"))
        self.label_best.pack(side="left", padx=15)

        # Navigasi Bulan (< Bulan Lalu | Nama Bulan | Bulan Depan >)
        frame_nav = tk.Frame(root)
        frame_nav.pack(pady=(12, 6))

        tk.Button(frame_nav, text="< Bulan Lalu", command=self.bulan_lalu, width=12).pack(side="left", padx=8)

        self.label_bulan = tk.Label(frame_nav, text="", font=("Arial", 12, "bold"), width=18)
        self.label_bulan.pack(side="left", padx=8)

        tk.Button(frame_nav, text="Bulan Depan >", command=self.bulan_depan, width=12).pack(side="left", padx=8)

        # Wadah Grid Kalender
        self.frame_kalender = tk.Frame(root)
        self.frame_kalender.pack(pady=10)

        # Label Status di Bawah
        self.label_status = tk.Label(root, text="Klik tanggal pada kalender untuk check/uncheck.", fg="gray")
        self.label_status.pack(pady=(10, 5))

        # Tampilkan data awal ke layar
        self.update_tampilan()

    def bulan_lalu(self):
        if self.bulan_aktif == 1:
            self.bulan_aktif = 12
            self.tahun_aktif -= 1
        else:
            self.bulan_aktif -= 1
        self.gambar_kalender()

    def bulan_depan(self):
        if self.bulan_aktif == 12:
            self.bulan_aktif = 1
            self.tahun_aktif += 1
        else:
            self.bulan_aktif += 1
        self.gambar_kalender()

    def klik_tanggal(self, iso_tgl):
        berhasil, pesan, rekor_baru = toggle_check_tanggal(self.kegiatan, iso_tgl)
        if not berhasil:
            messagebox.showerror("Error", pesan)
            return

        if rekor_baru:
            self.label_status.config(
                text=f"STRIKE!!! {pesan} Best Streak sekarang {self.kegiatan.best_streak} hari!",
                fg="dark goldenrod",
            )
        else:
            self.label_status.config(text=pesan, fg="gray")

        self.update_tampilan(rekor_baru=rekor_baru)

    def gambar_kalender(self):
        # Hapus isi kalender lama
        for widget in self.frame_kalender.winfo_children():
            widget.destroy()

        # Update judul bulan
        self.label_bulan.config(text=f"{NAMA_BULAN[self.bulan_aktif]} {self.tahun_aktif}")

        # Buat header nama hari (Sen - Min)
        for kolom in range(7):
            tk.Label(
                self.frame_kalender,
                text=HARI_GRID[kolom],
                font=("Arial", 10, "bold"),
                width=9,
            ).grid(row=0, column=kolom, padx=2, pady=4)

        hari_ini_iso = format_tanggal(date.today())
        minggu_bulan = calendar.monthcalendar(self.tahun_aktif, self.bulan_aktif)

        # Buat kotak tanggal per minggu
        for baris, minggu in enumerate(minggu_bulan, start=1):
            for kolom in range(7):
                tgl_angka = minggu[kolom]

                if tgl_angka == 0:
                    tk.Label(self.frame_kalender, text="", width=9, height=2).grid(
                        row=baris, column=kolom, padx=2, pady=2
                    )
                else:
                    iso_tgl = format_tanggal(date(self.tahun_aktif, self.bulan_aktif, tgl_angka))
                    sudah_check = iso_tgl in self.kegiatan.tanggal_tercheck
                    is_hari_ini = iso_tgl == hari_ini_iso

                    if sudah_check:
                        warna_bg = "lightgreen"
                        teks_tombol = f"{tgl_angka} ✓"
                    else:
                        warna_bg = "lightcoral"
                        teks_tombol = str(tgl_angka)

                    if is_hari_ini:
                        teks_tombol = teks_tombol + "\n(Hari ini)"

                    btn = tk.Button(
                        self.frame_kalender,
                        text=teks_tombol,
                        bg=warna_bg,
                        width=9,
                        height=2,
                        command=lambda t=iso_tgl: self.klik_tanggal(t),
                    )
                    btn.grid(row=baris, column=kolom, padx=2, pady=2)

    def update_tampilan(self, rekor_baru=False):
        streak = self.kegiatan.current_streak

        if streak >= 14:
            badge = " 🔥👑"
            warna = "dark goldenrod"
        elif streak >= 7:
            badge = " 🔥🔥"
            warna = "dark orange"
        elif streak >= 1:
            badge = " 🔥"
            warna = "green"
        else:
            badge = ""
            warna = "black"

        self.label_current.config(
            text=f"Current Streak: {streak} hari{badge}",
            fg=warna,
        )

        if rekor_baru:
            teks_best = f"!!!STRIKE!!! SEBANYAK {self.kegiatan.best_streak} hari"
            warna_best = "dark goldenrod"
        else:
            teks_best = f"Best Streak: {self.kegiatan.best_streak} hari"
            warna_best = "black"

        self.label_best.config(
            text=teks_best,
            fg=warna_best,
        )
>>>>>>> cf42eeca967786301bedce5dbe267e5e60830388
        self.gambar_kalender()