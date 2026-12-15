# **Buku Besar Cuti dan Reset**

**Buku Besar Cuti** menjelaskan saldo: dari mana setiap hari berasal, ke mana hari itu pergi, dan apa yang akan datang. Halaman ini juga mencakup cara saldo direset.

Buku besar menjawab "mengapa orang ini memiliki 5 hari?". Klik ikon **Leave Ledger** di akhir baris saldo. Panel terbuka di samping daftar.

![Panel Buku Besar Cuti dengan saldo saat ini, acara mendatang, dan daftar perubahan lampau](media/balances-ledger.png)

1. Saldo saat ini, akumulasi, dan Reset Berikutnya
2. Mendatang
3. Baris buku besar

Bagian atas menampilkan **Current balance** (tersedia ditambah akumulasi) dan **Carryforward**. Kotak **Next Reset** berada di bawahnya. Kotak memberi tanggal, seberapa lama lagi (*Today*, *In N days*, atau *Overdue*), dan saldo setelahnya. **Upcoming** adalah perkiraan apa yang akan terjadi pada saldo dan belum terjadi. Menampilkan **Leave Reset** beserta perubahannya, di sini *+24* pada 31 Desember 2026, dan, untuk jenis cuti yang akumulasinya kedaluwarsa, **Carry Forward Expiry** dengan berapa hari yang akan hangus, atau *Nothing to expire*. Tidak ada satupun di dalamnya yang diterapkan.

Di bawah itu, setiap perubahan adalah satu baris, terbaru dulu. Setiap baris menunjukkan apa yang terjadi, tanggalnya, hari yang ditambahkan hijau atau diambil merah, dan saldo setelahnya.

| Baris | Artinya |
|---|---|
| **Initial assignment** | Jenis cuti ditugaskan dan saldo dimulai dengan jatahnya. |
| **Initial carryforward** | Saldo dimulai dengan hari akumulasi, misalnya diimpor dari sistem lain. |
| **Leave taken (dates)** | Cuti yang disetujui mengambil hari. Tag seperti *Incl. 5 from carryforward* menunjukkan berapa banyak yang berasal dari hari akumulasi. |
| **Leave Reset** | Reset dijalankan. Baris menunjukkan jatah sebelum dan sesudah, serta berapa hari yang diakumulasikan. |
| **Carryforward Expired** | Hari akumulasi kedaluwarsa. Baris menyebutkan jumlahnya. Kedaluwarsa juga mengembalikan Available Days ke Total Days jenis cuti. |
| **Leave Refunded** | Cuti yang telah dibebankan ke siklus mendatang ditolak atau dibatalkan dan hari-harinya dikembalikan. |
| **Balance updated** | Hari berubah karena alasan lain: edit, pembaruan massal, permohonan alokasi atau kompensasi yang disetujui, atau cuti yang ditolak mengembalikan hari. |

Reset dan kedaluwarsa membawa tag untuk siapa yang menerapkannya: **Scheduled** untuk pekerjaan latar belakang, atau **Manual** dengan nama orang yang menjalankannya. Baris bertag **Provided** dibawa lebih awal ketika cuti [prediktif](/hr-id/functional/v2/leave/forecasted-leave) disetujui. Baris ini bertanggal sesuai reset yang diwakilinya, bukan tanggal persetujuan.

![Buku besar saldo yang memiliki cuti prediktif yang disetujui, dengan baris provided](media/balances-ledger-forecast.png)

1. Saldo dengan catatannya "After 10 Days Provided Ahead"
2. Cuti yang diambil dengan tag akumulasinya
3. Reset cuti yang disediakan lebih awal

Ketika persetujuan yang membawa saldo lebih awal kemudian dibatalkan, dan tidak ada perubahan lain pada saldo, saldo kembali persis seperti semula. Baris provided tersebut, baris cuti, dan pembatalan saling meniadakan, dan tidak ada yang dicantumkan. Jika saldo telah berubah sejak itu, hari-hari hanya ditambahkan kembali dan baris **Leave Refunded** mencatatnya.

Buku besar dibangun dari riwayat saldo itu sendiri plus setiap cuti yang disetujui. Membacanya tidak pernah mengubah saldo. Jika angkanya tidak menjumlah menjadi saldo langsung, data diubah di luar layar normal, misalnya cuti yang diimpor tanpa mengambil hari. Cuti semacam itu mendapatkan barisnya sendiri agar tidak tersembunyi.

## **Bagaimana saldo direset**

**Sesuai jadwal.** Untuk setiap jenis cuti dengan **Reset Leave Balance** aktif, pekerjaan latar belakang berjalan setiap empat jam. Untuk setiap saldo yang tanggal resetnya telah tiba, pekerjaan memindahkan hari yang tidak terpakai ke akumulasi hingga maksimum, mengatur Available Days ke Total Days, menghitung tanggal reset berikutnya, dan menulis baris **Leave Reset** bertag *Scheduled*. Untuk *Carry Forward with Expire*, pekerjaan yang sama memeriksa tanggal kedaluwarsa setiap saldo. Ketika tanggal itu berlalu, hari akumulasi turun ke nol dan tanggal kedaluwarsa berikutnya diatur oleh metode kedaluwarsa jenis cuti. Saldo tidak pernah kedaluwarsa dua kali untuk tanggal yang sama.

**Ketika reset terlewat.** Jika pekerjaan tidak dapat berjalan, misalnya karena server mati, saldo menjadi **terlambat** (overdue). Anda melihatnya di tiga tempat.

![Buku besar saldo yang terlambat dengan tombol Jalankan reset dan lencana Overdue](media/balances-ledger-overdue.png)

1. Jalankan reset
2. Next Reset ditandai Overdue
3. Upcoming dengan lencana Overduenya

- Titik merah pada ikon **Leave Ledger** saldo dalam daftar.
- Lencana **Overdue** dan tombol **Run reset** di dalam buku besar.
- Ikon **Run missed resets** aktif pada baris jenis cuti.

Jika dibiarkan, penjadwal menerapkan reset yang terlambat saat berjalan berikutnya, sehingga tombol-tombol ini untuk mengejar lebih awal.

**Jalankan reset yang terlewat untuk satu orang.** Dalam buku besar, klik **Run reset** dan konfirmasi *Run the missed reset for this leave balance now?*. Reset dan kedaluwarsa yang terlambat diterapkan dan panel diperbarui. Jika tidak ada yang jatuh tempo saat itu, Anda melihat *No reset is due for this leave balance*. Ini memerlukan izin untuk mengubah saldo cuti.

**Jalankan reset yang terlewat untuk seluruh jenis cuti.** Lihat [Jalankan reset yang terlewat](/hr-id/functional/v2/leave/configuration#run-missed-resets).

Reset yang dijalankan manual melakukan persis apa yang akan dilakukan penjadwal, dengan reset berikutnya dihitung dari hari ini. Tercatat sebagai **Manual**.

![Buku besar dengan reset manual bertag nama orang yang menjalankannya](media/balances-ledger-manual.png)

1. Edit saldo
2. Reset yang dijalankan manual dengan tag Manualnya
3. Penugasan awal

## **Lihat juga**

- [Siapkan jenis cuti dan akumulasi](/hr-id/functional/v2/leave/guides/set-up-leave-types-and-carry-forward)
- [Konfigurasi](/hr-id/functional/v2/leave/configuration)
