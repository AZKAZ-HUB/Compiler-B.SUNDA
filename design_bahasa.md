# Desain Bahasa SundaScript

SundaScript adalah bahasa pemrograman prosedural sederhana berbasis bahasa Sunda.

## Kata Kunci (Keywords)
* `angka` : Deklarasi variabel bertipe integer.
* `teks`  : Deklarasi variabel bertipe string (teks).
* `tulis` : Fungsi bawaan untuk mencetak teks atau nilai variabel.
* `lamun` : Percabangan kondisi (If).
* `atawa` : Kondisi alternatif (Else).
* `bari`  : Perulangan (While).

## Operator & Simbol
* `=`  : Assignment (Penugasan nilai)
* `+`  : Penjumlahan
* `-`  : Pengurangan
* `*`  : Perkalian
* `/`  : Pembagian
* `==` : Sama dengan (Pembanding)
* `<`  : Kurang dari
* `>`  : Lebih dari
* `;`  : Akhir dari sebuah statement
* `{ }`: Blok kode
* `( )`: Grup ekspresi atau kondisi

## Contoh Sintaks

### 1. Deklarasi dan Operasi Matematika
```sunda
angka panjang = 10;
angka lebar = 5;
angka luas = panjang * lebar;
tulis luas;
```

### 2. Percabangan (lamun - atawa)
```sunda
angka nilai = 60;
lamun (nilai > 75) {
    tulis "Lulus";
} atawa {
    tulis "Remedial";
}
```

### 3. Perulangan (bari)
```sunda
angka x = 0;
bari (x < 5) {
    tulis x;
    x = x + 1;
}
```

### 4. Teks / String
```sunda
teks sapaan = "Wilujeng Sumping!";
tulis sapaan;
```
