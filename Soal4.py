def jadwal_hari(hari):
    """Menampilkan jadwal kuliah berdasarkan hari dengan mengecek satu per satu isi list."""
    jadwal = [
        ("Senin", "Algoritma dan Pemrograman"),
        ("Selasa", "Struktur Data"),
        ("Rabu", "Basis Data"),
        ("Kamis", "Jaringan Komputer"),
        ("Jumat", "Pemrograman Web")
    ]


    for h, matkul in jadwal:
        if h.lower() == hari.lower():
            return f"Jadwal hari {h}: {matkul}"
    
    return "Tidak ada jadwal untuk hari tersebut."


# Contoh pemanggilan
print(jadwal_hari("Rabu"))
print(jadwal_hari("Minggu"))