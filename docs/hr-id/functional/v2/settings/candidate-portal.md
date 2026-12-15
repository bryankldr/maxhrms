# **Candidate Portal**

Halaman **Candidate Portal** mengendalikan apakah orang yang melamar dapat masuk ke portal untuk mengikuti proses lamaran mereka. Entri menu-nya berada di bawah **Settings → Recruitment**.

Buka **Settings → Recruitment → Candidate Portal** (`/recruitment/self-tracking-feature/`). Judul halaman itu sendiri adalah *Candidate Self Tracking*. Halaman ini mengendalikan apakah orang yang melamar dapat masuk ke portal untuk mengikuti proses lamaran mereka. Anda memerlukan izin *view recruitment* untuk membukanya dan izin *add recruitment general setting* untuk mengubahnya (dibaca dari kode produk). Ravi, Sofia, dan Tom akan diarahkan ke dashboard mereka.

![Pengaturan Candidate Portal dengan dua sakelar dan masa percobaan](media/settings-candidate-portal.png)

1. Grup Recruitment
2. Application Tracking
3. Rating Visiblity
4. Probation Period

- **Application Tracking** dimaksudkan agar kandidat dapat melacak progresnya. Halaman ini menyatakan kandidat dapat "track their application progress, view interview schedules, upload requested documents and see their overall rating". Fitur ini aktif di perusahaan contoh. Berhati-hatilah jika menganggapnya sebagai sakelar utama. Dalam kode 2.4.0, aksi *View candidate self tracking* ditawarkan untuk setiap kandidat apa pun isi sakelar ini, dan baik login kandidat maupun halaman portal tidak memperiksanya, sehingga mematikannya tidak menghentikan kandidat yang sudah memiliki kata sandi untuk masuk (dibaca dari kode produk; kami tidak menguji login kandidat). Mengarsipkan kandidat atau menutup rekrutmenlah yang menghapus akses portal.
- **Rating Visiblity** (labelnya memang dieja begitu) menampilkan rating keseluruhan kandidat di halaman portal. Aktif di contoh.
- **Default Probation Period (Days)** bernilai 90 di contoh. Nilai ini mengisi otomatis tanggal *Probation End* setiap kandidat dari tanggal bergabungnya, sehingga kandidat yang bergabung pada 1 Maret 2027 mendapat 30 Mei 2027. Setelah Anda menekan **Save**, MAX HRMS menghitung ulang tanggal akhir masa percobaan untuk setiap kandidat dalam cakupan yang memiliki tanggal bergabung, bukan hanya untuk rekrutan mendatang (dibaca dari kode produk).

Kedua sakelar tersimpan seketika saat Anda mengkliknya. Kami tidak mengklik sakelar mana pun atau menekan Save pada halaman ini. Tombol Save pada workspace tidak ada dalam sumber 2.4.0 yang kami baca, yang justru menyimpan saat Anda meninggalkan bidang, jadi periksalah perilakunya pada salinan Anda sendiri.

Semua data disimpan per perusahaan. Dengan perusahaan yang dipilih di company switcher, banner menyatakan "Company-specific settings"; dengan **All companies**, halaman ini mengubah pengaturan yang berlaku untuk semua perusahaan (dibaca dari kode produk).
