
def hitung_ongkir (berat_kg, kota, asuransi=False):
    "Menhitung ongkir"
    tarif_dasar = {
        "Yogyakarta": 10000,
        "Surakarta": 8000,
        "Surabaya": 15000
    }

    if kota not in tarif_dasar:
        return "Kota tidak tersedia."

    ongkir = tarif_dasar[kota] + 2000 * berat_kg

    if asuransi:
        ongkir += 3000

    return ongkir

print(hitung_ongkir(2, "Yogyakarta"))         
print(hitung_ongkir(3, "Surabaya", True))