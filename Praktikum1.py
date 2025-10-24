import random

def Menambahkan(input_list):
    for _ in range(4):
        input_list.append(random.randint(1, 100))

def Menghapus(input_list):
    input_list = [input_list[i] for i in range(len(input_list)) if i % 2 == 0]
    return input_list

def Membalikkan(input_list):
    input_list.reverse()
    return input_list

def Menduplikasi(input_list):
    elemen_pertama = input_list[0]
    input_list.append(elemen_pertama)
    return input_list

def Menghilangkan(input_list):
    nilai_minimum = min(input_list)
    input_list.remove(nilai_minimum)
    return input_list

def Mengurutkan(input_list):
    input_list.sort()
    return input_list

def tampilkan_menu():
    print("Menu:")
    print("1. Menambahkan 4 elemen numerik acak.")
    print("2. Menghapus elemen di indeks ganjil.")
    print("3. Membalik urutan elemen dalam list.")
    print("4. Menggandakan elemen pertama dan menambahkannya ke akhir list.")
    print("5. Mencari dan menghapus elemen dengan nilai terkecil dalam list.")
    print("6. Mengurutkan list secara ascending.")
    print("7. Keluar")

def utama():
    my_list = [5, 3, 8, 2, 7]

    while True:
        print("\nList Asli:", my_list)
        tampilkan_menu()
        pilihan = input("Masukkan pilihan Anda (1-7): ")

        if pilihan == '1':
            Menambahkan(my_list)
        elif pilihan == '2':
            my_list = Menghapus(my_list)
        elif pilihan == '3':
            my_list = Membalikkan(my_list)
        elif pilihan == '4':
            my_list = Menduplikasi(my_list)
        elif pilihan == '5':
            my_list = Menghilangkan(my_list)
        elif pilihan == '6':
            my_list = Mengurutkan(my_list)
        elif pilihan == '7':
            print("Keluar dari program...")
            break
        else:
            print("Pilihan tidak valid. Harap masukkan angka dari 1 hingga 7.")

if __name__ == "__main__":
    utama()
