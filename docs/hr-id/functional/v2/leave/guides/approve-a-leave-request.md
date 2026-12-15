---
title: "Setujui permohonan cuti"
description: "Setujui atau tolak permohonan cuti dari halaman Permohonan Cuti dan periksa saldo"
doc_type: how-to
reviewed_against: "2.4.0"
---

# Setujui permohonan cuti

Pada Senin, 16 November 2026, Ravi Menon, seorang pengembang, memiliki permohonan Annual Leave yang menunggu untuk 23 dan 24 November. Sofia Rossi, manajer tekniknya, menyetujuinya. Diverifikasi untuk Sofia (manajer pelapor, hanya melihat permohonan timnya), Daniel Okafor (HR Manager), dan Maya Chen (administrator); dua yang terakhir melihat milik semua orang.

## Sebelum Anda mulai

- Permohonan bukan milik Anda dan berstatus *Requested*.
- Anda memiliki `leave.change_leaverequest`, atau Anda adalah manajer pelapor karyawan tersebut. Lihat [Cuti](/hr-id/functional/v2/leave/).

## Langkah-langkah

1. Arahkan ke **Leave** di sidebar dan klik **Leave Requests** pada menu yang terbuka.

   ![Menu Leave terbuka dengan Leave Requests disorot](../media/leave-menu-leave-requests.png)
   *Menu terbuka saat Anda mengarahkan pointer ke Leave. Data sampel.*

2. Pindahkan pointer untuk menutup menu, yang menyembunyikan kolom **Employee**. Temukan baris Ravi Menon: **Annual Leave**, **2026-11-23** hingga **2026-11-24**, **2.0** hari diminta, status *Requested*.
3. Di kolom **Actions**, klik ikon centang hijau, **Approve**. Ikon-ikonnya dari kiri adalah **Approve**, **Reject**, **Penalty**, **Edit**, dan **Delete**.

   ![Daftar Permohonan Cuti dengan ikon Approve disorot pada baris Ravi Menon](../media/leave-requests-approve-action.png)
   *Ikon tidak memiliki teks, tetapi mengarahkan pointer menampilkan namanya. Data sampel.*

4. Pada dialog yang bertanya **Do you really want to approve this request?**, klik **OK**. Ketika permohonan berakhir di bulan yang berbeda dari bulan saat ini, dialog berisi `This leave request is for the month of December. Approval depends on the Ravi Menon having available leave days for this month.` (bulan dan nama berubah mengikuti permohonan). Klik **OK** juga dalam kasus tersebut.

   ![Dialog persetujuan dengan tombol OK disorot](../media/leave-requests-approve-dialog.png)
   *Cancel menutup dialog. Data sampel.*

## Periksa bahwa berhasil

Pesan hijau terbaca `Leave request approved successfully..` (dua titik, sebagaimana tampil di layar), dan status pada baris Ravi adalah *Approved*.

![Daftar Permohonan Cuti dengan status baris Ravi Menon disorot sebagai Approved](../media/leave-requests-approved.png)
*Pesan memudar setelah beberapa detik. Data sampel.*

Masuk sebagai Ravi dan buka **Leave → My Leave Requests**. Kartu **Annual Leave** menunjukkan **Available Leave Days** 16.0 (sebelumnya 18.0) dan **Total Leave Taken** 2.0. Bel-nya menunjukkan 1.

![Halaman Permohonan Cuti Saya dengan kartu Annual Leave disorot, 16.0 tersedia dan 2.0 diambil](../media/my-leave-requests-after-approval.png)
*Dua hari keluar dari saldo. Data sampel.*

## Jika ada masalah

- **Ikon Approve berwarna abu-abu.** Anda tidak dapat menyetujui permohonan sendiri kecuali Anda superuser. Minta penyetuju lain, misalnya Daniel.
- **Leave Requests tidak ada di menu.** Anda bukan manajer pelapor dan tidak memiliki `leave.view_leaverequest`. Membuka `/leave/request-view/` mengarahkan Anda ke **My Dashboard**.
- **Anda ingin menolaknya.** Klik ikon merah **Reject**, isi **Rejection Reason** (wajib) dan klik **Save**. Pesan terbaca `Leave request rejected successfully..`, status menjadi *Rejected*, dan saldo tidak berubah.

::: info Tidak diuji
Permohonan melebihi saldo, aturan persetujuan ganda, permohonan pembatalan, **Bulk Approve**, dan wording notifikasi Ravi tidak diuji.
:::

## Halaman terkait

- [Permohonan Cuti](/hr-id/functional/v2/leave/leave-requests)
- [Permohonan Cuti Saya](/hr-id/functional/v2/leave/my-leave-requests)
- [Saldo Cuti](/hr-id/functional/v2/leave/leave-balances)
- [Mengapa permohonan cuti menghitung akhir pekan sebagai hari cuti?](/hr-id/functional/v2/leave/help/why-does-a-leave-request-count-the-weekend-as-leave-days)
