# **Proses Keluar**

**Proses Keluar** adalah papan kerja: proses offboarding, tahap-tahapnya dan tugasnya, serta karyawan yang bergerak melaluinya.

![Proses Keluar dalam tampilan daftar, satu bagian per tahap](media/exit-process-list.png)

*Proses Keluar dalam tampilan daftar.*

**Offboarding → Proses Keluar** adalah papan kerja. Halaman ini memiliki satu
**tab per proses offboarding** (proses offboarding adalah program keluar
bernama, misalnya "Keluar 2026"), masing-masing dengan lencana yang
menghitung karyawannya. Bilah alat memiliki kotak pencarian, **Filter**,
sakelar **daftar / kartu** (pilihan Anda diingat), dan **Buat** untuk pengguna
dengan `add_offboarding`.

Siapa yang dapat masuk: pengguna dengan `offboarding.view_offboarding`,
manajer proses offboarding, tahap, atau tugas mana pun, dan karyawan yang
saat ini sedang dalam proses offboarding. Karyawan dalam proses offboarding
melihat tab-nya tetapi, dalam daftar, hanya **barisnya sendiri**, dan hanya
dapat membuka **Catatan** serta mengubah **status tugasnya sendiri**.

## **Membuat proses offboarding**

![Wizard Buat Offboarding, langkah Informasi Dasar](media/offboarding-create-basics.png)

*Langkah 1 wizard: informasi dasar.*

**Buat** membuka wizard dua langkah.

1. **Informasi Dasar** ("Judul, deskripsi, manajer, dan status"): **Judul
   Offboarding** (hingga 20 karakter), **Deskripsi**, **Manajer** (dicari dari
   daftar karyawan), dan **Status** (Sedang Berjalan secara bawaan).
   Semuanya wajib. **Lanjut** menuju langkah 2.
2. **Pipeline** ("Tahap bawaan atau kustom"): pilih pipeline **bawaan** atau
   bangun pipeline **kustom**, lalu **Simpan**. **Kembali** kembali ke langkah
   1.

![Wizard Buat Offboarding, langkah Pipeline dengan tahap bawaan](media/offboarding-create-pipeline.png)

*Langkah 2: pipeline tahap.*

Langkah 2 menjelaskan: "Pilih tahap-tahap yang dilalui karyawan untuk proses
offboarding ini. Anda selalu dapat menambah, mengganti nama, atau mengubah
urutan tahap nanti dari pipeline." Langkah ini menawarkan dua kartu,
**Pipeline bawaan** ("Satu tahap untuk setiap jenis tahap") dan **Pipeline
kustom** ("Bangun tahap yang Anda butuhkan"), menampilkan daftar tahap
dengan tag jenis berwarna pada masing-masing, dan memiliki tombol **Buat
pipeline kustom**.

Pipeline bawaan memiliki enam tahap, dalam urutan ini: **Masa Pemberitahuan**
(Notice Period), **Wawancara keluar**, **Serah Terima Pekerjaan**, **FNF**,
**Perpisahan** (Farewell), dan **Diarsipkan**. Dalam pipeline kustom, setiap
tahap dapat diganti nama, diberi jenis, diseret ke urutan tertentu, atau
dihapus. Aturannya: tahap memerlukan nama maksimal 20 karakter, nama harus
unik (mengabaikan huruf besar/kecil), setiap tahap memerlukan jenis yang
valid, dan pipeline berisi antara 1 sampai 30 tahap. Tahap yang masih memiliki
karyawan atau tugas tidak dapat dihapus ("Tahap ini memiliki karyawan atau
tugas. Pindahkan atau hapus terlebih dahulu sebelum menghapusnya.").

Proses offboarding juga memiliki **Status** **Sedang Berjalan** (bawaan)
atau **Selesai**. Ini hanyalah label yang Anda tetapkan secara manual, dan
tidak ada yang mengubahnya secara otomatis.

## **Tahap dan jenisnya**

Setiap tahap memiliki **Judul Tahap**, **jenis**, dan **Manajer Tahap**, semua
wajib. Formulir **Buat Tahap Offboarding** memiliki tiga kolom ini dan tombol
**Simpan** serta **Simpan Dan Tambah Lainnya**.
Jenis-jenisnya adalah **Masa pemberitahuan** (Notice period), **Wawancara**,
**Serah terima pekerjaan** (Work handover), **Pelunasan FnF**, **Lainnya**,
dan **Diarsipkan**. **Hanya Diarsipkan yang memiliki efek.** Jenis lain adalah
label yang digunakan untuk mengelompokkan tahap pada dasbor dan dalam filter.
Tidak ada tautan ke Payroll untuk pelunasan akhir, dan tidak ada pengingat
otomatis untuk mengembalikan aset.

Tombol **Aksi** pada header proses offboarding (di samping **Tambah**) berisi
**Tambah Tahap** dan **Kelola Urutan Tahap** (untuk `add_offboardingstage`
atau manajer proses offboarding), **Edit** (untuk `change_offboarding` atau
manajernya), dan **Hapus** (untuk `delete_offboarding`). Setiap bagian tahap
juga memiliki tombol **Aksi** sendiri dengan **Edit** dan **Hapus** untuk tahap
tersebut.

![Popup Kelola Urutan Tahap](media/exit-process-stage-order.png)

*Kelola Urutan Tahap: seret tahap ke urutan yang diinginkan dan simpan.*

- **Kelola Urutan Tahap** membuka popup **Perbarui Urutan Tahap**: daftar
  tahap yang dapat diseret, masing-masing dengan pegangan dan nomor, serta
  tombol **Simpan**. Tahap yang belum pernah diberi urutan semuanya
  menampilkan "0."; menyimpan akan menomori dari 1.
- **Tahap yang ditambahkan dengan Tambah Tahap tampil pertama** sampai Anda
  menyimpan urutan baru dengan Kelola Urutan Tahap, karena tahap itu berawalan
  tanpa nomor.
- **Menghapus tahap yang berisi karyawan akan menghapus catatan offboarding
  karyawan-karyawan tersebut** (beserta tugas dan catatan mereka), sedangkan
  tahap yang berisi **tugas** sama sekali tidak dapat dihapus. Konfirmasi
  penghapusan mencantumkan apa yang akan hilang.
- Menghapus tahap memerlukan `delete_offboardingstage`, meskipun tombol
  **Hapus** ditampilkan untuk `delete_offboarding`.

## **Menambahkan karyawan**

![Formulir Tambah Karyawan](media/exit-process-add-employee.png)

*Menambahkan karyawan ke proses offboarding.*

Tombol **Tambah** di bagian atas tab proses offboarding (untuk
`add_offboardingemployee` atau manajer proses offboarding) membuka formulir
dengan **Karyawan**, **Tahap**, **Masa Pemberitahuan Dimulai** (wajib), dan
**Masa Pemberitahuan Berakhir** (opsional), dengan tombol **Simpan** dan
**Simpan Dan Tambah Lainnya**. Tanggal berakhir diisi awal sebagai tanggal
awal ditambah masa pemberitahuan bawaan (misalnya 1 Maret 2027 untuk awal
1 Desember dengan bawaan 90 hari).

- Seorang karyawan hanya dapat berada dalam **satu** proses offboarding pada
  satu waktu ("Karyawan offboarding dengan Karyawan ini sudah ada.").
- Tidak ada yang memeriksa bahwa tanggal berakhir setelah tanggal awal.
- **Tanggal berakhir tidak dihitung ulang saat Anda mengubah tanggal awal.**
  Tanggal tersebut diisi sekali saja.
- Karyawan diberi tahu: "Anda telah ditambahkan ke tahap &lt;tahap> dari
  &lt;offboarding>".
- **Edit** (pensil) membuka kembali formulir yang sama dan tidak tersedia
  setelah karyawan berada di tahap Diarsipkan.

Karyawan juga masuk ke sini ketika surat pengunduran diri disetujui (lihat
[Surat Pengunduran Diri](/hr-id/functional/v2/offboarding/resignation-letters#approving-a-letter)).

## **Daftarnya**

Di bawah tab, header menampilkan nama proses offboarding dengan tombol
**Aksi**-nya dan tombol **Tambah**. Kemudian daftar memiliki satu bagian yang
dapat dilipat per tahap, berurutan, dengan jumlah karyawan di header, dan 10
baris per tahap. Setiap bagian memiliki bilah sendiri dengan **Pilih**,
tombol **Aksi** untuk tahap tersebut, dan, setelah baris dipilih, **Perbarui**.
Tahap kosong menyatakan "Tidak ada catatan ditemukan." Judul tahap hanya
diperiksa keunikannya dalam wizard, sehingga sebuah proses offboarding dapat
berakhir memiliki dua tahap dengan nama sama, seperti dua tahap "Masa
Pemberitahuan".

- **Kolom**: Karyawan, **Masa Pemberitahuan** ("Dalam 12 hari", "hari ini",
  atau "Masa pemberitahuan berakhir"), Tanggal Mulai, Tanggal Berakhir,
  **Tahap**, Dibuat Pada, dan **Status Tugas** (lencana `selesai / total`
  melintasi **semua** tugas yang ditugaskan kepada karyawan, di setiap tahap).
- Setelah itu, tahap menampilkan **satu kolom per tugas** yang dimilikinya
  (lihat [Tugas](#tasks)). Setiap header kolom tugas memiliki pensil dan
  tempat sampah, dan tombol **+ Tugas** mengikuti kolom tugas terakhir. Sel
  menampilkan dropdown status tugas (misalnya **Todo**), atau tombol
  **Tugaskan** (Assign) ketika tugas belum diberikan kepada karyawan tersebut.
- Sel **Tahap** berupa dropdown bagi manajer tahap dan pengguna dengan
  `change_offboarding` atau `change_offboardingemployee`, dan teks biasa bagi
  orang lain.
- **Pencarian** mencocokkan nama depan karyawan, judul tahap, dan judul
  proses offboarding. **Filter** menawarkan Departemen, Posisi Pekerjaan,
  Peran Pekerjaan, Jenis Karyawan, Shift, dan Jenis Pekerjaan untuk karyawan,
  Manajer dan Status untuk proses offboarding, Offboarding dan Jenis Tahap
  untuk tahap, serta rentang tanggal untuk awal pemberitahuan, akhir
  pemberitahuan, tanggal dibuat, dan tanggal alasan keluar dicatat. Tidak ada
  Kelompokkan menurut di sini.
- Tombol **Pilih** memilih baris untuk **Perbarui** massal, yang dapat
  menetapkan tahap (hanya untuk pengguna yang boleh mengubah tahap) dan status
  untuk setiap tugas pada tahap tersebut.

### **Memindahkan karyawan antar tahap**

Pilih tahap baru pada dropdown **Tahap**.

- **Tugas wajib memblokir perpindahan.** Jika karyawan memiliki tugas
  yang ditugaskan dan ditandai **Wajib** yang belum Selesai di **tahap
  saat ini**, perpindahan ditolak dengan popup "Tidak Dapat Mengubah Tahap:
  Selesaikan tugas wajib berikut sebelum berpindah ke tahap berikutnya". Ini
  berlaku untuk tahap tujuan mana pun, mundur maupun maju. Tugas yang tidak
  ditugaskan kepada karyawan tidak memblokir.
- Jika berhasil, karyawan diberi tahu: "Tahap offboarding telah diubah".

![Tahap Diarsipkan dengan Un Archive pada aksi baris](media/exit-process-archived-stage.png)

*Tahap Diarsipkan: karyawan tidak lagi aktif.*

### **Apa yang dilakukan tahap Diarsipkan**

**Memindahkan karyawan ke tahap berjenis Diarsipkan, melalui dropdown,
mengarsipkan mereka**: catatan karyawan ditandai tidak aktif dan login mereka
(beserta akses API) dinonaktifkan. Ini adalah satu-satunya efek otomatis dalam
modul ini.

- **Ini dapat dibatalkan.** Pada tahap Diarsipkan, aksi baris **Un Archive**
  memulihkan karyawan dan login mereka, dan membiarkan mereka di tahap
  Diarsipkan. Baik arsip maupun un-arsip memerlukan `employee.delete_employee`.
- **Memindahkan mereka keluar dari Diarsipkan melalui dropdown tidak
  memulihkan akses.** Gunakan **Un Archive**.
- **Pengarsipan dapat diam-diam dibatalkan.** Jika karyawan masih menjadi
  manajer pelapor, atau manajer rekrutmen atau onboarding, sistem tetap
  mengaktifkan mereka meskipun tahapnya berstatus Diarsipkan, tanpa peringatan
  saat Anda memilih tahap tersebut. Tangani peran mereka terlebih dahulu
  menggunakan **Tampilkan catatan yang dikelola** (di bawah). Superuser
  terakhir tidak pernah dapat diarsipkan.
- **Menyeret kartu dan Perbarui massal tidak mengarsipkan siapa pun.** Keduanya
  hanya mengubah tahap, dan melewatkan pemeriksaan tugas wajib serta notifikasi.

### **Aksi baris dan popup detail**

![Popup detail karyawan dengan status tugas](media/exit-process-employee-detail.png)

*Detail karyawan, dengan tugas dan tahapnya.*

Untuk manajer tahap dan pengguna dengan `change_offboarding` atau
`change_offboardingemployee`, setiap baris memiliki serangkaian ikon untuk
**Kirim Email**, **Catatan**, **Arsip / Un Archive** (hanya pada tahap
Diarsipkan), **Tampilkan catatan yang dikelola**, **Edit** (tidak pada tahap
Diarsipkan), dan **Hapus** (juga memerlukan
`delete_offboardingemployee`). Orang lain, termasuk karyawan itu sendiri,
hanya mendapatkan **Catatan**. Mengklik baris membuka popup dengan email
karyawan, posisi pekerjaan, kontak, tanggal masa pemberitahuan, tahap, dan
dropdown status untuk setiap tugas yang ditugaskan kepadanya.

**Tampilkan catatan yang dikelola** (ikon orang) hanya aktif untuk karyawan
yang mengelola sesuatu, dan berwarna abu-abu jika tidak. Popup ini membuka
popup **Ubah Penunjukan Jabatan** (Change the Designations) yang berbunyi
"&lt;nama> ditugaskan sebagai." dan mencantumkan setiap peran yang mereka pegang,
seperti **Manajer pelapor**, **Manajer rekrutmen**, **Manajer tahap rekrutmen**,
dan **Manajer tahap onboarding**, masing-masing dengan dropdown **Ganti
Karyawan**. Pilih siapa yang mengambil alih setiap peran dan klik **Kirim**
(atau **Batal**). Lakukan ini sebelum mengarsipkan karyawan yang keluar dan
mengelola orang lain.

Pada tahap **Diarsipkan**, baris menampilkan **Un Archive** (ikon kotak arsip,
dengan tooltip "Un Archive") menggantikan **Edit**.

**Hapus** menghapus catatan offboarding beserta tugas, catatan, dan alasan
keluar mereka, dan tidak mengubah apakah karyawan aktif.

## **Tampilan kartu**

![Proses Keluar dalam tampilan kartu, satu kolom per tahap](media/exit-process-cards.png)

*Tampilan kartu: satu kolom per tahap, masing-masing 10 kartu.*

Tampilan kartu menampilkan satu kolom per tahap. Setiap header kolom memiliki
panah lipat, jumlah karyawan, judul tahap, dan menu **⋮**, dan setiap kartu
berisi avatar, nama, menu **⋮**, serta tanggal awal dan akhir masa
pemberitahuan. Seret kartu ke kolom lain untuk memindahkan karyawan.
Perpindahan antar kolom meminta server terlebih dahulu dan diblokir oleh
tugas wajib, seperti di atas. **Tampilan kartu tidak dibatasi ke catatan
Anda sendiri:** siapa pun yang dapat membuka halaman dapat melihat setiap
kartu, termasuk karyawan yang sedang dalam proses offboarding.

## **Tugas**

![Formulir tugas offboarding](media/exit-process-task-form.png)

*Membuat tugas offboarding.*

**Tugas** adalah to-do yang dimiliki oleh suatu tahap, seperti "Kembalikan
laptop" atau "Serahkan dokumen". Tugas setiap tahap muncul sebagai kolom
dalam daftar.

- Tombol **+ Tugas** (untuk setiap manajer) membuka formulir dengan **Judul
  Tugas** (hingga 30 karakter), **Manajer Tugas** (wajib), **Tahap**, sakelar
  **Wajib** (nonaktif secara bawaan), dan **Tugas Untuk** (Task To), karyawan
  yang akan ditugasi, ditampilkan sebagai chip yang dapat dihapus. Formulir
  memiliki tombol **Simpan** dan **Simpan Dan Tambah Lainnya**. Saat
  membuat, **Tugas Untuk** diisi dengan semua orang yang saat ini berada di
  tahap tersebut.
- Judul tugas harus unik dalam satu tahap. Tugas dengan **tanpa tahap**
  ("Semua Tahap dalam Offboarding") tidak pernah muncul sebagai kolom dan
  tidak pernah memblokir perpindahan.
- Setiap tugas memiliki pensil untuk mengedit dan tempat sampah untuk
  menghapus, ditampilkan kepada semua orang yang melihat daftar. Server yang
  memutuskan: menghapus memerlukan `delete_offboardingtask`, dan menghapus
  tugas dari setiap karyawan.
- Pada sel tugas kosong, **Tugaskan** memberikan tugas itu kepada karyawan
  tersebut. Penugasan memberi tahu karyawan: `Tugas offboarding "<judul>"
  telah ditugaskan`.
- Status tugas adalah **Todo**, **Sedang dikerjakan**, **Tersendat**, atau
  **Selesai**. Sel menjadi dropdown bagi manajer tugas, manajer tahap,
  pengguna dengan `change_employeetask` atau `change_offboardingtask`, dan
  karyawan itu sendiri. Mengubahnya memberi tahu manajer tugas ("Status Tugas
  Offboarding telah diperbarui").
- Halaman **Tugas Offboarding** tersendiri tersedia di
  `/offboarding/employee-tasks-view/`, tetapi **tidak memiliki entri sidebar**.
  Satu-satunya tautan ke sana adalah potongan bagan **Penyelesaian Tugas**
  pada dasbor, yang membukanya dengan filter status tersebut. Ini adalah
  daftar baca-saja dari setiap tugas yang ditugaskan, terbaru lebih dulu,
  dengan kotak pencarian, **Filter**, dan sakelar kolom. Kolomnya adalah
  **Karyawan**, **Tugas**, **Tahap**, **Offboarding**, dan **Status**. Tidak
  ada tombol Buat, tidak ada aksi baris, dan tidak ada pilihan massal. Roti
  (breadcrumb) menampilkan nama halaman mentah "employee-tasks-view".

## **Catatan dan email**

![Panel samping Catatan untuk karyawan offboarding](media/exit-process-notes.png)

*Catatan pada karyawan offboarding.*

Tombol **Catatan** membuka panel samping berjudul "Catatan &lt;nama>", dengan
kotak **Tambah Komentar** di bagian atas (tempat Anda mengetik catatan). Jika
tidak ada catatan, panel menyatakan "Belum ada catatan yang ditambahkan untuk
karyawan ini". Setiap catatan menampilkan siapa yang menulisnya dan tahap
yang ditempati karyawan saat itu. Tambahkan catatan dengan mengetik,
tambahkan berkas dengan **+** pada catatan, dan hapus catatan atau berkas
dengan ikon tempat sampah atau minus (ditampilkan untuk manajer tahap dan
pengguna dengan `change_offboarding` atau `change_offboardingemployee`).

**Kirim Email** membuka composer karyawan umum. Memerlukan
`employee.change_employee` atau menjadi manajer pelapor karyawan.

## **Alasan keluar**

Dasbor memiliki bagan **Alasan Keluar** dan daftar dapat difilter menurut
alasan keluar, tetapi **Proses Keluar tidak memiliki formulir untuk mencatatnya.**
Alasan keluar hanya dibuat di luar layar ini (impor data atau API), sehingga
bagan kosong hingga saat itu.

## **Notifikasi dan otomatisasi**

| Peristiwa | Siapa yang diberi tahu |
|---|---|
| Karyawan ditambahkan ke tahap | Karyawan |
| Tahap diubah melalui dropdown | Karyawan yang dipindahkan |
| Tugas ditugaskan | Karyawan |
| Status tugas diubah | Manajer tugas |

Semua ini adalah notifikasi dalam aplikasi. **Modul ini tidak mengirim email
otomatis, dan tidak memiliki pekerjaan terjadwal (scheduled jobs).** Tidak
ada yang memindahkan karyawan saat masa pemberitahuannya berakhir, dan tidak
ada yang menautkan pelunasan akhir ke Payroll.
