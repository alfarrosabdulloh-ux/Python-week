# ============================================
#  APLIKASI POLLING SEDERHANA
# ============================================

# Struktur data survei
SURVEI = [
    {
        "pertanyaan": "Apa bahasa pemrograman favoritmu?",
        "opsi": ["Python", "JavaScript", "Java", "C++"]
    },
    {
        "pertanyaan": "Apa sistem operasi yang paling sering kamu gunakan?",
        "opsi": ["Windows", "macOS", "Linux"]
    },
    {
        "pertanyaan": "Tim mana yang akan menang di final piala dunia?",
        "opsi": ["Argentina", "Prancis", "Brasil", "Jerman"]
    }
]

# Inisialisasi hasil polling
hasil_polling = {}
for item_survei in SURVEI:
    for opsi in item_survei["opsi"]:
        hasil_polling[opsi] = 0

print("============================================")
print(" SELAMAT DATANG DI APLIKASI POLLING")
print("============================================")

# Loop utama untuk setiap pertanyaan
for idx, item_survei in enumerate(SURVEI, start=1):
    print(f"\nPertanyaan {idx}: {item_survei['pertanyaan']}")
    for opsi in item_survei["opsi"]:
        print(f" - {opsi}")

    # Validasi input
    while True:
        jawaban = input("Jawaban Anda: ").strip()
        if jawaban in item_survei["opsi"]:
            hasil_polling[jawaban] += 1
            print(f"> {jawaban}")
            print("--- Terima kasih! ---")
            break
        else:
            print(f"> {jawaban}")
            print("Jawaban tidak valid. Silakan pilih dari opsi yang tersedia.")

# Menampilkan hasil polling
print("\n============================================")
print(" HASIL POLLING")
print("============================================")

total_suara = sum(hasil_polling.values())

for opsi, jumlah in hasil_polling.items():
    if total_suara > 0:
        persen = (jumlah / total_suara) * 100
    else:
        persen = 0
    print(f"{opsi} : {jumlah} suara ({persen:.2f}%)")

print("============================================")

# BONUS: Simpan hasil ke file
with open("hasil_polling.txt", "w", encoding="utf-8") as f:
    f.write("HASIL POLLING\n")
    f.write("============================================\n")
    for opsi, jumlah in hasil_polling.items():
        persen = (jumlah / total_suara) * 100 if total_suara > 0 else 0
        f.write(f"{opsi} : {jumlah} suara ({persen:.2f}%)\n")
    f.write("============================================\n")

print("\nHasil polling juga telah disimpan ke 'hasil_polling.txt'")
