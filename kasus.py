def reverse_per_kata(kalimat):
    # Membalik setiap kata dalam kalimat tanpa mengubah urutan kata
    # Caranya: pisahkan kalimat jadi list kata, balik tiap kata dengan slicing [::-1],
    # lalu gabungkan kembali dengan spasi
    kata_kata = kalimat.split(" ")
    hasil = []
    for kata in kata_kata:
        hasil.append(kata[::-1])
    return " ".join(hasil)


def urutkan_kalimat(kalimat, urutan):
    # Mengurutkan kata dalam kalimat berdasarkan urutan indeks yang diberikan
    # Caranya: pisahkan kalimat jadi list kata, lalu untuk setiap nomor pada list urutan
    # (dikurangi 1 karena urutan dimulai dari 1), ambil kata pada posisi tersebut
    kata_kata = kalimat.split(" ")
    hasil = []
    for posisi in urutan:
        hasil.append(kata_kata[posisi - 1])
    return " ".join(hasil)


def ganti_vokal(kalimat, opsi):
    # Mengganti huruf vokal dengan simbol tertentu
    # opsi = 1 -> hanya vokal kecil (a,i,u,e,o) diganti
    # opsi = 2 -> hanya vokal kapital (A,I,U,E,O) diganti
    # Caranya: looping setiap karakter, cek apakah karakter termasuk vokal sesuai opsi,
    # jika ya ganti dengan simbol pada kamus pemetaan
    vokal_kecil = {"a": "4", "i": "1", "u": "|_|", "e": "3", "o": "0"}
    vokal_besar = {"A": "4", "I": "1", "U": "|_|", "E": "3", "O": "0"}

    hasil = ""
    for huruf in kalimat:
        if opsi == 1 and huruf in vokal_kecil:
            hasil += vokal_kecil[huruf]
        elif opsi == 2 and huruf in vokal_besar:
            hasil += vokal_besar[huruf]
        else:
            hasil += huruf
    return hasil


# ===== Pengujian Program =====
print(reverse_per_kata("AKU CINTA KAMU"))
# Output: "UKA ATNIC UMAK"

print(urutkan_kalimat("HARI INI SEDANG BELAJAR PYTHON", [5, 1, 4, 3, 2]))
# Output: "PYTHON HARI BELAJAR SEDANG INI"

print(ganti_vokal("Aku Cinta Kamu", 1))
# Output: "Ak|_| C1nt4 K4m|_|"

print(ganti_vokal("Aku Cinta Kamu", 2))
# Output: "4ku Cinta Kamu"