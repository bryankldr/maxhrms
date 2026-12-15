# **Dasbor Offboarding**

**Dasbor Offboarding** menampilkan empat kartu, pipeline offboarding, enam bagan, dan dua panel samping.

![Dasbor Offboarding dengan kartu, tile pipeline, bagan, dan panel samping](media/offboarding-dashboard.png)

*Dasbor Offboarding.*

**Offboarding → Dasbor** (memerlukan `offboarding.view_offboarding`). Halaman ini
diberi judul **Dasbor Offboarding**, dengan tanggal hari ini dan indikator
pembaruan di bawah judul. Di kanan atas terdapat tombol periode (**Hari Ini**,
**Minggu Ini**, **Minggu Lalu**, **Bulan Ini**, **Bulan Lalu**, **Tahun Ini**),
pemilih tanggal Dari / Sampai, tombol **Sesuaikan**, serta indikator
pembaruan ("Baru saja", lalu "3m yang lalu", dan seterusnya) dengan tombol
aktif/nonaktif. Halaman dibuka pada bulan berjalan, dan rentang yang dipilih
disimpan untuk sesi browser. Halaman ini memperbarui dirinya sendiri setiap 5
menit dan berhenti sementara saat tab disembunyikan.

**Sesuaikan** membuka panel tempat Anda menggeser keenam bagan ke urutan baru
dan mengaktifkan atau menonaktifkan masing-masing. Pilihan ini hanya disimpan di
browser Anda, dan berlaku untuk bagan, bukan untuk kartu atau dua panel samping.

**Dasbor tidak dibatasi ke pekerjaan Anda sendiri.** Semua orang yang dapat
membukanya melihat angka seluruh perusahaan untuk perusahaan yang dipilih.

## **Kartu KPI**

- **Offboarding Aktif**: karyawan yang berada dalam proses offboarding dan
  belum berada di tahap **Diarsipkan** (Archived), dengan lencana "Tingkat
  Keluar" (Exit Rate). Ini adalah kondisi terkini. Klik untuk membuka daftar
  Proses Keluar tanpa tahap yang diarsipkan.
- **Pengunduran Diri**: surat yang masih berstatus **Diminta** (Requested),
  sepanjang waktu, dengan lencana berapa banyak yang disetujui dalam periode
  terpilih ("N Disetujui") atau "Menunggu Peninjauan". Klik untuk membuka daftar
  Surat Pengunduran Diri.
- **Penyelesaian Tugas**: tugas offboarding yang selesai dibagi dengan semua
  tugas yang ditugaskan, sebagai persentase, dengan "X/Y Tugas Selesai". Ini
  adalah kondisi terkini dan tidak dapat diklik.
- **Masa Pemberitahuan Segera Berakhir**: karyawan yang masa pemberitahuan
  (notice period)-nya berakhir dalam 7 hari ke depan (dan belum diarsipkan).
  Klik untuk membuka daftar untuk rentang tersebut.

## **Bagan dan panel**

- **Pipeline Offboarding**: enam tile dalam satu baris, dihubungkan oleh
  panah, satu untuk setiap jenis tahap (Masa Pemberitahuan, Wawancara Keluar,
  Serah Terima Pekerjaan, FNF, Perpisahan, Diarsipkan), masing-masing dengan
  jumlah karyawan yang saat ini berada di tahap jenis tersebut di semua
  proses offboarding. Bagan ini mengabaikan periode. Klik tile untuk membuka
  daftar Proses Keluar untuk jenis tersebut.

Setiap bagan di bawah memiliki subtitle yang mengulang periode, misalnya
"Pengajuan surat — Bulan Ini · Desember 2026", "Offboarding menurut departemen",
atau "Alasan karyawan keluar", dan bagan kosong menyatakan apa yang kurang
("Tidak ada pengunduran diri", "Tidak ada tugas").

- **Status Pengunduran Diri**: diagram donat surat yang dibuat dalam periode,
  menurut status. Bagan ini disembunyikan ketika pengaturan pengunduran diri
  nonaktif.
- **Penyelesaian Tugas**: diagram donat tugas yang dibuat dalam periode,
  menurut Todo (Belum dikerjakan), In progress (Sedang dikerjakan), Stuck
  (Tersendat), dan Completed (Selesai). **Selesai** awalnya dinonaktifkan di
  legenda.
- **Turnover Departemen**: catatan offboarding yang dibuat dalam periode,
  menurut departemen karyawan. Karyawan tanpa departemen tidak disertakan.
- **Alasan Keluar**: alasan keluar yang dicatat dalam periode, menurut judul.
- **Keluar Bulanan**: satu batang untuk setiap bulan dalam rentang, menghitung
  surat yang tanggal "rencananya keluar pada" jatuh pada bulan tersebut dan
  berstatus Diminta, Disetujui, atau Pembatalan Diminta.
- **Pelacak Masa Pemberitahuan**: hingga 15 karyawan yang masa pemberitahuannya
  berakhir dalam 30 hari ke depan, yang terdekat lebih dulu, masing-masing
  dengan tahapnya, tanggal berakhir, dan lencana sisa hari, seperti "26h"
  (hijau, atau kuning pada 7 hari atau kurang). Bagan ini mengabaikan periode.
- **Aset Belum Dikembalikan**: hanya saat modul Aset terpasang. Aset yang
  masih dipegang karyawan yang masa pemberitahuannya berakhir dalam periode
  terpilih, dengan lencana "Belum Dikembalikan". Klik untuk membuka alokasi
  karyawan tersebut.

Hal-hal yang perlu diketahui:

- **Tingkat Keluar** adalah offboarding yang diarsipkan sepanjang waktu
  dibagi dengan jumlah karyawan aktif *saat ini*. Orang yang sudah keluar tidak
  lagi aktif, sehingga penyebutnya menyusut dan tingkatnya dapat melebihi
  100%.
- Kartu **Pengunduran Diri** tetap tampil ketika pengaturan pengunduran diri
  nonaktif, tetapi tautannya akan ditolak.
- **Turnover Departemen** dan **Alasan Keluar** membuka daftar Surat
  Pengunduran Diri, tetapi daftar tersebut hanya menemukan surat yang
  terhubung dengan catatan offboarding, dan menyetujui surat tidak membuat
  tautan itu. Penelusuran dari bagan karena itu dapat kembali kosong untuk
  surat yang disetujui melalui layar.
- **Keluar Bulanan** menggunakan tanggal "rencana keluar pada" setiap surat,
  yaitu hari surat diajukan, bukan hari kerja terakhir yang sebenarnya (lihat
  bagian berikutnya).
