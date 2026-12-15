# **Rekrutmen**

Modul Recruitment membawa kebutuhan perekrutan dari lowongan pekerjaan hingga kandidat terpilih. Anda mempublikasikan lowongan, mengumpulkan lamaran pada halaman karier publik, memindahkan kandidat melalui tahap, menjadwalkan wawancara, dan akhirnya baik memilih orang untuk onboarding atau mengubahnya menjadi karyawan. Buka dari **Recruitment** di sidebar.

::: info Tentang halaman-halaman ini
Ditulis untuk MAX HRMS 2.4.0. Tangkapan layar berasal dari perusahaan demo, "Lakeside Works Inc.", dengan 35 karyawan, tiga lowongan pekerjaan terbuka, dan 47 kandidat aktif. Beberapa layar yang memerlukan email terkirim, lamaran tersimpan, atau pengaturan yang diubah berasal dari salinan uji sebelumnya, dan keterangan gambarnya menyebutkan hal itu. Jika sesuatu dibaca dari kode produk dan tidak dijalankan, teksnya menyebutkan hal tersebut.
:::

## **Apa yang baru di 2.4.0**

Jika Anda menggunakan versi lama, berikut perubahan yang akan Anda perhatikan lebih dulu.

- **Vacancy kini diatur per jabatan.** Lowongan pekerjaan dapat mencakup beberapa jabatan, masing-masing dengan jumlah tempatnya sendiri, dan jabatan dapat memiliki **headcount** yang tidak akan dilampaui MAX HRMS.
- **Indikator tempat terisi** berada di samping setiap lowongan pada pipeline, dengan pop-up yang menampilkan angka untuk setiap jabatan.
- **Wizard lowongan memiliki tiga langkah:** Recruitment, Vacancy, dan Pipeline. Pipeline dibangun (dan kemudian diedit) di dalam wizard, sehingga tab Stages lama di Configuration dan aksi *Manage Stage Order* dihapus.
- **Tipe tahap diganti nama.** *Hired* kini menjadi **Shortlisted** dan *Cancelled* kini menjadi **Rejected**.
- **Menolak kandidat memindahkannya** ke tahap Rejected secara otomatis.
- **Portal kandidat menggunakan kata sandi.** Kandidat menerima kata sandi melalui email dan masuk dengan email serta kata sandi itu. Ia tidak lagi hanya email.
- **Formulir lamaran menanyakan "How did you hear about us?"** dan dashboard melaporkan jawabannya.
- **Pertanyaan survei berada dalam template.** Pertanyaan tidak lagi langsung menempel pada lowongan pekerjaan; Anda menempelkan template survei sebagai gantinya.
- **Periode masa percobaan default** (90 hari) dapat diatur sekali dan digunakan untuk mengisi tanggal akhir masa percobaan setiap kandidat.

## **Bagaimana modul ini tersusun**

Buka **Recruitment** di sidebar. Submenu-nya adalah:

| Submenu | Untuk apa | Siapa yang melihatnya |
|---|---|---|
| Dashboard | Angka dan grafik perekrutan | Manajer rekrutmen, manajer tahap, atau siapa pun dengan izin rekrutmen |
| Recruitment Pipeline | Memindahkan kandidat antar tahap, satu tab per lowongan | Manajer, atau izin *view recruitment* |
| Open Recruitments | Halaman karier publik | Izin *view recruitment* |
| Candidates | Setiap kandidat dalam satu daftar, dengan profilnya | Izin *view candidate* |
| Interviews | Wawancara yang dijadwalkan | Izin *view interview*, atau siapa pun yang menjadi pewawancara pada setidaknya satu wawancara |
| Job Openings | Membuat dan mengelola lowongan | Izin *view recruitment* |
| Recruitment Survey | Template dan pertanyaan survei | Manajer rekrutmen, atau izin *view survey* |
| Talent Pool | Kandidat yang disimpan untuk nanti | Manajer, atau izin *view talent pool* |
| Configuration | Alasan penolakan dan keterampilan | Siapa pun dengan izin rejection reason, rekrutmen, atau tampilan tahap |

Beberapa istilah dipakai di seluruh modul:

- **Recruitment** (atau **job opening**) adalah satu proses perekrutan, misalnya "Backend Engineers - Q4 2026".
- **Stage** adalah kolom pada pipeline, misalnya Applied atau Interview.
- **Recruitment manager** adalah karyawan yang dipilih pada lowongan. **Stage manager** adalah karyawan yang dipilih pada tahap. Keduanya dapat bekerja pada lowongan mereka sendiri tanpa memerlukan izin luas.

## **Halaman dalam bab ini**

| Halaman | Lokasi | Untuk apa |
|---|---|---|
| [Recruitment Dashboard](/hr-id/functional/v2/recruitment/dashboard) | **Recruitment → Dashboard** | Angka dan grafik perekrutan |
| [Recruitment Pipeline](/hr-id/functional/v2/recruitment/pipeline) | **Recruitment → Recruitment Pipeline** | Kandidat per tahap, per rekrutmen |
| [Job Openings](/hr-id/functional/v2/recruitment/job-openings) | **Recruitment → Job Openings** | Membuat dan mengelola rekrutmen |
| [Open Recruitments](/hr-id/functional/v2/recruitment/open-recruitments) | **Recruitment → Open Recruitments** | Halaman karier dan formulir lamaran |
| [Candidates](/hr-id/functional/v2/recruitment/candidates) | **Recruitment → Candidates** | Semua yang melamar, dan profil setiap kandidat |
| [Interviews](/hr-id/functional/v2/recruitment/interviews) | **Recruitment → Interviews** | Menjadwalkan wawancara |
| [Recruitment Survey](/hr-id/functional/v2/recruitment/survey) | **Recruitment → Recruitment Survey** | Template pertanyaan untuk pelamar |
| [Talent Pool](/hr-id/functional/v2/recruitment/talent-pool) | **Recruitment → Talent Pool** | Kandidat yang disimpan untuk nanti |
| [Candidate Portal](/hr-id/functional/v2/recruitment/candidate-portal) | **Settings → Recruitment → Candidate Portal** | Memungkinkan kandidat mengikuti lamaran mereka |
| [Recruitment Configuration](/hr-id/functional/v2/recruitment/configuration) | **Recruitment → Configuration** | Alasan penolakan, keterampilan, dan pengaturan rekrutmen |
| [Frequently Asked Questions](/hr-id/functional/v2/recruitment/faq) | | Jawaban singkat untuk pertanyaan umum tentang rekrutmen |

## **Setelah kandidat di-shortlist**

Memindahkan kandidat ke tahap **Shortlisted** menandai mereka sebagai terpilih. Tidak ada tombol hire terpisah.

- Pita pada profil mereka berbunyi **Shortlisted**, dan mereka dihitung menuju vacancy.
- Atur tanggal bergabung mereka untuk mengisi tanggal akhir masa percobaan.
- Status surat tawaran (Not Sent, Sent, Accepted, Rejected, Joined) memberi makan Acceptance Rate dashboard.
- Dari sini modul **Onboarding** mengambil alih, dengan portal, tugas, dan surat tawarannya. Lihat [Onboarding](/hr-id/functional/v2/onboarding).

Jalur lainnya adalah **Convert To Employee**, yang langsung membuat catatan karyawan dan melewatkan onboarding.

## **Hal yang terjadi otomatis**

- **Auto-close:** pekerjaan terjadwal berjalan setiap jam dan menutup lowongan yang tanggal akhirnya hari ini, serta mengeluarkannya dari halaman karier. Ia memerlukan proses scheduler MAX HRMS berjalan. Setelah tanggal akhir, periksa bahwa lowongan telah ditutup dan gunakan **Close** jika belum.
- **Flag converted:** setiap lima menit MAX HRMS menandai kandidat sebagai converted jika pengguna dengan email yang sama sudah ada.
- **Notifikasi:** pewawancara diberi tahu ketika dijadwalkan; manajer tahap diberi tahu ketika mereka ditambahkan ke tahap atau ketika kandidat diseret ke tahap mereka; staf diberi tahu ketika kandidat menambah catatan pada portal.
- **Automations:** aplikasi Automations umum dapat mengirim email atau notifikasi ketika kandidat dibuat, diubah, atau dihapus. Manajer tahap dan manajer rekrutmen tersedia sebagai penerima.

## **Siapa dapat melakukan apa**

Sebagian besar aksi diizinkan baik oleh izin maupun dengan menjadi manajer yang tepat.

| Aksi | Kebutuhan |
|---|---|
| Melihat lowongan, membuat dengan wizard | *View recruitment* (dan *add recruitment* dari tombol Create pada pipeline) |
| Mengedit, menutup, membuka kembali lowongan | *Change recruitment*, atau menjadi manajer rekrutmen padanya |
| Mengarsipkan atau menghapus lowongan | *Delete recruitment* |
| Menambah atau mengedit tahap | *Add stage* atau *change stage*, atau menjadi manajer |
| Menghapus tahap | *Delete stage* |
| Memindahkan kandidat, mengirim email, mengonversi, mengirim undangan | *Change candidate*, atau menjadi manajer tahap atau rekrutmen |
| Menambah kandidat, menggunakan Resume Shortlisting | *Add candidate*, atau menjadi manajer |
| Menolak kandidat | *Add rejected candidate*, atau menjadi manajer tahap |
| Mengarsipkan atau menghapus kandidat | *Delete candidate* |
| Melihat tab history kandidat | *View history* |
| Menjadwalkan, mengedit, atau menghapus wawancara | *Add*, *change*, atau *delete interview schedule*. Pewawancara dapat mengedit miliknya sendiri. |
| Talent pool | *View*, *add*, *change*, dan *delete* skill zone dan skill zone candidate |
| Survei | *View*, *add*, *change*, dan *delete* recruitment survey dan survey template |
| Pengaturan portal kandidat | *Add recruitment general setting* |
| Mengekspor kandidat | *View candidate* dan akses ekspor |

Halaman karier, formulir lamaran, dan halaman survei tidak memerlukan login.
