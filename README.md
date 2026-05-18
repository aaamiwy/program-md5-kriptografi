# program-md5-kriptografi
# Program Deteksi Perubahan Data User Menggunakan MD5

## Deskripsi
Program ini dibuat menggunakan Python untuk mendeteksi apakah data profil user pernah berubah atau dimodifikasi menggunakan algoritma hash MD5.

## Fitur Program
- Input data awal user
- Membuat hash MD5 data awal
- Input data baru user
- Membuat hash MD5 data baru
- Membandingkan hash lama dan hash baru
- Menampilkan status perubahan data
- Menampilkan detail perubahan data

## Cara Kerja
1. User memasukkan data awal berupa nama, email, dan nomor HP.
2. Program membuat hash MD5 dari data awal.
3. User memasukkan data baru.
4. Program membuat hash MD5 baru.
5. Hash lama dan hash baru dibandingkan.
6. Jika hash berbeda maka data telah dimodifikasi.

## Library yang Digunakan
```python
import hashlib
```

## Cara Menjalankan
```bash
python mainMD5.py
```

## Contoh Status Output
```text
STATUS : DATA TIDAK BERUBAH
```

atau

```text
STATUS : DATA TELAH DIMODIFIKASI
```

## Kesimpulan
Program berhasil mendeteksi perubahan data user menggunakan algoritma MD5 dengan membandingkan hash data awal dan hash data baru.
