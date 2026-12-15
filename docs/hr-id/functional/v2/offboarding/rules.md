# **Aturan Offboarding**

**Aturan Offboarding** mengaktifkan permintaan pengunduran diri dan menetapkan masa pemberitahuan (notice period) bawaan.

![Halaman Aturan Offboarding dengan sakelar pengunduran diri dan masa pemberitahuan](media/offboarding-rules.png)

*Aturan yang membentuk pengunduran diri dan masa pemberitahuan.*

**Pengaturan → Offboarding → Aturan Offboarding** memiliki hingga dua kartu.
Halaman ini terlihat dengan `offboarding.change_offboardinggeneralsetting`,
atau, saat modul Payroll terpasang, `payroll.change_payrollgeneralsetting`. Banner di bagian atas
berbunyi "Pengaturan khusus perusahaan: Anda saat ini mengatur pengaturan ini
secara khusus untuk perusahaan (perusahaan)." Halaman dibuka dengan kalimat
"Konfigurasikan cara karyawan keluar dari organisasi."

- **Izinkan Permintaan Pengunduran Diri** (memerlukan `change_offboardinggeneralsetting` untuk
  melihatnya): sakelar langsung tersimpan saat Anda mengubahnya, untuk
  perusahaan yang dipilih. **Secara bawaan, sakelar ini nonaktif.** Saat aktif,
  setiap karyawan dapat membuka formulir pengunduran diri dan melihat tab
  profil, serta menu **Surat Pengunduran Diri** muncul untuk pengguna dengan
  `view_resignationletter`. Saat nonaktif, halaman-halaman tersebut ditolak
  dan bagan Status Pengunduran Diri pada dasbor disembunyikan, tetapi surat
  yang sudah ada tetap disimpan.
- **Masa Pemberitahuan Bawaan** (hanya saat modul Payroll terpasang):
  jumlah hari (0 atau lebih, 30 secara bawaan) yang disimpan dengan **Simpan
  Perubahan**. Pengaturan ini menentukan tanggal berakhir masa pemberitahuan
  yang terisi awal pada dialog persetujuan dan pada formulir Tambah Karyawan,
  serta kolom Akhir pada surat yang belum disetujui. Jika ada kontrak payroll
  yang aktif, masa pemberitahuan kontrak itu sendiri yang digunakan pada
  Proses Keluar.

Menyimpan memerlukan izin `add_*` meskipun kartunya ditampilkan untuk izin
`change_*`, sehingga pengguna yang hanya memegang izin perubahan melihat
kontrol tersebut tetapi penyimpanannya ditolak.
