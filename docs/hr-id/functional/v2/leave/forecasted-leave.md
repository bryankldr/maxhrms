# **Cuti Prediktif**

Cara MAX HRMS menentukan apakah permohonan sesuai dengan saldo, dan apa itu cuti prediktif (forecasted leave).

Cuti dinilai terhadap saldo yang akan dimiliki karyawan pada hari cuti **berakhir**. Ini memungkinkan seseorang memesan cuti setelah reset, misalnya mengajukan di bulan Desember untuk cuti yang berlangsung hingga Januari.

Untuk permohonan yang berakhir pada tanggal tertentu, MAX HRMS berhenti pada opsi pertama yang cocok:

1. **Saldo yang dimiliki saat ini.** Jika saldo hari ini (hari tersedia ditambah hari akumulasi) mencakup permohonan, hari-hari dipotong darinya, seberapa pun jauh tanggalnya.
2. **Saldo setelah reset.** Jika saldo hari ini terlalu kecil, MAX HRMS memeriksa setiap reset sebelum tanggal akhir, secara berurutan, termasuk kedaluwarsa akumulasi yang ada di sepanjang jalan. Reset pertama yang menyisakan saldo cukup adalah **siklus tempat cuti dibebankan**.
3. **Tidak ada yang cocok.** Permohonan ditolak dengan *Does not have sufficient leave balance for the requested dates.*

Permohonan yang hanya cocok setelah reset adalah **cuti prediktif**. Beberapa detail:

- Permohonan lain dari jenis cuti yang sama yang berakhir dalam siklus yang sama ditahan terhadap saldo, sehingga dua permohonan tidak dapat mengklaim hari yang sama.
- Cuti yang dimulai sebelum reset dan berakhir setelahnya dibebankan penuh ke siklus yang lebih kemudian.
- Jenis cuti tanpa batas selalu cocok.
- Pemeriksaan menggunakan hari yang benar-benar dibebankan, yaitu hari yang diajukan dikurangi hari libur atau hari libur mingguan yang dikecualikan jenis cuti.

Jendela prediksi (dibuka dari ikon info) menampilkan **garis kebijakan** seperti *Resets Yearly On 1 January · 24 Days Each Reset · Carry Forward Up To 5 Days (Expires)*, **linimasa** dengan baris untuk **Balance Now** dan satu untuk setiap reset dan kedaluwarsa akumulasi, permohonan lain di bawah **Already Booked**, dan totalnya. Verdictnya adalah salah satu dari:

- *Counted Against The Current Balance.*
- *Approving Brings The Balance Forward To The Cycle Starting On* tanggal, untuk cuti prediktif.
- **Short By** angka, dengan *Not Enough Balance Even After The Forecast, So This Request Cannot Be Saved.*

Ketika penyetuju menyetujui cuti prediktif, setiap reset dan kedaluwarsa antara sekarang dan siklus tersebut diterapkan lebih awal, satu per satu, seperti yang akan dilakukan penjadwal. Hari-hari kemudian dipotong dari saldo siklus tersebut, dan reset berikutnya bergeser ke yang setelahnya, sehingga penjadwal tidak menjalankan reset tersebut lagi. Permohonan mengingat siklusnya. [Buku besar](/hr-id/functional/v2/leave/leave-ledger) karyawan menampilkan ini sebagai baris **Provided**.

::: info Contoh
Emily memiliki sisa 1 hari Executive Leave. Jenis cuti direset setiap tahun menjadi 24 hari dan memungkinkan 5 hari akumulasi. Pada bulan Desember ia meminta 10 hari yang berakhir pada 8 Januari. Saldo hari ini tidak dapat mencakup 10 hari, tetapi setelah reset saldo menjadi 25 (24 hari baru ditambah 1 hari akumulasi), sehingga permohonan ini adalah cuti prediktif. Ketika disetujui, reset diterapkan lebih awal, 10 hari dipotong, dan saldo terbaca 15.
:::

Jika cuti prediktif kemudian ditolak atau dibatalkan, saldo kembali seperti semula sebelum persetujuan, reset termasuk, selama tidak ada hal lain yang menyentuhnya. Jika tidak, hari-hari hanya ditambahkan kembali.

## **Lihat juga**

- [Mengapa karyawan dapat meminta hari cuti lebih dari saldo?](/hr-id/functional/v2/leave/help/why-can-an-employee-request-more-leave-days-than-the-balance)
- [Buku Besar Cuti dan Reset](/hr-id/functional/v2/leave/leave-ledger)
