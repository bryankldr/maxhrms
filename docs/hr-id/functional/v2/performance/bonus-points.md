# **Bonus Points**

**Bonus Points** mencantumkan poin yang diberikan kepada karyawan dan merupakan tempat Anda memberikannya secara manual. Buka melalui **Performance → Bonus Points**.

Buka **Performance → Bonus Points**.

![Daftar bonus points](media/bonus-points-list.png)

1. Pencarian dan Create
2. Tabelnya
3. Bonus points-nya

Setiap baris adalah satu award: karyawan, jumlah poin, dan alasannya di **Based On**. Administrator melihat kesembilan award pada workspace kami. Karyawan biasa hanya melihat award miliknya sendiri (dua untuk Ravi Menon), dan reporting manager melihat award orang-orang yang melapor kepadanya (empat untuk Sofia Rossi) serta juga mendapatkan tombol **Create**. Baris yang ditampilkan di sini adalah data contoh yang dikurasi.

![Formulir buat bonus point](media/bonus-point-create.png)

1. Employee
2. Bonus Points
3. Based On
4. Save

Untuk memberikan poin secara manual, klik **Create**, pilih karyawan, masukkan poin dan alasan. Menyimpan akan menambahkan poin ke saldo berjalan karyawan tersebut, yang juga muncul pada tab **Bonus Points** di profilnya (dibaca dari kode produk).

## **Aturan otomatis**

Anda dapat meminta MAX HRMS memberikan poin secara otomatis. Aturannya ada di **Configuration → Bonus Point Settings**.

![Tab Bonus Point Settings dengan tiga aturan](media/bonus-settings-list.png)

1. Tab-nya
2. Create
3. Aturan-aturannya
4. Saklar Active
5. Aksi-aksinya

![Formulir buat pengaturan bonus point](media/bonus-setting-create.png)

1. Model
2. Applicable For
3. Bonus For
4. Field 1
5. Conditions
6. Field 2
7. Points
8. Active
9. Save

Sebuah aturan memiliki bagian-bagian berikut:

- **Model** adalah apa yang diamati: Objective atau Key Result, dan Task atau Project ketika aplikasi Project terpasang.
- **Applicable For** adalah siapa yang mendapat poin: Owner, Members, atau Managers.
- **Bonus For** adalah Completing atau Closing.
- **Field 1**, **Conditions**, dan **Field 2** membandingkan tanggal kejadiannya (Completion Date) dengan End Date pada rekaman. "Completion Date <= End Date" berarti pada atau sebelum tanggal akhir.
- **Points** adalah berapa banyak yang diberikan. **Active** mengaktifkan atau menonaktifkan aturan.

**Hanya satu kombinasi yang bekerja sesuai namanya.** Kami menguji masing-masing pada sesi shell di salinan lokal sebelumnya, dengan menyimpan sebuah objective berstatus Closed sebelum tanggal akhirnya:

| Aturan | Apa yang terjadi |
|---|---|
| Objective, **Owner**, **Closing** | Karyawan yang ditugaskan mendapat poin, sekali. Menyimpan objective lagi tidak membayar dua kali. |
| Objective, **Members**, Closing | Tidak ada poin yang diberikan. |
| Objective, **Managers**, Closing | Poin diberikan kepada **karyawan yang ditugaskan**, bukan kepada manajer. |
| Objective, Owner, **Completing** | Tidak ada yang dapat memicunya. Objective tidak memiliki status "completed". Ia baru membayar ketika kami memaksa nilai "completed" ke dalam database. |
| **Key Result**, Owner, Closing | Tidak ada poin yang diberikan. |

Jadi gunakan **Objective, Owner, Closing** untuk aturan otomatis, dan berikan yang lainnya secara manual. Kami tidak mengklik aturan-aturan ini di browser, hanya pada sesi shell. Tiga aturan pada workspace demo (Task, Key Result, dan Objective) ditampilkan sebagaimana diatur untuk dokumentasi.
