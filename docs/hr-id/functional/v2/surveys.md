# **Survei (Surveys)**

Modul Surveys memungkinkan HR menanyakan pertanyaan kepada karyawan dan melihat jawabannya digambarkan dalam grafik. Anda membangun kuesioner, memilih siapa yang menerimanya, membukanya, dan setiap orang dalam audiens menerima **tautan pribadi** yang berfungsi tanpa masuk. Jawaban disimpan saat orang mengetik, dan dapat bersifat anonim sementara HR tetap melihat siapa yang telah menjawab. Buka dari **Surveys** di sidebar.

::: info Tentang halaman-halaman ini
Ditulis untuk MAX HRMS 2.4.0. Tangkapan layar berasal dari perusahaan demo, "Lakeside Works Inc.", di mana kami membangun survei Open, Draft, dan Closed, mengumpulkan jawaban dari beberapa karyawan, dan memuat tiga kuesioner standar. Hampir setiap layar diperiksa pada aplikasi yang berjalan dan terhadap kode produk. Tombol aksi massal **Select (n)** pada daftar Surveys dibaca dari kode produk dan tidak dijalankan, dan teksnya menyebutkan hal itu. Tangkapan layar adalah tangkapan satu halaman penuh tanpa penanda bernomor.
:::

## **Apa yang baru di 2.4.0**

- **Surveys adalah modul tersendiri** di sidebar, dengan tiga submenu: **Dashboard**, **Surveys**, dan **Library**. Ia bukan fitur survei di dalam Recruitment.
- **Tautan pribadi.** Setiap orang dalam audiens mendapat tautan yang berfungsi tanpa masuk.
- **Survei anonim.** Jawaban dapat disimpan tanpa karyawan, sementara HR tetap melihat siapa yang telah menjawab.
- **Sepuluh jenis pertanyaan**, hasil digambarkan per pertanyaan, dan ekspor CSV.
- **Library** kuesioner yang dapat digunakan ulang, dengan tiga standar: eNPS, engagement pulse, dan check-in karyawan baru.

## **Bagaimana modul ini tersusun**

**Surveys** muncul di sidebar antara **Offboarding** dan **Performance**. Menu ditampilkan kepada siapa pun dengan izin pada modul, dan kepada setiap karyawan yang dinamai sebagai manajer setidaknya satu survei.

| Submenu | Apa yang dibukanya |
|---|---|
| **Dashboard** | Survey Dashboard |
| **Surveys** | Daftar setiap survei, dan halaman survei masing-masing |
| **Library** | Kuesioner yang dapat digunakan ulang |

::: info Bukan survei Recruitment
Surveys terpisah dari formulir survei yang dijawab pelamar di dalam modul Recruitment. Untuk itu, lihat [Recruitment](/hr-id/functional/v2/recruitment).
:::

## **Halaman dalam bab ini**

| Halaman | Lokasi | Untuk apa |
|---|---|---|
| [Survey Dashboard](/hr-id/functional/v2/surveys/dashboard) | **Surveys → Dashboard** | Angka dan grafik survei seluruh perusahaan |
| [Surveys](/hr-id/functional/v2/surveys/all-surveys) | **Surveys → Surveys** | Daftar setiap survei, dan membuat yang baru |
| [A Survey's Page](/hr-id/functional/v2/surveys/survey-page) | **Surveys → Surveys → survei** | Pertanyaan, audiens, dan hasil satu survei |
| [Opening, Reminding and Closing](/hr-id/functional/v2/surveys/open-remind-close) | **Halaman survei → Open and send, Remind, Close, Reopen** | Mengirim survei, mengingatkan orang, dan menghentikan jawaban |
| [How an Employee Answers](/hr-id/functional/v2/surveys/answering) | **Tautan pribadi, tanpa login** | Apa yang dilihat karyawan, autosave, dan cara kerja anonimitas |
| [Library](/hr-id/functional/v2/surveys/library) | **Surveys → Library** | Kuesioner yang dapat digunakan ulang dan tiga standar |

## **Perlu diketahui**

Perilaku-perilaku ini adalah seperti produk bekerja hari ini.

- **Tidak ada yang menutup survei dengan sendirinya.** Setelah **Closes at** statusnya masih terbaca **Open**, tautan pribadi menyebutkan "This survey is not open right now", dan **Remind** ditolak sampai manajer mengklik **Close**.
- **Undangan dikirim saat Anda mengklik Open and send**, bahkan jika **Opens at** di masa depan.
- **Sent dicap bahkan ketika tidak ada yang terkirim.** Karyawan tanpa akun pengguna tidak menerima notifikasi MAX HRMS, yang tanpa alamat email tidak menerima email, dan tanpa server mail hanya notifikasi yang dikirim. Undangan tetap tampil sebagai terkirim.
- **Tautan pribadi adalah kredensial.** Siapa pun yang memilikinya dapat menjawab sebagai karyawan itu, dan tidak ada tombol untuk mengirim ulang atau mencabutnya.
- **Untuk mengundang orang yang bergabung ke audiens nanti**, tutup survei dan buka kembali. **Remind** hanya menjangkau orang yang sudah memiliki undangan, sehingga petunjuk pada tab Audience survei draf menyesatkan.
- **Manajer tidak diberi tahu** bahwa mereka dinamai. Manajer tanpa izin modul mencapai survei hanya melalui tautannya.
- **Mengaktifkan Anonymous pada survei terbuka tidak diblokir.** Respons yang sudah dikirim secara anonim tetap tidak terhubung, sehingga CSV kemudian menunjukkan sel Employee dan Department kosong untuk mereka.

## **Izin, secara singkat**

- **Menu Surveys**: izin apa pun pada modul, atau menjadi manajer setidaknya satu survei.
- **Dashboard, daftar Surveys, Library**: `surveys.view_survey`.
- **Membuat survei**: `add_survey`. **Mengeditnya**: `change_survey`. **Menghapusnya**: `delete_survey`.
- **Membuka halaman survei**: `view_survey`, atau menjadi salah satu manajernya.
- **Menambah, mengedit, mengurutkan, dan menghapus pertanyaan; Open, Remind, Close, Reopen**: `change_survey`, atau menjadi salah satu manajer survei.
- **Melihat tab Results dan ekspor**: `view_surveyresponse`, atau menjadi salah satu manajer survei.
- **Menyimpan survei ke library, memuat kuesioner standar**: `add_questionnaire`. **Mengedit kuesioner**: `change_questionnaire`. **Menghapusnya**: `delete_questionnaire`.
- **Menjawab** tidak memerlukan izin dan tanpa login, hanya tautan pribadi.

Manajer yang tidak memiliki izin modul dapat menjalankan surveinya sendiri (melihat hasil, mengingatkan, mengubah pertanyaan, membuka dan menutupnya), tetapi tidak dapat melihat daftar Surveys atau Library, dan mencapai halaman survei melalui tautannya.

Izin diberikan pada pengaturan Roles / Permissions, di mana aplikasi ini tercantum sebagai **Surveys**.
