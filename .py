# Membuka file (akan dibuat otomatis jika belum ada)
file = open("data_mahasiswa.txt", "w")

# Menulis data mahasiswa
file.write("Andi\n")
file.write("Budi\n")
file.write("Citra\n")

file.close()

print("Data mahasiswa berhasil disimpan.")

file = open("data_mahasiswa.txt", "r")

for nomor, nama in enumerate(file, start=1):
    print(f"{nomor}. {nama.strip()}")

file.close()

import os

if os.path.exists("log.txt"):
    print("Isi file log.txt:")
    
    file = open("log.txt", "r")
    print(file.read())
    file.close()

else:
    file = open("log.txt", "w")
    file.write("Log dimulai")
    file.close()

    print("File log.txt dibuat.")

import os
import shutil

# Membuat folder arsip jika belum ada
if not os.path.exists("arsip"):
    os.mkdir("arsip")

# Memindahkan file
shutil.move("data_mahasiswa.txt", "arsip/data_mahasiswa.txt")

print("File berhasil dipindahkan ke folder arsip.")