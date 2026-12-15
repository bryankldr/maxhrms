# **Umpan Balik 360**

**360 Feedback** meminta orang-orang terpilih untuk memberikan umpan balik tentang satu karyawan. Buka melalui **Performance → 360 Feedback**.

Buka **Performance → 360 Feedback**. **Siklus umpan balik (feedback cycle)** meminta orang-orang terpilih untuk memberikan umpan balik tentang satu karyawan.

## **Tab-nya**

![Tab Feedbacks to Review dengan chip status dan daftar siklus](media/feedback-to-review-tab.png)

1. Empat tab
2. Chip status
3. Tabelnya
4. Tombol cari, filter, actions, dan create

- **Self Feedback** mencantumkan siklus di mana Anda adalah orang yang ditinjau.
- **Requested Feedback** mencantumkan siklus di mana Anda diminta memberikan umpan balik.
- **Feedbacks to Review** mencantumkan siklus tentang orang-orang yang melapor kepada Anda. Administrator melihat semuanya. Orang yang bukan manajer tidak mendapatkan tab ini.
- **Anonymous Feedback** adalah fitur terpisah (lihat di bawah).

Chip berwarna memfilter daftar berdasarkan status: At Risk, Not Started, Behind, Closed, dan On Track. Panel filter juga memiliki quick filter: Overdue, Due Today, Due This Week, dan Due This Month. Titik kecil di samping tanggal jatuh tempo menjadi merah ketika tanggalnya telah lewat.

## **Membuat siklus umpan balik**

![Formulir pembuatan umpan balik](media/feedback-create.png)

1. Title
2. Employee
3. Manager
4. Subordinates
5. Colleague
6. Period
7. Start and End Date
8. Question Template
9. Key Result
10. Cyclic Feedback
11. Save

Klik **Create** dan isi:

- **Employee** adalah orang yang ditinjau.
- **Manager**, **Subordinates**, dan **Colleague** adalah orang-orang yang akan memberikan umpan balik. Colleague dimaksudkan sebagai orang di departemen yang sama.
- **Period** adalah kemudahan. Memilihnya mengisi dua tanggal (dibaca dari kode produk). Tidak ada yang menautkan siklus ke periode setelahnya.
- **Question Template** adalah kumpulan pertanyaan yang dijawab reviewer.
- **Key Result** dapat mengaitkan siklus ke key result karyawan.
- **Cyclic Feedback** mengulang siklus. Aktifkan dan atur seberapa sering.

Membuat siklus umpan balik memerlukan izin *add feedback*, atau menjadi reporting manager seseorang.

## **Siklus berulang**

Ketika siklus bersifat **cyclic**, MAX HRMS menghitung tanggal mulai dan berakhir berikutnya dengan menambahkan periode pengulangan. Pekerjaan yang berjalan setiap hari pukul 8 pagi mencari siklus yang tanggal mulai berikutnya adalah hari ini. Kami menjalankan pekerjaan itu secara manual pada salinan pengujian lokal sebelumnya (bukan pada workspace demo). Pekerjaan tersebut:

- membuat siklus baru dengan judul "(old title) - cyclic (old start date)", status Not Started, dan tanggal-tanggal baru,
- menyalin manager dan question template,
- **tidak menyalin** colleague, subordinates, reviewer lain, atau key result, sehingga siklus baru dimulai tanpa siapa pun untuk menjawabnya,
- mematikan pengaturan pengulangan pada siklus lama dan membiarkannya aktif pada siklus baru.

Tambahkan reviewer ke setiap siklus baru sendiri. Halaman detail siklus berulang menampilkan **Cyclic feedback period** (misalnya 3 Months) dan **Next feedback on** (tanggal mulai dan berakhir berikutnya).

## **Menjawab umpan balik**

Reviewer membuka **Requested Feedback** dan mengklik ikon jawaban pada baris.

![Tab requested feedback untuk seorang reviewer](media/feedback-requested-tab.png)

1. Tab-nya
2. Tabelnya
3. Ikon jawaban dan lihat

![Halaman Feedback Answer dengan jawaban teks, lima bintang, pertanyaan ya-atau-tidak, dan skala Likert, sudah diisi tetapi belum dikirim](media/feedback-answer-form.png)

1. Judul dan siklusnya
2. Jawaban teks
3. Penilaian bintang
4. Pertanyaan ya-atau-tidak
5. Skala Likert
6. Submit Feedback

Pertanyaan-pertanyaan berasal dari question template siklus. Sebuah pertanyaan dapat meminta **teks**, **penilaian bintang** dari satu sampai lima, **ya atau tidak**, pilihan dari daftar, atau skala **Likert** (Strongly Disagree sampai Strongly Agree). Halaman di atas menampilkan empat di antaranya; kami mengisinya untuk tangkapan layar dan tidak mengirimnya. Jenis pilihan-dari-daftar tidak ada pada template demo kami, sehingga jenis itu dibaca dari kode produk. Tekan **Submit Feedback** untuk mengirim jawaban. Jawaban pertama mengubah siklus dari Not Started menjadi **On Track** (dibaca dari kode produk).

Pada salinan pengujian lokal sebelumnya, dalam browser otomatis kami, tombol **Submit Feedback** tidak mengirim formulir. Kami mengirim data formulir yang sama lewat skrip, dan jawaban kedua reviewer tersimpan dengan benar. Kami tidak menemukan alasannya, sehingga kami tidak dapat mengatakan apakah browser sungguhan terpengaruh.

## **Halaman detail**

![Halaman detail umpan balik yang mencantumkan reviewer dan apakah masing-masing sudah menjawab](media/feedback-detail.png)

1. Status dan aksi
2. Pemilik dan tanggal
3. Karyawan yang sudah menjawab
4. Tab-nya
5. Reviewer-nya
6. Kolom status

Klik sebuah siklus untuk membukanya. Gambar di bagian atas menunjukkan siapa yang sudah menjawab dan siapa yang belum. Reviewer dikelompokkan sebagai Employee, Manager, Subordinates, Colleague, dan Other Employees (hanya grup yang memiliki orang yang ditampilkan), masing-masing ditandai **Completed** atau **Not-completed**, dengan tombol **Answer View**. Manajer dapat mengubah status siklus dengan menu.

![Tab Feedback Overview dengan satu pertanyaan dibuka untuk menampilkan semua jawaban](media/feedback-overview.png)

1. Tab-nya
2. Pertanyaan yang dibuka
3. Tanda buka dan tutup

**Feedback Overview** mencantumkan setiap pertanyaan. Buka salah satunya untuk melihat jawaban setiap reviewer berdampingan.

## **Umpan balik anonim**

![Tab Anonymous Feedback](media/feedback-anonymous-tab.png)

1. Tab-nya
2. Pencarian dan tombol
3. Tabelnya
4. Aksi pada baris

Umpan balik anonim adalah fitur terpisah yang lebih ringan. Klik **Create** untuk membuka formulir.

![Formulir umpan balik anonim](media/feedback-anonymous-create.png)

1. Feedback Subject
2. Based On
3. Feedback Description
4. Save

**Based On** mengarahkan umpan balik ke satu target: General (seluruh perusahaan), Employee, Department, atau Job Position. Entri yang tersimpan tidak memiliki kolom penulis, sehingga MAX HRMS tidak mencatat siapa yang menulisnya. Administrator melihat keenam entri pada workspace kami. Karyawan biasa tidak melihat apa pun.
