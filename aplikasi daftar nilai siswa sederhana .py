# Aplikasi Daftar Nilai Siswa

data_siswa = []  # array untuk menyimpan data siswa

while True:
    print("\n=== Aplikasi Daftar Nilai Siswa ===")
    print("1. Tambah data siswa")
    print("2. Tampilkan semua data")
    print("3. Tampilkan nilai rata-rata, nilai tertinggi dan nilai terendah")
    print("4. Cari siswa berdasarkan nama")

    pilihan = input("Pilih menu [1-4]: ")

    # 1. Tambah data siswa
    if pilihan == "1":
        nama = input("Masukkan nama siswa: ")
        nilai = int(input("Masukkan nilai siswa: "))
        data_siswa.append({"nama": nama, "nilai": nilai})
        print("Data siswa berhasil ditambahkan.")

    # 2. Tampilkan semua data
    elif pilihan == "2":
        if len(data_siswa) == 0:
            print("Belum ada data siswa.")
        else:
            print("\nDaftar Nilai Siswa:")
            for i, siswa in enumerate(data_siswa, start=1):
                print(f"{i}. {siswa['nama']} - {siswa['nilai']}")

    # 3. Statistik nilai
    elif pilihan == "3":
        if len(data_siswa) == 0:
            print("Belum ada data untuk ditampilkan.")
        else:
            nilai_list = [siswa["nilai"] for siswa in data_siswa]
            rata_rata = sum(nilai_list) / len(nilai_list)
            print("Rata-rata nilai :", rata_rata)
            print("Nilai tertinggi :", max(nilai_list))
            print("Nilai terendah  :", min(nilai_list))

    # 4. Cari siswa
    elif pilihan == "4":
        cari = input("Masukkan nama siswa yang dicari: ")
        ditemukan = False

        for siswa in data_siswa:
            if siswa["nama"].lower() == cari.lower():
                print(f"Siswa ditemukan: {siswa['nama']} - {siswa['nilai']}")
                ditemukan = True
                break

        if not ditemukan:
            print("Siswa tidak ditemukan.")

    else:
        print("Pilihan tidak valid.")

    # Pertanyaan mengulang kembali
    ulang = input("\nIngin mengulang kembali? (iya/tidak): ")
    if ulang.lower() != "iya":
        print("Program selesai.")
        break
