---
title: "Buat permohonan cuti untuk karyawan"
description: "Buat permohonan cuti atas nama karyawan dari halaman Permohonan Cuti dan periksa bahwa permohonan sampai ke karyawan"
doc_type: how-to
reviewed_against: "2.4.0"
---

# Buat permohonan cuti untuk karyawan

Pada hari kerja di November 2026, Priya Nair, seorang pengembang di Lakeside Works, menelepon sakit dan tidak punya waktu membuka MAX HRMS. Daniel Okafor, HR Manager, mencatat satu hari Sick Leave untuknya dari **Leave Requests**. Diverifikasi untuk Daniel (HR Manager), Maya Chen (administrator), dan Sofia Rossi (manajer teknik). Proses Daniel lengkap; Maya dan Sofia masing-masing menyimpan satu permohonan untuk karyawan lain.

## Sebelum Anda mulai

- Anda dapat membuka **Leave → Leave Requests**: Anda memiliki `leave.view_leaverequest`, atau Anda adalah manajer pelapor. Lihat [Cuti](/hr-id/functional/v2/leave/).
- Karyawan sudah memiliki saldo jenis cuti tersebut, di [Saldo Cuti](/hr-id/functional/v2/leave/leave-balances). Daftar **Leave Type** hanya menawarkan jenis yang dimiliki karyawan terpilih. Sebelum Anda memilih karyawan, daftar sudah mencantumkan **Sick Leave** dan **Annual Leave**, dua jenis yang Anda miliki sendiri di perusahaan sampel.

## Langkah-langkah

1. Buka **Leave → Leave Requests** dan klik **Create** di kanan atas.

   ![Daftar Permohonan Cuti dengan tombol Create disorot](../media/leave-requests-create-button.png)
   *Create berada di samping Actions. Data sampel.*

2. Pada dialog **Leave Request**, atur **Employee** ke **Priya Nair**. Daftar dimulai dengan nama Anda sendiri.
3. Atur **Leave Type** ke **Sick Leave**. Label hijau di bagian atas dialog terbaca `Available Leaves : 10.0`.
4. Biarkan **Start date** dan **End date** apa adanya: keduanya dimulai pada tanggal hari ini. Tangkapan layar menunjukkan 2026-11-19, hari saat pengambilan, jadi tanggal Anda akan berbeda. Biarkan kedua breakdown pada **Full Day**. Gunakan **First Half** atau **Second Half** untuk setengah hari.
5. Ketik **Description**, misalnya `Called in sick this morning`. **Employee**, **Start date**, **End date**, kedua breakdown, dan **Description** wajib diisi. **Attachment** opsional.

   ![Dialog Permohonan Cuti terisi untuk Priya Nair, dengan Employee, Leave Type, Description, dan label hari tersedia disorot](../media/leave-request-create-for-priya.png)
   *Label menunjukkan saldo milik Priya, bukan milik Anda. Tanggal adalah hari tangkapan layar diambil. Data sampel.*

6. Klik **Save**.

## Periksa bahwa berhasil

Pesan hijau terbaca `Leave request created successfully`, dan baris baru berada di paling atas daftar:

```text
# <today> mewakili tanggal hari ini, 2026-11-19 pada tangkapan layar
Priya Nair   Sick Leave   <today>   <today>   1.0   Requested
```

![Daftar Permohonan Cuti dengan baris Sick Leave baru Priya Nair disorot sebagai Requested](../media/leave-requests-priya-created.png)
*Permohonan menunggu keputusan seperti permohonan lain. Kedua tanggal adalah hari tangkapan layar diambil. Data sampel.*

Masuk sebagai Priya dan buka **Leave → My Leave Requests**. Baris tersebut ada dengan status *Requested*. Kartu **Sick Leave** masih menunjukkan **Available Leave Days** 10.0 dan **Total Leave Taken** 0, karena hari keluar dari saldo hanya ketika permohonan disetujui. Lihat [Setujui permohonan cuti](/hr-id/functional/v2/leave/guides/approve-a-leave-request).

![Halaman Permohonan Cuti Saya untuk Priya Nair dengan kartu Sick Leave dan baris Requested baru disorot](../media/my-leave-requests-priya-sick-requested.png)
*Priya melihat permohonan dan saldo yang tidak berubah. Data sampel.*

## Jika ada masalah

- **Pesan `This field is required.` muncul di bawah Leave Type atau Description.** Menyimpan formulir kosong menampilkan pesan di bawah setiap kolom wajib yang dilewati dan dialog tetap terbuka. Isi kolomnya dan klik **Save** lagi.
- **Jenis cuti yang Anda inginkan tidak ada di daftar.** Karyawan belum memilikinya. Berikan melalui **Leave → Leave Balances** terlebih dahulu. Di perusahaan sampel tidak ada yang memiliki **Unpaid Leave**, sehingga daftar hanya menunjukkan **Sick Leave** dan **Annual Leave**.
- **Anda hanya melihat sebagian karyawan.** Manajer pelapor tanpa `leave.view_leaverequest` hanya dapat membuat permohonan untuk tim dan dirinya sendiri. Daftar **Employee** Sofia berisi 19 nama (dirinya, lalu timnya), dan milik Maya serta Daniel berisi 38.

::: info Tidak diuji
Breakdown setengah hari, **Attachment**, **Save And Add Another** (ada di formulir tetapi tidak diklik), permohonan lebih panjang dari saldo, hari di dalam periode terbatas atau hari libur, aturan persetujuan ganda, dan apakah Priya diberi tahu permohonan yang dibuat untuknya tidak diuji. Penyetujuan permohonan baru tidak dibahas di sini.
:::

## Halaman terkait

- [Permohonan Cuti](/hr-id/functional/v2/leave/leave-requests)
- [Permohonan Cuti Saya](/hr-id/functional/v2/leave/my-leave-requests)
- [Saldo Cuti](/hr-id/functional/v2/leave/leave-balances)
- [Setujui permohonan cuti](/hr-id/functional/v2/leave/guides/approve-a-leave-request)
