import tkinter as tk

from Logika import hitung_streak
from Logika import muat_data
from gui import StreakStrikeApp



if __name__ == "__main__":
    kegiatan = muat_data("data_streak.txt", default_kegiatan="Latihan Coding")
    hitung_streak(kegiatan)

    root = tk.Tk()
    app = StreakStrikeApp(root, kegiatan)
    root.mainloop()