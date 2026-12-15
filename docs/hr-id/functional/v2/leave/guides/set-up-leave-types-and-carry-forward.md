---
title: "Siapkan jenis cuti dan akumulasi"
description: "Buat jenis cuti dengan hari, reset tahunan, dan akumulasi, ubah nanti, dan periksa hasilnya pada saldo satu karyawan"
doc_type: how-to
reviewed_against: "2.4.0"
---

# Siapkan jenis cuti dan akumulasi

Maya Chen, administrator HR di Lakeside Works, menambahkan jenis cuti keempat, Study Leave, di samping Annual Leave, Sick Leave, dan Unpaid Leave. Karyawan mendapatkan lima hari berbayar per tahun, saldo direset pada 1 Januari, dan hingga dua hari yang tidak terpakai pindah ke tahun baru. Jenis cuti menentukan berapa hari yang dapat diambil karyawan, apakah harinya berbayar, hari mana yang dihitung, dan apa yang terjadi pada hari yang tidak terpakai saat reset. Diverifikasi hanya untuk Maya Chen (administrator).

## Sebelum Anda mulai

- Anda dapat membuka **Leave → Configuration**: Anda memiliki `leave.view_leavetype`, atau Anda administrator, seperti Maya. Izin lain apa yang diperlukan untuk membuat jenis cuti tidak diuji. Lihat [Cuti](/hr-id/functional/v2/leave/).
- Anda mengetahui kebijakannya: nama, hari tahunan, tanggal reset, dan batas akumulasi.

## Putuskan dulu

| Keputusan | Opsi di layar | Apa yang diubahnya |
|---|---|---|
| **Leave Payment** | **Paid**, **Unpaid**, **Custom** | Apakah harinya berbayar. Daftar menampilkan jenis berbayar yang dibuat di sini sebagai `Paid (100%)`. **Custom** menambahkan kolom **Payment Percentage**; tidak disimpan atau diuji di sini. |
| **Require Approval**, **Require Attachment**, **Encashable** | Saklar. **Require Approval** aktif secara default | Apakah manajer harus memutuskan permohonan, apakah file wajib, apakah hari yang tidak terpakai dapat dicairkan |
| **Exclude Company Weekoff**, **Exclude Holidays** | Dua saklar di bawah judul **Exclusions**, nonaktif secara default | Apakah hari libur mingguan dan hari libur umum di dalam tanggal dikecualikan dari hitungan |
| **Limit Leave Days** dan **Total Days** | Saklar (aktif secara default) dan angka | Hari yang dimiliki karyawan. Matikan saklar untuk jenis tanpa batas |
| **Reset Leave Balance** | Saklar, dengan **Reset Period**: **Yearly**, **Monthly**, **Weekly**, atau **Custom** | Apakah saldo dipulihkan sesuai jadwal |
| **Carryforward Type** | **No Carry Forward**, **Carry Forward**, **Carry Forward with Expire** | Apa yang terjadi pada hari yang tidak terpakai saat reset |

## Buat jenis cuti

1. Buka **Leave → Configuration** dan klik **Create**. Dialog **Create Leave Type** terbuka pada langkah **1 Basic Details**.
2. Ketik **Name**, `Study Leave`. Wajib diisi: mengklik **Next** dengan kosong menampilkan `This field is required.` dan tetap di langkah tersebut.
3. Atur **Leave Payment** ke **Paid**.
4. Gulir ke judul **Exclusions** dan aktifkan **Exclude Company Weekoff**, saklar di samping **Exclude Holidays**. Hint-nya berbunyi: "When on, company weekoff days that fall within the leave dates are not counted as leave days." Biarkan saklar lain apa adanya.

   ![Dialog Buat Jenis Cuti, langkah Basic Details, dengan nama dan saklar Exclude Company Weekoff disorot](../media/leave-type-create-basic-details.png)
   *Langkah 1 memuat nama, pembayaran, aturan permohonan, dan pengecualian. Data sampel.*

5. Klik **Next** untuk membuka langkah **2 Leave Rules**. Atur **Total Days** ke `5`. Kolom dimulai di 1.
6. Aktifkan **Reset Leave Balance**. Atur **Reset Period** ke **Yearly**, **Reset Month** ke **Jan**, dan **Reset Day** ke **1st**.
7. Atur **Carryforward Type** ke **Carry Forward**, dan ketik `2` di **Carryforward Maximum**.

   ![Dialog Buat Jenis Cuti, langkah Leave Rules, dengan Total Days, kolom reset, dan kolom akumulasi disorot](../media/leave-type-create-leave-rules.png)
   *Carryforward Maximum muncul ketika jenis akumulasi dipilih. Data sampel.*

8. Klik **Save**. Pesan hijau terbaca `New leave type Created..` (dua titik, sebagaimana tampil di layar).

Periksa: **Study Leave** adalah baris pertama daftar, **Paid (100%)**, **5.0** total hari, **Yes** untuk persetujuan, **Carry Forward**.

![Daftar Jenis Cuti dengan baris Study Leave baru disorot](../media/leave-types-study-leave-created.png)
*Daftar kini memiliki empat jenis cuti. Data sampel.*

## Berikan kepada karyawan

Jenis cuti tidak berbuat apa-apa sampai karyawan memilikinya. Di kolom **Actions** pada baris Study Leave, klik **Assign** (ikon pertama). Pada dialog **Assign Leave**, ketik `Maya` di **Employee** dan pilih **Maya Chen**. Tabel **Leave Days** muncul di bawah kolom setelah karyawan dipilih; periksa terbaca 5, dan klik **Save**. Pesan hijau terbaca `Leave type assign is successfull` (sic, sebagaimana tampil di layar). [Tugaskan cuti kepada karyawan](/hr-id/functional/v2/leave/guides/assign-leave-to-employees) membahas langkah ini, dan memberikan jenis kepada banyak orang, secara lengkap.

## Cara kerja akumulasi

Pada tanggal reset, hari yang tidak terpakai pindah ke periode baru hingga **Carryforward Maximum**. Untuk Study Leave itu adalah 5 hari baru ditambah hingga 2 hari akumulasi.

Periksa: masuk sebagai Maya, buka **Leave → My Leave Requests**, dan klik **More details** pada kartu **Study Leave**. **Available Leave Days** adalah 5.0, **Carryforward Leave Days** adalah 0.0, **Next Leave Reset** adalah 01 Jan 2027, dan kartu menampilkan `Balance after: 7`, yaitu 5 ditambah 2 yang Anda izinkan. Kartu **Annual Leave** Priya Nair terbaca 23 dengan cara yang sama (18 ditambah batas jenis itu sebesar 5).

## Ubah jenis cuti

1. Di **Leave → Configuration**, klik **Update** (pensil) pada baris jenis cuti. Dialog **Update Leave Type** terbuka pada langkah **1 Basic Details**, yang hanya memiliki tombol **Next**.
2. Buka langkah **2 Leave Rules** dengan **Next**, di mana **Previous** dan **Update** muncul, dan ubah **Carryforward Maximum** dari 2 menjadi 3.
3. Klik **Update**. Pesan terbaca `Leave type is updated successfully..`.

![Permohonan Cuti Saya dengan kartu Study Leave terbuka dan Balance after 8 disorot](../media/my-leave-requests-study-leave-balance-after.png)
*Setelah perubahan kartu terbaca Balance after: 8; Available Leave Days tetap 5.0. Data sampel.*

Periksa: kartu **Study Leave** Maya kini terbaca `Balance after: 8`, dan **Available Leave Days** tidak bergerak.

## Pemecahan masalah

### Jenis cuti tidak muncul dalam permohonan

Karyawan belum memilikinya. Tugaskan seperti di atas; daftar **Leave Type** permohonan hanya menawarkan jenis yang dimiliki karyawan.

### Angka pada permohonan tidak sesuai kebijakan

Hari libur mingguan didefinisikan di **Settings → Organization → Weekly Off Days**, dan **Exclude Company Weekoff** hanya bekerja setelah hari tersebut ada. Lihat [Mengapa permohonan cuti menghitung akhir pekan sebagai hari cuti?](/hr-id/functional/v2/leave/help/why-does-a-leave-request-count-the-weekend-as-leave-days).

::: info Tidak diuji
Tanggal pada kartu adalah 01 Jan 2027 dalam penelusuran ini, dan 02 Jan 2027 untuk Annual Leave ketika perusahaan sampel di-seed ulang setelah tengah malam; alasannya tidak diselidiki. Reset itu sendiri (menunggu 1 Januari 2027, atau menjalankan reset yang terlewat), **Carry Forward with Expire** dan kolomnya (dialog menampilkan **Expiry Method**, **First Expiry Date**, **Carryforward Expires In**, dan **Carryforward Expiry Period**, tetapi tidak ada yang disimpan dengannya), pilihan **Reset Period** lainnya, **Limit Leave Days** yang dimatikan, **Require Attachment**, **Encashable**, **Icon**, **Exclude Holidays**, efek **Exclude Company Weekoff** pada permohonan, **Delete**, dan permohonan pada Study Leave tidak diuji. Peran lain tidak dibahas.
:::

## Halaman terkait

- [Konfigurasi](/hr-id/functional/v2/leave/configuration)
- [Saldo Cuti](/hr-id/functional/v2/leave/leave-balances)
- [Tugaskan cuti kepada karyawan](/hr-id/functional/v2/leave/guides/assign-leave-to-employees)
- [Mengapa permohonan cuti menghitung akhir pekan sebagai hari cuti?](/hr-id/functional/v2/leave/help/why-does-a-leave-request-count-the-weekend-as-leave-days)
