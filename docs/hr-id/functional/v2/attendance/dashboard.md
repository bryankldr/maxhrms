# **Dasbor Kehadiran**

**Attendance Dashboard** memberikan gambaran sekilas tentang siapa yang sudah masuk, siapa yang terlambat, dan apa yang perlu perhatian.

![Dasbor Kehadiran](media/attendance-dashboard.png)

*Dasbor Kehadiran.*

**Attendance → Dashboard** memberikan gambaran sekilas tentang siapa yang sudah masuk, siapa yang terlambat, dan apa yang perlu perhatian. Semua orang dengan izin melihat melihat semua karyawan aktif. Manajer pelapor tanpa izin itu hanya melihat timnya sendiri.

- Deretan tombol periode (**Today**, **This Week**, **Last Week**, **This Month**, **Last Month**, **This Year**) dan pemilih tanggal Dari / Sampai membatasi halaman. Bawaan adalah bulan berjalan.
- Indikator refresh di sebelah judul menunjukkan kapan halaman terakhir diperbarui. Sakelar otomatisnya mengaktifkan atau mematikan refresh otomatis.
- **Customize** membuka panel samping tempat Anda memilih kartu dan grafik mana yang ditampilkan, dikelompokkan sebagai **Overview**, **Attendance**, **Alerts**, dan **Hours & Overtime**. Pilihan disimpan hanya di browser Anda, dan **Reset to default** mengembalikan semuanya.

## **Kartu KPI (selalu hari ini)**

Kelima kartu **mengabaikan pemilih tanggal**. Kartu selalu menampilkan hari ini, dan masing-masing adalah tautan ke daftar terfilter yang sesuai.

- **Checked In Today**: karyawan dengan kehadiran hari ini, tervalidasi atau tidak, tidak termasuk siapa pun yang sedang cuti penuh hari yang disetujui.
- **On Time**: Checked In Today dikurangi kedatangan terlambat hari ini.
- **Late Arrival**: kedatangan terlambat hari ini.
- **Not Checked In Today**: karyawan yang diharapkan hari ini yang belum absen masuk dan tidak sedang cuti yang disetujui.
- **Pending OT Requests**: kehadiran tervalidasi hari ini dengan lembur yang belum disetujui.

## **Grafik**

Grafik ini mengikuti pemilih tanggal, kecuali **Attendance Daily Overview**.

- **Attendance Daily Overview**: jumlah tepat waktu, terlambat, dan kepulangan awal hari ini per departemen. Grafik ini **mengabaikan pemilih tanggal** dan selalu menampilkan hari ini, meski subjudulnya hanya "Today". Grafik menampilkan "No attendance records available" sampai ada yang absen pada hari itu.

- **Daily Attendance Rate**: peserta yang tervalidasi sebagai bagian dari karyawan aktif, per hari. Satu batang per hari untuk rentang hingga 31 hari, lalu satu batang per minggu.
- **Attendance Percentage** dan **Absence Percentage**: dapat dialihkan antara **Shift-wise**, **Department-wise**, dan **Work Type-wise**. Mengklik batang membuka daftar Kehadiran yang terfilter ke kelompok tersebut.
- **Late Arrival & Early Departure**: jumlah insiden per departemen.
- **Avg Working Hours**: rata-rata jam kerja per hari per departemen (10 teratas).
- **Overtime by Department**: lembur yang disetujui versus tertunda (10 teratas).
- **Hours Distribution**: jam tertunda per departemen, dari saldo jam bulanan untuk bulan-bulan yang disentuh rentang tersebut.

## **Daftar samping (masing-masing 10 teratas)**

- **Frequent Absentees**: karyawan dengan hari tidak hadir terbanyak dalam rentang.
- **Frequent Late Arrivals** dan **Frequent Early Departures**: karyawan dengan hari bertanda terbanyak, beserta hari-hari dan tingkatnya. Setiap nama membuka daftar Late Arrival & Early Departure.

Hal yang perlu diketahui:

- **Hari yang diharapkan** (digunakan untuk angka ketidakhadiran) hanya Senin sampai Jumat, dikurangi hari libur perusahaan, hari sebelum tanggal masuk kerja, dan hari cuti yang disetujui. Akhir pekan di halaman ini tetap Sabtu dan Minggu, apa pun pengaturan hari libur perusahaan.
- Karyawan **tanpa shift** hanya diharapkan pada hari mereka benar-benar hadir, sehingga mereka tidak pernah dihitung tidak hadir dan tidak pernah ditandai terlambat.
- **Checked In Today** menghitung setiap kehadiran, tetapi **Daily Attendance Rate** hanya menghitung yang tervalidasi, sehingga keduanya dapat berbeda untuk hari yang sama.
