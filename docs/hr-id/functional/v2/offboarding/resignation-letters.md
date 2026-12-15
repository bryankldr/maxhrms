# **Surat Pengunduran Diri**

**Surat Pengunduran Diri** adalah tempat pengunduran diri seorang karyawan diminta dan diputuskan.

![Daftar Surat Pengunduran Diri dengan titik status dan aksi baris](media/resignation-list.png)

*Surat Pengunduran Diri, dibuka pada status Diminta.*

**Offboarding → Surat Pengunduran Diri** adalah tempat pengunduran diri seorang
karyawan diminta dan diputuskan. **Aktifkan terlebih dahulu:** di **Pengaturan
→ Offboarding → Aturan Offboarding**, aktifkan **Izinkan Permintaan
Pengunduran Diri** (lihat
[Aturan Offboarding](/hr-id/functional/v2/offboarding/rules)). Selama pengaturan ini nonaktif, daftar,
popup detail, tab profil, serta aksi batal dan hapus akan ditolak dengan
pesan "Fitur tidak diaktifkan pada pengaturan", dan hanya superuser yang masih
dapat membuka formulir pembuatan.

Pengguna dengan `offboarding.view_resignationletter` melihat **semua** surat
di perusahaan yang dipilih; tidak ada pembatasan ke tim karyawan itu sendiri.

## **Daftarnya**

Halaman diberi judul **Pengunduran Diri**, dengan kotak pencarian, **Filter**,
dan **Buat** di bilah alat. **Halaman dibuka dengan chip filter "Status: Diminta"
yang sudah diterapkan**, dengan **Simpan** dan tanda silang di sampingnya,
sehingga surat yang Disetujui, Ditolak, dan status lain tetap tersembunyi
sampai Anda mengklik titik status lain atau menghapus chip tersebut. Daftar
yang tidak menemukan hasil menyatakan "Tidak ada catatan terfilter saat ini". Lima titik berwarna di atas daftar
(Dibatalkan, Pembatalan Diminta, Ditolak, Disetujui, Diminta) memfilter
berdasarkan status dengan satu klik, dan setiap baris memiliki tepi berwarna
yang sesuai.

- **Kolom**: Karyawan, Judul, Tanggal Permintaan, **Awal Masa Pemberitahuan**,
  **Akhir Masa Pemberitahuan**, Status, Deskripsi (dipotong pada 30 karakter,
  teks lengkap saat di-hover), tombol **Komentar**, dan Aksi. Menu kebab pada
  header menampilkan atau menyembunyikan kolom, dan pilihan disimpan di
  browser Anda.
- **Pencarian** mencocokkan judul, nama depan atau belakang karyawan, atau ID
  badge.
- **Filter** memiliki Nama atau ID Badge, Karyawan, Status, Manajer
  pelapor, Departemen, Posisi pekerjaan, dan tanggal "Rencana mengundurkan
  diri", dengan area **Tambahkan filter** untuk rentang tanggal pada tanggal
  rencana keluar dan tanggal dibuat.
- **Kelompokkan menurut** menawarkan Karyawan, tanggal rencana keluar, Status,
  Departemen, Posisi Pekerjaan, dan Manajer Pelapor. Pengurutan dapat dilakukan
  pada Karyawan, Tanggal Permintaan, Awal Masa Pemberitahuan, dan Status.
- **Buat** membuka formulir **Buat Surat Pengunduran Diri**.
- Tidak ada tampilan kartu, tidak ada persetujuan, penolakan, atau penghapusan
  massal, dan tidak ada Ekspor. Setiap surat diputuskan satu per satu.
- Kolom **Aksi** pada baris berisi lima tombol ikon untuk surat yang Diminta:
  tanda centang hijau (**Setujui**), tanda silang merah (**Tolak**), amplop
  (**Kirim Email**), **Edit**, dan tempat sampah merah (**Hapus**). Kolom
  **Komentar** berisi tombol dokumen merah yang membuka panel komentar.
  Mengklik baris membuka popup detailnya.

![Formulir Buat Surat Pengunduran Diri](media/resignation-create.png)

*Membuat surat pengunduran diri.*

## **Membuat surat**

Siapa pun dapat membuat suratnya sendiri setelah pengaturan aktif; izin
`add_resignationletter` hanya berpengaruh dalam satu hal: pengguna yang
memegangnya juga mendapatkan kolom **Karyawan**, sehingga mereka dapat
mengajukan surat **atas nama** karyawan lain. Surat milik orang lain dibuat
untuk diri mereka sendiri.

Formulir memiliki tombol **Simpan** dan **Simpan Dan Tambah Lainnya**. Formulir
meminta **Judul** (wajib, hingga 100 karakter) dan **Deskripsi** (wajib,
editor teks kaya). Itu saja. **Tanggal rencana keluar tidak ditanyakan.** Surat
 diberi tanggal pada hari dibuat, dan tanggal itulah yang disebut daftar,
filter, pengelompokan, dan bagan Keluar Bulanan sebagai "rencana keluar pada".
Ini adalah tanggal pengajuan, bukan hari kerja terakhir yang sebenarnya; masa
pemberitahuan yang sebenarnya ditetapkan saat surat disetujui.

- Seorang karyawan hanya boleh memiliki **satu surat aktif** (Diminta, Disetujui,
  atau Pembatalan Diminta) dalam satu waktu. Surat kedua gagal dengan pesan
  "Surat pengunduran diri untuk karyawan ini sudah berstatus 'Diminta',
  'Disetujui' atau 'Pembatalan Diminta'."
- Judul dan deskripsi yang tampak seperti skrip atau HTML aktif ditolak.
- Ketika seorang karyawan (tanpa izin add) mengajukan atau mengedit surat yang
  Diminta, **manajer pelapor**-nya diberi tahu. Surat yang diajukan atas nama
  orang lain tidak memberi tahu siapa pun, dan setiap edit mengirim notifikasi
  kepada manajer sekali lagi.
- **Edit** hanya berfungsi selama status masih Diminta, untuk pemilik atau
  pengguna dengan `change_resignationletter`. Surat yang ditolak atau dibatalkan
  tidak dapat diubah.

## **Status dan alur perpindahan surat**

Statusnya adalah **Diminta** (status awal), **Disetujui**,
**Ditolak**, **Pembatalan Diminta**, dan **Dibatalkan**.

| Dari | Ke | Siapa | Cara |
|---|---|---|---|
| (baru) | Diminta | Karyawan, atau pengguna dengan `add_resignationletter` atas namanya | Formulir Buat |
| Diminta | Disetujui | `change_resignationletter` | Tombol **Setujui** dan dialognya |
| Diminta | Ditolak | `change_resignationletter` | Tombol **Tolak**, alasan wajib diisi |
| Diminta | Dibatalkan | Karyawan, langsung | **Batalkan Permintaan**, alasan wajib diisi |
| Disetujui | Pembatalan Diminta | Karyawan | **Minta Pembatalan**, alasan wajib diisi |
| Pembatalan Diminta | Dibatalkan | `change_resignationletter`, tidak pernah untuk suratnya sendiri kecuali superuser | **Setujui Pembatalan** |
| Pembatalan Diminta | Disetujui | Sama | **Tolak Pembatalan** |

Aturan yang ditegakkan sistem:

- Surat yang sudah Ditolak tidak dapat disetujui atau ditolak lagi.
- Surat yang Dibatalkan atau dalam status Pembatalan Diminta tidak dapat
  disetujui atau ditolak dari tombol biasa.
- **Tolak** membuka popup kecil **Alasan Penolakan** dengan kotak teks dan
  tombol **Simpan**.
- Menolak tanpa alasan gagal dengan pesan "Harap berikan alasan untuk menolak
  permintaan". Pembatalan juga memerlukan alasan (hingga 255 karakter).
- Anda tidak dapat memutuskan pembatalan surat Anda sendiri.
- Hapus dinonaktifkan di antarmuka untuk surat yang Disetujui dan Pembatalan
  Diminta, dan memerlukan `delete_resignationletter`.

![Dialog persetujuan dengan tanggal offboarding dan masa pemberitahuan](media/resignation-approve.png)

*Menyetujui surat: pilih offboarding dan masa pemberitahuan.*

## **Menyetujui surat**

**Setujui** membuka konfirmasi, "Apakah Anda benar-benar ingin menyetujui permintaan ini?",
dengan:

- **Tambahkan ke**: proses offboarding tempat karyawan akan bergabung.
- **Awal masa pemberitahuan**: hari ini secara bawaan.
- **Akhir masa pemberitahuan**: awal ditambah masa pemberitahuan bawaan (misalnya
  1 Maret 2027 untuk awal 1 Desember dengan bawaan 90 hari; 30 hari jika
  tidak ada yang dikonfigurasi), dihitung ulang saat Anda mengubah tanggal awal.
  Kedua tanggal dapat diedit.

Dialog memiliki tombol **Konfirmasi** dan **Tutup**. Daftar **Tambahkan ke**
dimulai dari proses offboarding pertama dalam daftar.

Saat disetujui, karyawan ditambahkan ke proses offboarding tersebut, ditempatkan
di **tahap yang dibuat paling awal**, dengan tanggal awal pemberitahuan, tanggal
akhir pemberitahuan, dan panjang pemberitahuan dalam hari yang disimpan.
Karyawan diberi tahu ("Permintaan pengunduran diri telah Disetujui"). **Tidak ada hal
lain yang terjadi secara otomatis:** tidak ada tugas yang ditugaskan, karyawan
tidak diarsipkan, dan login mereka tetap aktif hingga seseorang memindahkan
mereka ke tahap Diarsipkan. Jika karyawan sudah berada dalam proses
offboarding, catatan tersebut digunakan kembali dan dipindahkan kembali ke
tahap yang dipilih dengan tanggal baru.

Hal-hal yang perlu diketahui:

- **Penyetujuan memerlukan adanya proses offboarding.** Jika tidak ada yang
  dapat dipilih, surat tetap disimpan sebagai Disetujui tetapi tidak ada
  catatan offboarding yang dibuat, dan aksi berakhir dengan error. Buat proses
  offboarding di Proses Keluar terlebih dahulu.
- **Surat yang Disetujui masih dapat ditolak**, dan tombol mengizinkannya.
  Karyawan kemudian tidak dikeluarkan dari offboarding, sehingga surat
  berstatus Ditolak sementara mereka tetap berada di pipeline.
- **Menyetujui pembatalan mengeluarkan karyawan dari proses offboarding**
  ("Pembatalan pengunduran diri disetujui. &lt;nama> dikeluarkan dari offboarding."),
  termasuk tugas dan catatan mereka. Jika mereka sudah diarsipkan, akses
  mereka tidak dipulihkan.

## **Kolom masa pemberitahuan**

Untuk surat yang Disetujui yang karyawannya berada dalam proses offboarding,
**Awal Masa Pemberitahuan** dan **Akhir** menampilkan tanggal sebenarnya dari
offboarding tersebut. Untuk semua surat lainnya, Awal adalah hari surat diajukan
dan Akhir adalah awal ditambah masa pemberitahuan bawaan, dan Akhir dikosongkan
**kosong** ketika modul Payroll tidak terpasang atau belum memiliki pengaturan
masa pemberitahuan yang disimpan.

## **Popup detail**

![Popup detail surat pengunduran diri](media/resignation-detail.png)

*Detail surat, dengan tombol keputusan di bagian bawah.*

Mengklik baris membuka popup dengan judul surat, lengkap dengan panah
sebelumnya dan berikutnya. Popup menampilkan karyawan (dengan tautan ke profil mereka), departemen dan posisi pekerjaan mereka, tanggal permintaan,
awal dan akhir masa pemberitahuan, status, dan deskripsi. **Alasan Penolakan**
muncul untuk surat yang Ditolak, dan **Alasan Pembatalan** untuk surat dalam
status Pembatalan Diminta atau Dibatalkan. Tombolnya adalah **Setujui** dan
**Tolak** (untuk `change_resignationletter`), **Setujui Pembatalan** dan
**Tolak Pembatalan** saat pembatalan tertunda, **Edit** (selama berstatus
Diminta), dan **Hapus**.

## **Komentar**

![Panel komentar pada surat pengunduran diri](media/resignation-comments.png)

*Tombol Komentar membuka panel samping untuk diskusi pada satu surat.*

Tombol **Komentar** membuka panel samping berjudul **Komentar**, dengan kotak
**Tambah Komentar** di bagian atas. Setiap komentar menampilkan teksnya,
tanda tempat sampah untuk menghapusnya, **+** untuk melampirkan berkas, dan
"Oleh &lt;nama> pada surat pengunduran diri &lt;nama>" dengan tanggal dan waktu.
Panel ini tersedia untuk pemilik surat, manajer pelapor pemilik, dan pengguna
dengan `change_resignationletter`. Tulis pada kotak dan klik **Tambah**. Berkas
(`.jpg`, `.jpeg`, `.png`, `.pdf`) ditambahkan dengan ikon **+** pada komentar
yang sudah ada, bukan saat menulisnya, dan ikon minus menghapus satu. Komentar
dapat dihapus oleh penulisnya atau oleh `change_resignationletter`.

Siapa yang diberi tahu tentang komentar: manajer ketika pemilik berkomentar,
pemilik ketika manajer berkomentar, dan keduanya ketika orang lain (HR)
berkomentar. Jika pemilik berkomentar dan tidak memiliki manajer pelapor,
tidak ada yang diberi tahu. Manajer yang tidak memiliki `view_resignationletter`
menerima notifikasi tetapi ditolak pada tautannya.

## **Notifikasi lainnya**

| Peristiwa | Siapa yang diberi tahu |
|---|---|
| Karyawan meminta pembatalan surat yang Disetujui | Manajer pelapor |
| Surat disetujui atau ditolak | Karyawan |
| Pembatalan disetujui atau ditolak | Karyawan |

Semua ini adalah notifikasi dalam aplikasi. **Modul ini tidak mengirim email
otomatis.** Tombol **Kirim Email** membuka composer email karyawan umum dan
memerlukan `employee.change_employee` atau menjadi manajer pelapor karyawan,
yang lebih ketat daripada izin tombol itu sendiri.

## **Pada profil karyawan**

![Tab Pengunduran Diri pada profil karyawan sendiri](media/resignation-profile-tab.png)

*Tab Pengunduran Diri pada profil karyawan sendiri.*

Profil karyawan sendiri memiliki tab **Pengunduran Diri** ketika pengaturan
aktif. **Tab ini hanya muncul pada profil karyawan itu sendiri**, bukan untuk
HR atau superuser yang melihat orang lain. Jika tidak ada surat, tab ini
menyatakan "Tidak ada catatan tersedia saat ini". Tab ini menampilkan surat-surat
karyawan tersebut dengan popup detail baca-saja, tombol **Buat** (formulir yang
sama, dengan **Simpan** dan **Simpan Dan Tambah Lainnya**), dan pada kolom
**Opsi**, **Edit** serta, untuk pemiliknya, **Batalkan Permintaan** untuk
surat yang Diminta atau **Minta Pembatalan** untuk surat yang Disetujui
(diaktifkan abu-abu dengan tooltip untuk status lain). Kirim Email dan Hapus
muncul di kolom tersebut hanya untuk pengguna dengan izin yang sesuai, sehingga
karyawan yang melihat suratnya sendiri hanya melihat **Edit** dan tanda
silang merah untuk **Batalkan Permintaan**. Tanda silang membuka popup
**Batalkan Permintaan** dengan kotak "Alasan Pembatalan" dan tombol **Kirim**.
