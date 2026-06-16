# PROGRAM KALKULATOR PUPUK TUNGGAL

def hitung_pupuk():
    print("KALKULATOR PUPUK TUNGGAL")

    try:
        # 1. Input Dosis Rekomendasi dari Pengguna (kg/ha)
        dosis_n = float(input("Masukkan dosis rekomendasi Nitrogen (kg/ha) : "))
        dosis_p = float(input("Masukkan dosis rekomendasi Phosphorus (kg/ha) : "))
        dosis_k = float(input("Masukkan dosis rekomendasi Kalium (kg/ha) : "))
        
        # 2. Input Luas Lahan dari Pengguna (Hektar)
        luas_lahan = float(input("Masukkan luas lahan (ha) : "))

        # 3. Konstanta Kadar Unsur Pupuk Tunggal Standar
        KADAR_UREA = float(input("Masukkan kadar Nitrogen dalam Urea (%) : ")) / 100  # Contoh: 46% N
        KADAR_SP36 = float(input("Masukkan kadar Phosphorus dalam SP-36 (%) : ")) / 100  # Contoh: 36% P2O5
        KADAR_KCL = float(input("Masukkan kadar Kalium dalam KCl (%) : ")) / 100  # Contoh: 60% K2O
        
        # 4. Rumus Perhitungan Kebutuhan Pupuk Tunggal
        kebutuhan_urea = (dosis_n / KADAR_UREA) * luas_lahan
        kebutuhan_sp36 = (dosis_p / KADAR_SP36) * luas_lahan
        kebutuhan_kcl = (dosis_k / KADAR_KCL) * luas_lahan

        # 5. Menampilkan Hasil Perhitungan Kebutuhan Pupuk Tunggal
        print("\nHasil Analisis Kebutuhan Pupuk Tunggal:")
        print(f"Luas Lahan yang Diolah: {luas_lahan:.2f} ha")
        print(f"Kebutuhan Urea (kg): {kebutuhan_urea:.2f}")
        print(f"Kebutuhan SP-36 (kg): {kebutuhan_sp36:.2f}")
        print(f"Kebutuhan KCl (kg): {kebutuhan_kcl:.2f}")

    except ValueError:
        print("Input tidak valid. Pastikan Anda memasukkan angka yang benar.")


if __name__ == "__main__":
    hitung_pupuk()

