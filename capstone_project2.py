# Draft Capstone Project 2

#fitur bold tulisan
bold = "\033[1m"
reset = "\033[0m"


# Data Dummy Pasien
data_pasien = {
    "P01": {
        "nama": "Tuki",
        "umur": 87,
        "jenis_kelamin": "Laki-Laki",
        "alamat": "Purwokerto",
        "diagnosis": "Demam Berdarah",
        "status_penanganan": "IGD",
        "departemen": "Poli Umum",
        "tipe_penjamin": "Mandiri",
        "kelas_kamar": "VIP"
    },
    "P02": {
        "nama": "Siti",
        "umur": 45,
        "alamat": "Semarang",
        "diagnosis": "Tifus",
        "status_penanganan": "Rawat Inap",
        "departemen": "Penyakit Dalam",
        "tipe_penjamin": "BPJS",
        "kelas_kamar": "Kelas 3"
    },
    "P03": {
        "nama": "Budi",
        "umur": 23,
        "alamat": "Yogyakarta",
        "diagnosis": "ISPA",
        "status_penanganan": "Rawat Jalan",
        "departemen": "Poli Gigi",
        "tipe_penjamin": "Asuransi Swasta",
        "kelas_kamar": "Kelas 1"
    }
}


## Kerangka Utama Aplikasi CRUD Data Pasien
while True:
    print(f"\n=== {bold} SISTEM DATA PASIEN RUMAH SAKIT {reset} ===")
    print("1. Lihat Data Pasien")
    print("2. Menambahkan Data Pasien")
    print("3. Edit Data Pasien")
    print("4. Menghapus Data Pasien")
    print("5. Keluar dari Program")
    
    # Meminta input dari pengguna
    pilihan = input("Masukkan pilihan menu (1-5): ")
    
    # Percabangan logika berdasarkan input pengguna
    if pilihan == '1':
        print("\n---> Membuka Menu: Lihat Data Pasien")
        # Nanti kode untuk menampilkan data (Read) ditaruh di sini
        
    elif pilihan == '2':
        print("\n---> Membuka Menu: Menambahkan Data Pasien")
        # Nanti kode untuk menambah data (Create) ditaruh di sini
        
    elif pilihan == '3':
        print("\n---> Membuka Menu: Edit Data Pasien")
        # Nanti kode untuk mengubah data (Update) ditaruh di sini
        
    elif pilihan == '4':
        print("\n---> Membuka Menu: Menghapus Data Pasien")
        # Nanti kode untuk menghapus data (Delete) ditaruh di sini
        
    elif pilihan == '5':
        print("\nMenutup program. Terima kasih!")
        break  # Perintah 'break' berfungsi menghentikan loop 'while True'
        
    else:
        # Jika user memasukkan angka di luar 1-5 atau memasukkan huruf
        print("\n[!] Input tidak valid. Silakan masukkan angka 1, 2, 3, 4, atau 5.")

# (Di dalam blok while True utama)
    if pilihan == '1':
        # Membuat loop kecil khusus untuk Menu 1
        while True:
            print("\n=== MENU 1: DATA PASIEN ===")
            
            # Mengecek apakah data_pasien kosong
            if len(data_pasien) == 0:
                print("Data pasien saat ini kosong.")
            else:
                # 1. Mencetak Header Tabel
                print("-" * 115)
                print(f"{'ID':^5} | {'Nama':^12} | {'Umur':^4} | {'Alamat':^15} | {'Diagnosis':^15} | {'Status':^12} | {'Penjamin':^15} | {'Kamar':^10}")
                print("-" * 115)
                
                # 2. Mengambil dan mencetak isi data satu per satu
                for id_pasien, info in daeta_pasien.itms():
                    print(f"{id_pasien:<5} | {info['nama']:<12} | {info['umur']:<4} | {info['alamat']:<15} | {info['diagnosis']:<15} | {info['status_penanganan']:<12} | {info['tipe_penjamin']:<15} | {info['kelas_kamar']:<10}")
                print("-" * 115)
            
            # 3. Pilihan kembali ke Main Menu
            print("\n1. Kembali ke Main Menu")
            sub_pilihan = input("Masukkan pilihan (1): ")
            
            if sub_pilihan == '1':
                break # Menghentikan loop Menu 1 dan kembali ke Main Menu
            else:
                print("\n[!] Input tidak valid. Silakan tekan 1 untuk kembali.")