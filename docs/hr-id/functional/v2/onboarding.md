# **Onboarding**

Modul Onboarding mengambil alih setelah kandidat **shortlisted** dalam Recruitment. Ia melacak semuanya antara tawaran dan orang tersebut menjadi karyawan yang telah diatur: checklist tugas yang dikelompokkan ke dalam tahap, surat tawaran, tanggal bergabung, dan tanggal masa percobaan, serta portal mandiri singkat tempat karyawan baru memasukkan detailnya sendiri. Buka dari **Onboarding** di sidebar.

::: info Tentang halaman-halaman ini
Ditulis untuk MAX HRMS 2.4.0. Kami menjalankan seluruh alur sebelumnya pada salinan uji lokal: kandidat yang di-shortlist dikirim tautan portal, diberi tahap dan tugas, dan kandidat kedua melewati portal lalu menjadi karyawan. Selain enam halaman portal, tangkapan layar berasal dari perusahaan demo, "Lakeside Works Inc.", dengan 35 karyawan, bukan dari salinan uji 173 karyawan. Halaman portal hanya terbuka dari tautan sekali pakai yang tidak ditampilkan layar mana pun (kami memeriksa lagi pada 2 Desember 2026 pada baris kandidat, pipeline, dan tab Mail Log), dan kami tidak mengirim tautan apa pun dari workspace demo. Jadi keenam tangkapan layar tersebut berasal dari salinan uji lokal, di mana perusahaan tampil sebagai "Your Company" dan kandidatnya Sneha Das. Jika sesuatu dibaca dari kode produk tetapi tidak dijalankan, teksnya menyebutkan hal itu.
:::

## **Apa yang baru di 2.4.0**

Jika Anda menggunakan versi lama, berikut perubahan yang akan Anda perhatikan lebih dulu.

- **"Hired" kini menjadi "Shortlisted".** Halaman Candidates berjudul **Shortlisted Candidates** dan mencantumkan orang yang tahap rekrutmenya Shortlisted.
- **Dua cara untuk memulai** (lihat [Start onboarding](/hr-id/functional/v2/onboarding/candidates)): kirim tautan portal via email, atau mulai onboarding tanpa mengirim apa pun.
- **Dashboard baru** dengan empat kartu KPI, grafik surat tawaran, panel tugas, dan dua grafik.
- **Pipeline memiliki tampilan daftar dan tampilan kartu**, dan Anda memilih di antara keduanya. Tampilan kartu adalah seret-dan-lepas.
- **Alokasi hanya satu klik jauhnya.** Baris pada pipeline kini memiliki ikon *Allocations* (panduan lama menyebut tidak ada tombol).
- **Tab Onboarding** muncul pada profil kandidat dan profil karyawan (2.3.1).
- **Bagian reject lama dihapus** dari kandidat onboarding (2.3.1). Penolakan ditangani di Recruitment.

## **Bagaimana modul ini tersusun**

Buka **Onboarding** di sidebar. Ada tiga submenu:

| Submenu | Untuk apa | Siapa yang melihatnya |
|---|---|---|
| Dashboard | Grafik kemajuan | Siapa pun yang melihat menu Onboarding |
| Candidates | Daftar Shortlisted Candidates | Orang dengan izin *view onboarding candidate* |
| Onboarding Tasks | Pipeline tahap dan tugas | Orang dengan izin *view onboarding stage*, dan siapa pun yang mengelola tahap atau tugas |

Menu itu sendiri muncul untuk pengelola tugas dan siapa pun dengan izin rekrutmen atau onboarding.

Beberapa istilah dipakai di seluruh modul:

- **Stage** adalah langkah dalam pipeline onboarding suatu lowongan, misalnya Documents atau IT Setup.
- **Task** adalah tugas untuk kandidat di dalam tahap, misalnya "Submit ID proof".
- **Stage manager** dan **task manager** adalah karyawan yang bertanggung jawab atas tahap atau tugas.
- **Final stage** adalah tahap terakhir. Mencapai tahap itu menandai onboarding orang tersebut selesai.
- **Portal** adalah kumpulan halaman yang dibuka kandidat dari tautan email mereka.

## **Halaman dalam bab ini**

| Halaman | Lokasi | Untuk apa |
|---|---|---|
| [Onboarding Dashboard](/hr-id/functional/v2/onboarding/dashboard) | **Onboarding → Dashboard** | Kartu kemajuan, status surat tawaran, dan grafik |
| [Shortlisted Candidates](/hr-id/functional/v2/onboarding/candidates) | **Onboarding → Candidates** | Kandidat terpilih, surat tawaran, dan memulai onboarding |
| [Onboarding Tasks](/hr-id/functional/v2/onboarding/tasks) | **Onboarding → Onboarding Tasks** | Pipeline tahap dan tugas, serta tab Onboarding pada profil |
| [Candidate Portal](/hr-id/functional/v2/onboarding/candidate-portal) | **Tautan dalam email undangan** | Wizard empat langkah tempat karyawan baru memasukkan detailnya, dan apa yang dibuatnya |
| [Frequently Asked Questions](/hr-id/functional/v2/onboarding/faq) | | Jawaban singkat untuk pertanyaan umum tentang onboarding |

## **Siapa dapat melakukan apa**

| Aksi | Kebutuhan |
|---|---|
| Melihat menu Onboarding | Pengelola tugas, atau izin rekrutmen atau onboarding apa pun |
| Melihat Shortlisted Candidates | *View onboarding candidate* |
| Melihat pipeline | *View onboarding stage*, atau mengelola tahap atau tugas |
| Menambah atau menghapus tahap dan tugas | Izin *add* atau *delete* yang sesuai, atau mengelola tahap atau lowongan tersebut |
| Mengubah status tugas | Manajer tahap dan tugas, dan pemegang izin change (dibaca dari kode produk) |
| Mengirim tautan portal | *Change candidate*, atau menjadi manajer tahap atau rekrutmen |

Halaman portal tidak memerlukan izin. Mereka hanya dilindungi oleh token rahasia dalam tautan.
