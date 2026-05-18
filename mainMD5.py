import hashlib

def buat_hash(data):
    return hashlib.md5(data.encode()).hexdigest()

def garis():
    print("=" * 60)

garis()
print("     PROGRAM DETEKSI PERUBAHAN DATA USER MD5")
garis()

print("\n[1] INPUT DATA AWAL USER")
garis()

nama_awal = input("Masukkan Nama           : ")
email_awal = input("Masukkan Email          : ")
hp_awal = input("Masukkan Nomor HP       : ")

data_awal = f"{nama_awal}|{email_awal}|{hp_awal}"
hash_awal = buat_hash(data_awal)

print("\nDATA AWAL USER")
garis()
print(f"Nama        : {nama_awal}")
print(f"Email       : {email_awal}")
print(f"Nomor HP    : {hp_awal}")

print("\nHash MD5 Awal:")
print(hash_awal)

print("\n[2] INPUT DATA BARU USER")
garis()

nama_baru = input("Masukkan Nama Baru      : ")
email_baru = input("Masukkan Email Baru     : ")
hp_baru = input("Masukkan Nomor HP Baru  : ")

data_baru = f"{nama_baru}|{email_baru}|{hp_baru}"
hash_baru = buat_hash(data_baru)

print("\nDATA BARU USER")
garis()
print(f"Nama        : {nama_baru}")
print(f"Email       : {email_baru}")
print(f"Nomor HP    : {hp_baru}")

print("\nHash MD5 Baru:")
print(hash_baru)

print("\n[3] HASIL ANALISIS PERUBAHAN DATA")
garis()

if hash_awal == hash_baru:
    print("STATUS : DATA TIDAK BERUBAH")
    print("Keterangan : Data profil identik dengan data awal.")
else:
    print("STATUS : DATA TELAH DIMODIFIKASI")
    print("Keterangan : Terdapat modifikasi pada data profil.")

print("\nDETAIL PERUBAHAN DATA")
garis()

if nama_awal != nama_baru:
    print(f"Nama     : '{nama_awal}' -> '{nama_baru}'")

if email_awal != email_baru:
    print(f"Email    : '{email_awal}' -> '{email_baru}'")

if hp_awal != hp_baru:
    print(f"No HP    : '{hp_awal}' -> '{hp_baru}'")

if (
    nama_awal == nama_baru and
    email_awal == email_baru and
    hp_awal == hp_baru
):
    print("Tidak ada perubahan data.")

print("\nPERBANDINGAN HASH")
garis()
print("Hash Awal :")
print(hash_awal)

print("\nHash Baru :")
print(hash_baru)

garis()