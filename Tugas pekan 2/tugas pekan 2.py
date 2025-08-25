# kasir_cerdas_2_0.py

# --- Fungsi-fungsi ---

def tampilkan_header():
    print("============================================")
    print(" SELAMAT DATANG DI TOKO SERBAGUNA ")
    print("============================================")


def hitung_subtotal(daftar_harga, daftar_jumlah):
    subtotal = 0
    for i in range(len(daftar_harga)):
        subtotal += daftar_harga[i] * daftar_jumlah[i]
    return subtotal


def hitung_diskon(subtotal):
    if subtotal > 200_000:
        persen = 10
    elif subtotal > 100_000:
        persen = 5
    else:
        persen = 0

    jumlah_diskon = subtotal * persen / 100
    return jumlah_diskon, persen


def tampilkan_struk(semua_nama, semua_harga, semua_jumlah, subtotal, total_diskon, persen_diskon):
    print("============================================")
    print(" STRUK PEMBELIAN ANDA")
    print("============================================")
    print("Detail Belanja:")

    for i in range(len(semua_nama)):
        total_per_item = semua_harga[i] * semua_jumlah[i]
        print(f"{i+1}. {semua_nama[i]} ({semua_jumlah[i]} x Rp {semua_harga[i]}) = Rp {total_per_item}")

    print("--------------------------------------------")
    print(f"Subtotal : Rp {subtotal}")
    print(f"Diskon ({persen_diskon}%) : - Rp {total_diskon}")
    print("--------------------------------------------")
    print(f"Total yang harus dibayar: Rp {subtotal - total_diskon}")
    print("============================================")
    print(" TERIMA KASIH TELAH BERBELANJA! ")
    print("============================================")


# --- Program Utama ---
def main():
    daftar_nama_barang = []
    daftar_harga_barang = []
    daftar_jumlah_barang = []

    tampilkan_header()

    print("--- Masukkan Detail Barang ---")
    print("(Ketik 'selesai' di nama barang untuk selesai)")

    while True:
        nama = input("Nama Barang: ")

        if nama.lower() == "selesai":
            break

        try:
            harga = float(input("Harga Satuan (Rp): "))
            jumlah = int(input("Jumlah: "))
        except ValueError:
            print("Input tidak valid, coba lagi!")
            continue

        daftar_nama_barang.append(nama)
        daftar_harga_barang.append(harga)
        daftar_jumlah_barang.append(jumlah)

        print("--- Barang berhasil ditambahkan! ---")

    print("Menghitung total belanja Anda...")

    # Hitung subtotal & diskon
    subtotal = hitung_subtotal(daftar_harga_barang, daftar_jumlah_barang)
    jumlah_diskon, persen_diskon = hitung_diskon(subtotal)

    # Tampilkan struk
    tampilkan_struk(
        daftar_nama_barang,
        daftar_harga_barang,
        daftar_jumlah_barang,
        subtotal,
        jumlah_diskon,
        persen_diskon
    )


if __name__ == "__main__":
    main()
