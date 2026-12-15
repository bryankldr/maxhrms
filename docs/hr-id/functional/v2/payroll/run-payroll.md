# **Proses Penggajian (Run Payroll)**

**Run payroll** adalah wizard tiga langkah yang mengubah kehadiran periode menjadi batch slip gaji. Buka melalui **Penggajian → Payslips**, lalu **Generate**.

Buka **Penggajian → Payslips** dan klik **Generate**. Ini membuka wizard **Run payroll**.

![Langkah 1 run payroll dengan nama batch, tanggal periode, dan cakupan karyawan](media/payroll-run-step1.png)

1. Bidang-bidang periode
2. Pilihan semua orang atau karyawan tertentu
3. Review & Regularize

**Langkah 1: Select Employees.**

- **Batch Name** secara default bernama bulan. Tangkapan layar menunjukkan *December 2026*, setelah kami mengubah tanggal mulai.
- **Period Start** dan **Period End** mengikuti periode gaji perusahaan. Ubah tanggal mulai dan tanggal akhir akan bergerak bersamanya.
- Pilih **Everyone with an active contract** atau **Specific employees**.

Siapa pun yang tidak memiliki kontrak aktif, dan siapa pun yang sudah memiliki slip gaji untuk periode tersebut, tercantum sebagai *dikecualikan* pada langkah berikutnya alih-alih dihilangkan tanpa kabar. Ketika kami meninjau November 2026 di data demo, seluruh 35 karyawan sudah memiliki slip gaji, sehingga tinjauan menunjukkan *Nobody in this batch can be given a payslip* dan mencantumkan semua 35 di bawah *Not included*.

**Langkah 2: Review & Regularize.**

![Langkah tinjauan dengan penghitung dan tabel kehadiran](media/payroll-run-step2.png)

1. Tombol Generate
2. Langkah-langkahnya
3. Empat penghitung
4. Tabel kehadiran
5. Aksi pada baris

Langkah ini menampilkan kehadiran untuk periode tersebut sehingga masalah dapat diperbaiki sebelum siapa pun dibayar. Penghitungnya adalah:

- **Will be paid** adalah jumlah karyawan yang akan mendapat slip gaji.
- **Blocked** adalah orang yang memiliki masalah yang harus diperbaiki terlebih dahulu, misalnya konflik kehadiran.
- **Few paid days** adalah orang dengan kurang dari 10 hari dibayar. Ini peringatan, bukan pemblokiran.
- **Excluded** adalah orang yang tidak mungkin mendapat slip gaji.

Tabel mencantumkan Present, Paid leave, Unpaid leave, Absent, Week off, Holiday, Working days, Paid days, dan Overtime untuk setiap orang. Gunakan ikon pada baris untuk membuka kehadiran orang tersebut atau untuk merapikannya (regularise). Pada tangkapan layar (December 2026, ditinjau pada hari pertama bulan), seluruh 35 karyawan akan dibayar dan tidak ada yang diblokir, dikecualikan, atau ditandai *Few paid days*. Sebagian besar orang menunjukkan 10 hari dibayar (7 hari libur mingguan dan 3 hari libur, tanpa ada yang bekerja); Daniel Okafor memiliki 4 hari cuti dibayar dan 14 hari dibayar. Atur **Weekly Off Days** di bawah Settings terlebih dahulu, atau setiap akhir pekan dihitung sebagai absen.

::: info Setelah 2.4.0: dihitung per orang dari roster
(dibaca dari sumber per 2 Desember 2026; belum dijalankan). *Week off*, *Holiday*, dan *Working days* pada tabel ini sekarang dihitung untuk setiap orang, bukan sekali untuk seluruh perusahaan. Suatu hari dihitung sebagai week off bagi seseorang ketika roster menyatakannya demikian: hari libur yang diterbitkan dan diatur manual, hari libur mingguan dari Settings, atau shift yang tidak memiliki jadwal pada hari kerja tersebut. Libur hanya dihitung untuk seseorang jika berlaku untuk semua orang atau mencantumkan mereka. Jadi dua orang di perusahaan yang sama dapat memiliki hari kerja yang berbeda dalam bulan yang sama, misalnya ketika satu orang bekerja pada shift Sabtu. Perhitungan absen dan cuti tanpa gaji (cuti tanpa gaji yang melintasi akhir pekan hanya mengurangi hari kerja) mengikuti jawaban yang sama, dan sumbernya membawa pengujian ujung-ke-ujung baru yang memeriksa satu bulan slip gaji terhadap roster. **Satu hal belum per orang:** beberapa perhitungan gaji harian, seperti pembagi ketika gaji disebarkan ke hari kerja, masih menghitung hari kerja seluruh perusahaan tanpa roster orang tersebut (dibaca dari `payroll/methods/methods.py`). Entri roster draf (belum diterbitkan) diabaikan di mana-mana. Lihat [bab Karyawan](/hr-id/functional/v2/employee), bagian *Setelah 2.4.0: roster menentukan siapa bekerja kapan*. Saran untuk mengatur Weekly Off Days terlebih dahulu tetap berlaku bagi orang yang shiftnya memiliki jadwal pada akhir pekan.
:::

**Langkah 3: Generate.** Klik **Generate 35 Payslips** (angkanya mengikuti penghitung *Will be paid*). MAX HRMS membangun slip gaji secara paralel per potongan dan menampilkan dialog kemajuan. Proses untuk 200 orang memakan waktu beberapa menit pada salinan lokal sebelumnya. Kami tidak menekan Generate di data demo, karena itu akan membuat slip gaji yang sebenarnya. Hasilnya adalah batch baru.

## **Proses otomatis**

Anda dapat membiarkan MAX HRMS membuat slip gaji untuk Anda. Lihat [Periode gaji dan slip gaji otomatis](/hr-id/functional/v2/payroll/configuration#pay-periods-and-automatic-payslips).
