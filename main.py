import tkinter as tk

from Logika import hitung_streak
from Logika import StreakKegiatan
from gui import StreakStrikeApp



if __name__ == "__main__":
    kegiatan = StreakKegiatan(nama_kegiatan="Belajar")
    hitung_streak(kegiatan)

    root = tk.Tk()
    app = StreakStrikeApp(root, kegiatan)
    root.mainloop()