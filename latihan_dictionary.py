# 1.kita bikin template dictionary
import datetime
import os
import random
import string
mahasiswa_template = {
    'nama':'nama',
    'nim':'00000000',
    'sks_lulus':0,
    'lahir':datetime.datetime(1111,1,11)
}
while True:
    data_mahasiswa = {} # untuk buat list kosong # gak ada kaitan dengan latihan ini
    os.system('clear')
    print(f"{'SELAMAT DATANG':^20}")
    print(f"{'DATA MAHASISWA':^20}")
    print('-'*20)

    mahasiswa = dict.fromkeys(mahasiswa_template.keys())
    mahasiswa['nama'] = input("Nama Mahasiswa: ")
    mahasiswa['nim'] = input("NIM Mahasiswa: ")
    mahasiswa['sks_lulus'] = input("SKS Lulus: ")
    TAHUN_LAHIR = int(input("Tahun Lahir (YYYY):"))
    BULAN_LAHIR = int(input("BULAN Lahir (1-12):"))
    TANGGAL_LAHIR = int(input("Tanggal Lahir (1-31):"))
    mahasiswa['lahir']= datetime.datetime(TAHUN_LAHIR,BULAN_LAHIR,TANGGAL_LAHIR)

    KEY = ''.join((random.choice(string.ascii_uppercase) for i in range(6)))
    data_mahasiswa.update({KEY:mahasiswa})

    print(f"{'KEY':<6} {'Nama':<17} {'SKS':<3} {'Beasiswa':<9} {'Lahir':<10}")
    print('='*50)

    for mahasiswa in data_mahasiswa:
        # print(mahasiswa) # cuman print key doang
        KEY = mahasiswa

        NAMA =data_mahasiswa [KEY]['nama']
        NIM = data_mahasiswa [KEY] ['nim']
        SKS = data_mahasiswa [KEY] ['sks_lulus']

        LAHIR = data_mahasiswa[KEY]['lahir'].strftime("%x")
        print(f"{KEY:<6} {NAMA:<17} {SKS:<3}  {LAHIR:<10}")
        lanjut = input('ingin menambah? (y/n)').lower()
        if lanjut == 'n':
            break
    print('program selesai')