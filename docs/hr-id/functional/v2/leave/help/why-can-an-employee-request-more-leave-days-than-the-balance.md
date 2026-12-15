---
title: "Mengapa karyawan dapat meminta hari cuti lebih banyak daripada saldo?"
description: "Mengapa beberapa permohonan cuti tertunda dapat berjumlah melebihi saldo, dan bagaimana persetujuan menangkapnya"
doc_type: help-article
reviewed_against: "2.4.0"
---

# Mengapa karyawan dapat meminta hari cuti lebih banyak daripada saldo?

Ravi Menon, seorang pengembang di Lakeside Works, memiliki 18 hari Annual Leave dan sudah memiliki permohonan yang menunggu untuk 23 dan 24 November. Ia mengirim dua permohonan lagi, 16 hari dan 1 hari. Itu membuat 19 hari menunggu terhadap saldo 18, dan MAX HRMS menerima ketiganya:

```text
Annual Leave   2026-12-11   2026-12-11   1.0    Requested
Annual Leave   2026-11-25   2026-12-10   16.0   Requested
Annual Leave   2026-11-23   2026-11-24   2.0    Requested
```

Untuk mereproduksinya, masuk sebagai Ravi:

1. Buka **Leave → My Leave Requests**. Kartu dapat muncul dalam urutan berbeda dari tangkapan layar di bawah (Annual Leave dulu, lalu Sick Leave, dalam penelusuran ini), jadi cari kartu **Annual Leave**. Kartu menunjukkan **Available Leave Days** 18.0, dan daftar memiliki satu permohonan, 2.0 hari, dengan status *Requested*.
2. Klik **Create**. Atur **Leave Type** ke **Annual Leave**, **Start date** ke 25/11/2026, dan **End date** ke 10/12/2026. Ketik **Description**, misalnya `Long trip`, dan klik **Save**. Pesan terbaca `Leave request created successfully`.
3. Klik **Create** lagi. Atur **Leave Type** ke **Annual Leave** dan kedua tanggal ke 11/12/2026. Ketik **Description**, misalnya `One more day`, dan klik **Save**. Pesan juga terbaca `Leave request created successfully`.
4. Klik **Create** ketiga kalinya dan pilih **Annual Leave**. Bagian atas dialog menampilkan dua label, `Available Leaves : 18.0` dan `Pending Leaves Requests : 3`. Angkanya menghitung permohonan, bukan hari.

![Dialog Buat Permohonan untuk Ravi Menon dengan label Available Leaves 18.0 dan Pending Leaves Requests 3 disorot](../media/leave-request-form-pending-count.png)
*Label tidak menjumlahkan hari yang tertunda. Data sampel.*

![Halaman Permohonan Cuti Saya untuk Ravi Menon dengan kartu Annual Leave pada 18.0 dan tiga baris Requested disorot](../media/my-leave-requests-three-pending-requests.png)
*Tiga permohonan, total 19 hari, terhadap 18.0 yang tersedia. Data sampel.*

Inilah situasi yang dijelaskan di [horilla-hr #751](https://github.com/horilla/horilla-hr/issues/751), di mana karyawan dengan sisa 2 hari dapat mengirim lebih dari satu permohonan untuk hari-hari tersebut. Thread tersebut menyatakan pemeriksaan telah ditambahkan; di instalasi 2.4.0 ini, permohonan tertunda tidak dijumlahkan.

::: info Cakupan
Diverifikasi untuk Ravi Menon (karyawan), Lena Fischer (karyawan), dan Daniel Okafor (HR Manager).
:::

## Mengapa ini terjadi

MAX HRMS mengambil hari dari saldo ketika permohonan disetujui, bukan ketika dikirim. Ketika seseorang menyimpan permohonan, sistem memeriksa permohonan tersebut terhadap **Available Days** saja. Satu permohonan yang lebih panjang dari saldo ditolak: Lena Fischer, yang memiliki 18 hari, mencoba 1 hingga 19 Desember 2026 (19 hari) dan dialog menampilkan:

```text
Does not have sufficient leave balance for the requested dates.
```

Dua permohonan yang lebih kecil masing-masing diperiksa sendiri dan masing-masing cocok, sehingga keduanya tersimpan, meskipun bersama-sama melebihi saldo. Permohonan tertunda tidak dijumlahkan saat permohonan baru disimpan.

Pemeriksaan diulang ketika permohonan disetujui, terhadap saldo yang tersisa pada saat itu. Daniel Okafor menyetujui permohonan 16 hari dan permohonan 2 hari, yang membawa saldo Ravi ke 0.0. Ketika ia menyetujui permohonan 1 hari, pesan merah muncul dan permohonan tetap berstatus *Requested*:

```text
Ravi Menon dont have enough leave days to approve the request..
```

![Daftar Permohonan Cuti dengan pesan bahwa Ravi Menon tidak memiliki cukup hari cuti disorot dan permohonan 1.0 hari masih Requested](../media/leave-requests-approve-not-enough-days.png)
*Persetujuan menghentikan permohonan yang tidak lagi cocok. Data sampel.*

## Cara memperbaikinya

Anda harus menjadi penyetuju bagi karyawan tersebut, seperti Daniel. Lihat [Setujui permohonan cuti](/hr-id/functional/v2/leave/guides/approve-a-leave-request).

1. Buka **Leave → Leave Requests** dan ketik nama karyawan di **Search**. Jumlahkan hari pada setiap baris berstatus *Requested* untuk jenis cuti yang sama.
2. Bandingkan total dengan **Available Days** untuk jenis cuti tersebut di **Leave → Leave Balances**: cari karyawan dan bentangkan grup jenis cuti. Baris **Annual Leave** Ravi terbaca 18.0 sebelum persetujuan apa pun dan 0.0 setelah dua persetujuan.
3. Setujui permohonan yang cocok, tanggal terawal dulu. Klik ikon hijau **Approve** dan konfirmasi dengan **OK** di dialog (**Cancel** menutupnya). Dialog biasanya terbaca `Do you really want to approve this request?`. Untuk permohonan 16 hari dan 1 hari Ravi, dialog berbunyi `This leave request is for the month of November. Approval depends on the Ravi Menon having available leave days for this month.` (Desember untuk permohonan 1 hari); mengapa wording berbeda tidak diselidiki.
4. Untuk permohonan yang tidak lagi cocok, klik ikon merah **Reject**. Dialog **Rejection Reason** terbuka; ketik alasan dan klik **Save**. Pesan hijau terbaca `Leave request rejected successfully..` (dua titik) dan status menjadi *Rejected*. Atau minta karyawan mengubah tanggalnya.

Periksa: saldo pada kartu **Annual Leave** karyawan terbaca 0.0 dan **Total Leave Taken** terbaca 18.0, dan tidak ada permohonan *Approved* yang membuat saldo di bawah nol. Dalam penelusuran ini hal itu terbukti: kartu Ravi terbaca 0.0 dan 18.0 setelah dua persetujuan, dan permohonan 1 hari tetap *Requested* sampai Daniel menolaknya, setelah itu statusnya menjadi *Rejected* dan saldo tetap 0.0.

## Cara mencegahnya

MAX HRMS tidak memiliki pengaturan yang menjumlahkan permohonan tertunda saat mereka disimpan, sehingga pemeriksaan adalah kebiasaan penyetuju: periksa baris *Requested* lain milik karyawan sebelum menyetujui. Beri tahu karyawan bahwa permohonan tidak menahan hari untuk mereka sampai disetujui.

::: info Tidak diuji
Mengedit permohonan yang tidak cocok, permohonan jenis cuti lain, permohonan yang dimulai di periode reset berbeda, permohonan yang dibatalkan setelah persetujuan, apakah aturan persetujuan ganda mengubah hasil, dan penyetujuan melalui **Bulk Approve** tidak diuji. Manajer pelapor tidak dibahas untuk artikel ini; Daniel menyetujui sebagai HR Manager. Apakah pemeriksaan yang dijelaskan di #751 ada di rilis lain tidak diperiksa.
:::

## Halaman terkait

- [Setujui permohonan cuti](/hr-id/functional/v2/leave/guides/approve-a-leave-request)
- [Saldo Cuti](/hr-id/functional/v2/leave/leave-balances)
- [Permohonan Cuti Saya](/hr-id/functional/v2/leave/my-leave-requests)
- [Buat permohonan cuti untuk karyawan](/hr-id/functional/v2/leave/guides/create-a-leave-request-for-an-employee)
