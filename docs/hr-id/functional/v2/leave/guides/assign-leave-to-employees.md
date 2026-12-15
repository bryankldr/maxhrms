---
title: "Tugaskan cuti kepada karyawan"
description: "Berikan jenis cuti kepada satu tim penuh dari Saldo Cuti, periksa saldo, dan perbaiki satu saldo setelahnya"
doc_type: how-to
reviewed_against: "2.4.0"
---

# Tugaskan cuti kepada karyawan

Pada November 2026, Maya Chen, administrator HR di Lakeside Works, memberikan **Unpaid Leave** kepada 18 orang yang melapor ke Sofia Rossi. Belum ada yang memiliki jenis cuti tersebut, sehingga tidak ada yang dapat memintanya. Maya menugaskannya kepada seluruh tim dalam satu langkah dan memeriksa saldo setelahnya. Diverifikasi untuk Maya Chen (administrator). Daniel Okafor (HR Manager) membuka dialog yang sama, dan Sofia Rossi (manajer teknik) hanya melihat saldo.

## Sebelum Anda mulai

- Anda dapat membuka **Leave → Leave Balances** dan menggunakan **Create**. Maya adalah administrator, dan Daniel, HR Manager, juga melihat **Create**. Sofia, yang tidak memiliki izin tambahan, melihat saldo tetapi tidak memiliki tombol **Create**. Lihat [Cuti](/hr-id/functional/v2/leave/).
- Jenis cuti sudah ada di [Konfigurasi](/hr-id/functional/v2/leave/configuration). Untuk memberikan satu jenis kepada satu orang, gunakan **Assign** pada barisnya di sana. Dialog hanya menanyakan karyawan.

## Langkah-langkah

1. Buka **Leave → Leave Balances** dan klik **Create**.

   ![Daftar Semua Saldo Cuti dengan tombol Create disorot](../media/leave-balances-create-button.png)
   *Create membuka dialog Assign Leaves. Data sampel.*

2. Pada dialog **Assign Leaves**, klik kolom **Leave Type** dan pilih **Unpaid Leave**. Anda dapat memilih beberapa jenis di sini. Kolom ini tidak memiliki bintang, tetapi dialog tidak menyimpan tanpa jenis.
3. Pada **Employee**, klik **Filter**. Pemilih mencantumkan semua 38 karyawan.
4. Buka **People** pada filter di sebelah kiri. Select **Reporting manager** berada di bawah **People**, dan Anda mungkin perlu menggulir panel filter untuk mencapainya. Klik dan pilih **Sofia Rossi**. Daftar menyusut menjadi 18 karyawan, dan tag terbaca `Reporting manager: Sofia Rossi`.
5. Centang kotak di header daftar untuk memilih semua. Penghitung terbaca `18 selected`. Klik **Add**.

   ![Pemilih karyawan difilter menurut manajer pelapor Sofia Rossi, dengan kotak header dicentang dan 18 dipilih](../media/leave-balances-picker-sofias-team.png)
   *Pemilih yang sama memiliki filter Department, Job position, Company, Work type, Shift, Employee type, dan Job role. Data sampel.*

6. Kembali di dialog, periksa bahwa **Employee** menampilkan 18 nama, lalu klik **Save**.

   ![Dialog Assign Leaves dengan Unpaid Leave dipilih dan 18 karyawan tercantum](../media/leave-balances-assign-form-filled.png)
   *Setiap karyawan muncul sebagai tag; hapus satu dengan tanda x-nya. Data sampel.*

## Periksa bahwa berhasil

Pesan hijau terbaca `Leave types assigned successfully.` **Select** di atas daftar berubah dari 76 menjadi 94, yaitu 18 saldo baru, dan baris baru memiliki **Assigned Date** tanggal hari ini (2026-11-19 pada tangkapan layar, hari saat diambil).

Ketik `Ravi` di **Search** dan tekan Enter. Daftar dikelompokkan per jenis cuti, dan Ravi Menon kini memiliki baris **Unpaid Leave** di samping **Annual Leave** (18.0 hari) dan **Sick Leave**. **Available Days** dan **Total Leave Days**-nya terbaca 100000.0, dan **Carryforward Days** terbaca 0.0. Unpaid Leave tidak memiliki batas, dan MAX HRMS menyimpan "tanpa batas" sebagai 100000 hari.

![Saldo Cuti dikelompokkan per jenis cuti untuk Ravi Menon, dengan baris Unpaid Leave disorot pada 100000.0 hari](../media/leave-balances-ravi-unpaid-leave.png)
*Ravi memiliki Unpaid Leave. Barisnya menunjukkan 100000.0 hari, yang berarti tanpa batas. Data sampel.*

Masuk sebagai Ravi dan buka **Leave → My Leave Requests**. Kartu **Unpaid Leave** terbaca **Available Leave Days** `No Limit`, dan permohonan satu hari padanya tersimpan dengan `Leave request created successfully`.

## Perbaiki satu saldo

Gunakan ini ketika satu karyawan memerlukan jumlah hari berbeda dari yang diberikan penugasan, misalnya tiga hari jenis terbatas alih-alih jatah penuh. Ini hanya mengubah saldo karyawan tersebut.

1. Buka **Leave → Leave Balances**, ketik nama karyawan, di sini `Ravi`, di **Search**, dan tekan Enter.
2. Klik grup jenis cuti, di sini **Unpaid Leave**, untuk membentangkannya.
3. Klik **Edit** (pensil) pada baris karyawan. Dialog **Update Available Leave** terbuka dengan **Available Days** dan **Carryforward Days**.
4. Atur **Available Days** ke `3` dan klik **Save**.

   ![Dialog Update Available Leave dengan Available Days diatur ke 3](../media/leave-balance-edit-available-days.png)
   *Edit hanya mengubah saldo satu karyawan. Data sampel.*

Pesan hijau terbaca `Available leaves updated successfully...`. Dalam penelusuran, dialog tetap terbuka sekitar satu detik setelah **Save** lalu tertutup sendiri, dan baris di belakangnya masih menunjukkan nilai lama. Nilai baru muncul saat Anda mencari lagi atau memuat ulang halaman. Formulir permohonan Ravi kemudian menampilkan `Available Leaves : 3.0`.

## Jika ada masalah

- **Jenis cuti tidak ada di daftar dialog.** Buat terlebih dahulu di [Konfigurasi](/hr-id/functional/v2/leave/configuration). Lihat [Siapkan jenis cuti dan akumulasi](/hr-id/functional/v2/leave/guides/set-up-leave-types-and-carry-forward).
- **Sofia tidak melihat tombol Create.** Hanya peran yang boleh menambah saldo yang melihatnya; manajer pelapor hanya melihat saldo.

::: info Tidak diuji
Menugaskan jenis kepada seseorang yang sudah memilikinya, **Import**, **Export**, **Delete**, dan tombol **Assign Leave** header grup tidak diuji. Menugaskan kepada satu orang dari **Leave Balances** (ikon **Assign** di **Configuration** digunakan untuk satu orang di halaman lain), **Carryforward Days** pada saldo baru, dan **Leave Ledger** serta **History** juga tidak diuji. Daniel membuka dialog tetapi tidak menyimpan. Akses Sofia ke **Edit** tidak diperiksa.
:::

## Halaman terkait

- [Saldo Cuti](/hr-id/functional/v2/leave/leave-balances)
- [Konfigurasi](/hr-id/functional/v2/leave/configuration)
- [Siapkan jenis cuti dan akumulasi](/hr-id/functional/v2/leave/guides/set-up-leave-types-and-carry-forward)
- [Buat permohonan cuti untuk karyawan](/hr-id/functional/v2/leave/guides/create-a-leave-request-for-an-employee)
