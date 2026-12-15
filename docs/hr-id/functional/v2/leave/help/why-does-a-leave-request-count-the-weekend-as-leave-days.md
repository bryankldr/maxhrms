---
title: "Mengapa permohonan cuti menghitung akhir pekan sebagai hari cuti?"
description: "Mengapa permohonan dari Kamis hingga Selasa menggunakan enam hari cuti, dan cara menghentikan akhir pekan dihitung"
doc_type: help-article
reviewed_against: "2.4.0"
---

# Mengapa permohonan cuti menghitung akhir pekan sebagai hari cuti?

Lena Fischer, seorang desainer di Lakeside Works, mengajukan Annual Leave dari Kamis, 19 November 2026 hingga Selasa, 24 November 2026. Perusahaan bekerja Senin hingga Jumat, jadi ia mengharapkan empat hari cuti. **Permohonan Cuti Saya** menunjukkan enam:

Untuk mereproduksinya, masuk sebagai Lena:

1. Buka **Leave → My Leave Requests** dan klik **Create**.
2. Atur **Leave Type** ke **Annual Leave**, **Start date** ke 19/11/2026, dan **End date** ke 24/11/2026. Biarkan kedua breakdown pada **Full Day**.
3. Ketik **Description**, misalnya `Family visit`. Leave Type, kedua tanggal, dan Description wajib diisi.
4. Klik **Save**. Pesan terbaca `Leave request created successfully`, dan daftar menunjukkan:

```text
Annual Leave   2026-11-19   2026-11-24   6.0   Requested
```

![Daftar Permohonan Cuti Saya dengan 6.0 hari diminta disorot untuk permohonan Annual Leave Lena Fischer](../media/my-leave-requests-weekend-counted.png)
*Sabtu, 21 dan Minggu, 22 November dihitung. Data sampel.*

Pertanyaan ini diajukan di [horilla-hr #414](https://github.com/horilla/horilla-hr/issues/414).

::: info Cakupan
Diverifikasi untuk Maya Chen (administrator) dan Lena Fischer (karyawan).
:::

## Mengapa ini terjadi

MAX HRMS menghitung setiap hari kalender antara tanggal mulai dan tanggal akhir kecuali jenis cuti menentukan sebaliknya. Dua hal harus sama-sama ada sebelum hari dilewati:

- Perusahaan telah mendefinisikan hari libur mingguan, di **Settings → Organization → Weekly Off Days**. Perusahaan sampel tidak memiliki satupun.
- Jenis cuti memiliki **Exclude Company Weekoff** aktif. Hint-nya berbunyi: "When on, company weekoff days that fall within the leave dates are not counted as leave days." Di perusahaan sampel, opsi ini nonaktif untuk Annual Leave.

Mendefinisikan hari libur mingguan saja tidak mengubah hitungan. Dengan Sabtu dan Minggu didefinisikan dan **Exclude Company Weekoff** masih nonaktif, permohonan baru oleh Ravi Menon dari Kamis, 17 Desember hingga Selasa, 22 Desember 2026 juga dihitung 6.0 hari.

## Cara memperbaikinya

Anda memerlukan administrator, atau peran yang dapat membuka **Weekly Off Days** dan memperbarui jenis cuti.

1. Klik ikon roda gigi di bilah atas, di sebelah kanan ikon bulan (administrator melihatnya; peran lain tidak). Di **Settings**, buka **Organization → Weekly Off Days**.
2. Klik **Create**. Biarkan **Based On Week** pada **All**, atur **Based On Week Day** ke **Saturday**, dan klik **Save**. Pesan terbaca `New Weekly Off Day Created Successfully`.
3. Ulangi langkah 2 untuk **Sunday**.

   ![Daftar Hari Libur Mingguan dengan aturan Minggu dan Sabtu disorot](../media/weekly-off-days-weekend-added.png)
   *Kedua aturan berlaku untuk setiap minggu. Data sampel.*

4. Buka **Leave → Configuration**. Pada baris **Annual Leave**, kolom **Actions** memiliki empat ikon: **Assign** (orang dengan tanda plus), panah melingkar (**No overdue resets**), **Update** (pensil), dan **Delete** (tempat sampah). Klik **Update**.
5. Aktifkan **Exclude Company Weekoff**.

   ![Formulir Perbarui Jenis Cuti dengan saklar Exclude Company Weekoff disorot dan diaktifkan](../media/leave-type-form-exclusions.png)
   *Leave Payment sudah menunjukkan Paid, biarkan apa adanya. Data sampel.*

6. Klik **Next**, lalu **Update**. Pesan terbaca `Leave type is updated successfully..`.

::: warning
Permohonan yang sudah ada mempertahankan hitungan lamanya. Masuk sebagai karyawan, buka **Leave → My Leave Requests**, klik **Edit** pada baris permohonan, dan klik **Save** tanpa mengubah apa pun. Hitungan dihitung ulang. Permohonan yang tidak lagi berstatus *Requested* tidak diuji.
:::

Periksa: permohonan Lena dari 19 hingga 24 November kini menunjukkan **4.0** di **Requested Days**, dan, dalam run terpisah dengan aturan yang sama, permohonan baru Ravi untuk 17 hingga 22 Desember 2026 menunjukkan 4.0.

![Daftar Permohonan Cuti Saya dengan 4.0 hari diminta disorot untuk permohonan Annual Leave Lena Fischer](../media/my-leave-requests-weekend-excluded.png)
*Akhir pekan tidak lagi dihitung. Data sampel.*

## Cara mencegahnya

Saat Anda menyiapkan jenis cuti, definisikan hari libur mingguan terlebih dahulu, lalu aktifkan **Exclude Company Weekoff** pada setiap jenis cuti yang seharusnya melewatkannya. **Exclude Holidays** melakukan hal yang sama untuk hari libur umum; efeknya tidak diuji di sini.

::: info Tidak diuji
Mengaktifkan **Exclude Company Weekoff** saat belum ada hari libur mingguan, **Exclude Holidays**, hari libur mingguan berdasarkan minggu dalam bulan (misalnya **Second Week**), breakdown setengah hari di samping akhir pekan, dan mengedit permohonan yang sudah disetujui tidak diuji.
:::

## Halaman terkait

- [Aturan Cuti dan Hari Libur Mingguan](/hr-id/functional/v2/leave/leave-rules)
- [Konfigurasi](/hr-id/functional/v2/leave/configuration)
- [Permohonan Cuti Saya](/hr-id/functional/v2/leave/my-leave-requests)
- [Setujui permohonan cuti](/hr-id/functional/v2/leave/guides/approve-a-leave-request)
