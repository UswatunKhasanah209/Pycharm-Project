import numpy as np


def min_max_scaling(array):
    min_val = np.min(array)
    max_val = np.max(array)
    normalized_array = (array - min_val) / (max_val - min_val)
    return normalized_array


def sort_array_desc(array):
    return np.sort(array)[::-1]


# Buat array dengan elemen numerik acak
array_acak = np.random.randint(1, 100, size=10)  # Array dengan bilangan bulat acak antara 1 dan 100

while True:
    print("\nMenu:")
    print("1. Tampilkan array asli")
    print("2. Normalisasi array menggunakan Min-Max Scaling")
    print("3. Urutkan array dari nilai terbesar ke terkecil")
    print("4. Keluar")

    choice = input("Pilih menu: ")

    if choice == '1':
        print("Array asli (bilangan bulat):")
        print(array_acak)
    elif choice == '2':
        normalized_array = min_max_scaling(array_acak)
        print("Array setelah dinormalisasi menggunakan Min-Max Scaling:")
        print(normalized_array)
    elif choice == '3':
        sorted_array = sort_array_desc(array_acak)
        print("Array setelah diurutkan dari nilai terbesar ke terkecil:")
        print(sorted_array)
    elif choice == '4':
        print("Terima kasih! Keluar dari program.")
        break
    else:
        print("Menu tidak valid. Silakan pilih lagi.")
