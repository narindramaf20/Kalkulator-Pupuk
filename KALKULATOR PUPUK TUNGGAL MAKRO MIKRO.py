# KALKULATOR PUPUK TUNGGAL MAKRO MIKRO

def hitung_pupuk():
    print("KALKULATOR PUPUK TUNGGAL")

    try:
        # 1. Input Dosis Rekomendasi dari Pengguna (kg/ha)
        dosis_n = float(input("Masukkan dosis rekomendasi Nitrogen (kg/ha) : "))
        dosis_p = float(input("Masukkan dosis rekomendasi Phosphorus (kg/ha) : "))
        dosis_k = float(input("Masukkan dosis rekomendasi Kalium (kg/ha) : "))
        dosis_s = float(input("Masukkan dosis rekomendasi Sulfur (kg/ha) : "))
        dosis_ca = float(input("Masukkan dosis rekomendasi Kalsium (kg/ha) : "))
        dosis_mg = float(input("Masukkan dosis rekomendasi Magnesium (kg/ha) : "))
        dosis_fe = float(input("Masukkan dosis rekomendasi Besi (kg/ha) : "))
        dosis_mn = float(input("Masukkan dosis rekomendasi Mangan (kg/ha) : "))
        dosis_zn = float(input("Masukkan dosis rekomendasi Seng (kg/ha) : "))

        # 2. Input Luas Lahan dari Pengguna (Hektar)
        luas_lahan = float(input("Masukkan luas lahan (ha) : "))

        # 3. Konstanta Kadar Unsur Pupuk Tunggal Standar
        KADAR_UREA = float(input("Masukkan kadar Nitrogen dalam Urea (%) : ")) / 100  # Contoh: 46% N
        KADAR_SP36 = float(input("Masukkan kadar Phosphorus dalam SP-36 (%) : ")) / 100  # Contoh: 36% P2O5
        KADAR_KCL = float(input("Masukkan kadar Kalium dalam KCl (%) : ")) / 100  # Contoh: 60% K2O
        KADAR_S = float(input("Masukkan kadar Sulfur dalam Pupuk Sulfur (%) : ")) / 100  # Contoh: 90% S
        KADAR_CA = float(input("Masukkan kadar Kalsium dalam Pupuk Kalsium (%) : ")) / 100  # Contoh: 20% Ca
        KADAR_MG = float(input("Masukkan kadar Magnesium dalam Pupuk Magnesium (%) : ")) / 100  # Contoh: 10% Mg
        KADAR_FE = float(input("Masukkan kadar Besi dalam Pupuk Besi (%) : ")) / 100  # Contoh: 5% Fe
        KADAR_MN = float(input("Masukkan kadar Mangan dalam Pupuk Mangan (%) : ")) / 100  # Contoh: 5% Mn
        KADAR_ZN = float(input("Masukkan kadar Seng dalam Pupuk Seng (%) : ")) / 100  # Contoh: 5% Zn

        # 4. Rumus Perhitungan Kebutuhan Pupuk Tunggal
        kebutuhan_urea = (dosis_n / KADAR_UREA) * luas_lahan
        kebutuhan_sp36 = (dosis_p / KADAR_SP36) * luas_lahan
        kebutuhan_kcl = (dosis_k / KADAR_KCL) * luas_lahan
        kebutuhan_s = (dosis_s / KADAR_S) * luas_lahan
        kebutuhan_ca = (dosis_ca / KADAR_CA) * luas_lahan
        kebutuhan_mg = (dosis_mg / KADAR_MG) * luas_lahan
        kebutuhan_fe = (dosis_fe / KADAR_FE) * luas_lahan
        kebutuhan_mn = (dosis_mn / KADAR_MN) * luas_lahan
        kebutuhan_zn = (dosis_zn / KADAR_ZN) * luas_lahan

        # 5. Menampilkan Hasil Perhitungan Kebutuhan Pupuk Tunggal
        print("\nHasil Analisis Kebutuhan Pupuk Tunggal:")
        print(f"Luas Lahan yang Diolah: {luas_lahan:.2f} ha")
        print(f"Kebutuhan Urea (kg): {kebutuhan_urea:.2f}")
        print(f"Kebutuhan SP-36 (kg): {kebutuhan_sp36:.2f}")
        print(f"Kebutuhan KCl (kg): {kebutuhan_kcl:.2f}")
        print(f"Kebutuhan Sulfur (kg): {kebutuhan_s:.2f}")
        print(f"Kebutuhan Kalsium (kg): {kebutuhan_ca:.2f}")
        print(f"Kebutuhan Magnesium (kg): {kebutuhan_mg:.2f}")
        print(f"Kebutuhan Besi (kg): {kebutuhan_fe:.2f}")
        print(f"Kebutuhan Mangan (kg): {kebutuhan_mn:.2f}")
        print(f"Kebutuhan Seng (kg): {kebutuhan_zn:.2f}")

    except ValueError:
        print("Input tidak valid. Pastikan Anda memasukkan angka yang benar.")


if __name__ == "__main__":
    hitung_pupuk()

