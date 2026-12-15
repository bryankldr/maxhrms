# **Audit dan Jadwal**

Dua tab lain dari katalog: **Audit**, log siapa yang membuka atau mengunduh laporan mana, dan **Jadwal**, laporan Anda sendiri yang dikirim melalui e-mail.

## **Tab Audit**

Tab **Audit** adalah log read-only aktivitas laporan: siapa yang membuka atau mengunduh laporan mana, dan kapan. Tab ini muncul di katalog hanya untuk superuser dan orang dengan *view employee*.

![Tab Audit dengan kotak pencarian, tombol Filter, dan daftar](media/report-audit-tab.png)

1. Tab Audit
2. Kotak pencarian
3. Tombol Filter
4. Daftar

Daftar memiliki kolom-kolom berikut:

| Kolom | Keterangan |
|---|---|
| **Laporan** | Nama laporannya |
| **Aksi** | **View**, **Export**, atau **Subscription** |
| **Karyawan** | Siapa yang melakukannya, dengan badge id |
| **Format** | PDF, Excel, atau CSV untuk ekspor dan pengiriman terjadwal. Kosong untuk view. |
| **Kapan** | Tanggal dan waktu |
| **Perusahaan** | Perusahaan yang dipilih |

Entri terbaru muncul paling atas, dan pager di bagian atas berpindah antar halaman. Angka pada tab adalah jumlah total entri untuk semua orang, bukan hanya milik Anda. Angka ini terus bertambah: membaca 42 saat kami pertama kali membuka halaman dan lebih dari 80 menjelang akhir, hampir semuanya adalah view kami sendiri.

- **View** dicatat setiap kali halaman laporan memuat angkanya atau jendela cetak memuat pratinjau. Ini berarti satu orang melihat satu laporan dapat meninggalkan beberapa entri, satu untuk setiap kali periode atau filter berubah.
- **Export** dicatat untuk setiap unduhan nyata. Pratinjau di dalam jendela cetak bukanlah ekspor.
- **Subscription** dicatat ketika laporan terjadwal dikirim (dibaca dari kode produk; kami tidak menjalankannya).

Halaman pertama di workspace demo penuh dengan view kami sendiri dari hari itu. Entri dari orang lain, misalnya ekspor PDF oleh Sofia Rossi, ada lebih jauh di bawah daftar.

### **Pencarian dan filter**

Kotak pencarian mencari kata dalam daftar saat Anda mengetik. **Filter** membuka tiga kotak.

![Filter Audit dengan Action, Report slug, User, dan Apply](media/report-audit-filter.png)

1. Action
2. Report slug
3. User
4. Apply

- **Action** memilih View, Export, atau Subscription.
- **Report slug** adalah akhir alamat laporan, seperti `turnover-attrition`.
- **User** adalah username atau alamat e-mail.

Setelah **Apply**, tombol Filter menampilkan berapa banyak filter yang aktif dan sebuah chip menamainya. Kami memilih **Action: Export** dan daftar berubah menjadi hanya unduhan.

![Tab Audit yang difilter ke entri Export](media/report-audit-exports.png)

1. Tombol Filter dengan satu filter aktif
2. Daftar ekspor

*Setiap baris menampilkan nama orang, format, dan waktu.*

Daftar ini read-only. Anda tidak dapat menghapus atau mengedit entri dari sini.

## **Tab Jadwal**

Tab **Jadwal** mencantumkan laporan yang **Anda** jadwalkan. Ini bersifat self-service dan pribadi: Anda hanya melihat jadwal yang Anda buat, bukan milik orang lain. Setiap jadwal dikirim lewat e-mail ke penerimanya sebagai file Excel atau PDF sesuai frekuensi yang Anda pilih.

![Tab Jadwal dengan daftar enam jadwal](media/report-schedule-tab.png)

1. Tab Jadwal
2. Kotak pencarian
3. Tombol Buat
4. Tombol Aktif dan Jeda
5. Daftar jadwal

Daftar memiliki kolom-kolom berikut: **Jadwal** (nama), **Laporan**, **Frekuensi**, **Penerima**, **Status** (Aktif atau Jeda), **Terakhir dikirim**, dan **Tindakan**. Workspace demo memiliki enam jadwal, misalnya *Weekly headcount for leadership* (Workforce Composition, mingguan) dan *Payroll register after payroll* (Payslip Register, bulanan), dua di antaranya berstatus Jeda.

Empat tombol kecil di **Tindakan** adalah **Edit**, **Kirim sekarang** (hijau), **Jeda atau Aktifkan**, dan **Hapus** (merah). Tombol **Aktif** dan **Jeda** di atas tabel memfilter daftar berdasarkan status.

### **Melihat satu jadwal**

Klik baris untuk melihat detailnya.

![Jendela detail jadwal dengan Edit, Send now, Pause/Activate, dan Delete](media/report-schedule-detail.png)

1. Nama jadwal
2. Detailnya
3. Empat tombolnya

Jendela menampilkan **Laporan**, **Frekuensi**, **Lampiran**, **Penerima**, **Status**, **Terakhir dikirim**, dan **Dibuat**. Dua panah di samping nama berpindah ke jadwal sebelumnya dan berikutnya. Empat tombol di bagian bawah melakukan hal berikut (dibaca dari kode produk; kami tidak mengklik satupun pada workspace bersama):

- **Edit** membuka formulir. Laporan tidak dapat diubah, tetapi yang lainnya bisa.
- **Send now** membangun laporan dan mengirimnya lewat e-mail ke penerima segera. Ini dihitung sebagai Subscription dalam log audit.
- **Pause/Activate** mematikan atau menyalakan jadwal. Jadwal yang dijeda tetap disimpan dan tidak mengirim apa pun.
- **Delete** menghapus jadwal.

### **Membuat jadwal**

Klik **Buat** (atau lonceng pada baris di katalog). Formulirnya sama seperti yang dijelaskan di [Jadwalkan laporan dari barisnya](/hr-id/functional/v2/report/standard-reports#schedule-a-report-from-its-row), tetapi di sini **Laporan** adalah daftar dropdown laporan yang dapat Anda jadwalkan.

![Formulir jadwal yang dibuka dari tombol Create, dengan dropdown laporan](media/report-schedule-create.png)

1. Dropdown laporan
2. Nama
3. Frekuensi
4. Hari kerja
5. Lampiran
6. Penerima
7. Save

*Formulir dibuka dan ditutup tanpa menyimpan.*

### **Bagaimana dan kapan jadwal dikirim**

Menyimpan jadwal tidak mengirim apa pun. Pengiriman dilakukan oleh tugas latar belakang yang berjalan sekali per jam (dijalankan dengan `manage.py run_scheduler`; tanyakan kepada administrator Anda untuk memastikan bahwa itu berjalan). Kami membaca aturan ini dari kode produk dan tidak menjalankannya:

- **Harian:** laporan dikirim pada pemeriksaan jam pertama setelah Anda menyimpannya, lalu kira-kira setiap 23 jam atau lebih.
- **Mingguan:** dikirim pada hari kerja yang Anda pilih, sekitar jam Anda membuatnya. Jika Anda membuatnya pada hari kerja yang dipilih, yang pertama dikirim pada hari yang sama.
- **Bulanan:** dikirim pada tanggal yang Anda pilih (tanggal 31 menjadi hari terakhir bulan yang lebih pendek).
- Formulir tidak memiliki pilihan periode. Setiap kali, laporan dijalankan dengan pengaturan standar, sehingga untuk kebanyakan laporan mencakup **Bulan ini** sampai hari pengiriman. Turnover (All Exits) selalu mencakup enam bulan bergulirnya.
- Pemilik jadwal harus **masih** memiliki izin untuk melihat dan mengunduh laporan tersebut ketika dijalankan. Jika tidak, tidak ada yang dikirim.
- E-mail keluar perusahaan harus terkonfigurasi, dan setidaknya satu penerima harus memiliki alamat e-mail pada catatan karyawan.
- Subjek e-mail adalah *[MAX HRMS]* diikuti nama jadwal, dan file dilampirkan.

Jika jadwal tidak pernah tiba, lihat [FAQ](/hr-id/functional/v2/report/faq).
