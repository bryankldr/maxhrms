# **Audit dan Riwayat**

**Audit & History** memiliki dua tugas: label yang dapat dilampirkan orang pada entri riwayat, dan pilihan record apa saja yang riwayat perubahannya disimpan oleh MAX HRMS.

**Lokasi:** Settings → General → Audit & History (`/settings/audit-history/`).

**Siapa:** Halaman ini terbuka untuk semua orang yang masuk, tetapi setiap bagian hanya ditampilkan beserta izinnya: **History Tags** memerlukan izin untuk melihat audit tag dan **Audit Tracking** memerlukan izin untuk melihat pengaturan audit tracking. Ravi, Sofia, dan Tom membuka alamat tersebut dan hanya melihat judul serta satu baris deskripsi, karena mereka tidak memegang keduanya. Entri menu itu sendiri hanya tampil bagi orang yang memegang salah satu dari dua izin tersebut.

Halaman ini memiliki dua tugas: label yang dapat dilampirkan orang pada entri riwayat, dan pilihan record apa saja yang riwayat perubahannya disimpan oleh MAX HRMS.

![Audit and History dengan History Tags dan Audit Tracking](media/settings-audit-history.png)

1. Kotak pencarian tag
2. Create
3. Daftar tag
4. Kotak Tracked Models
5. Tombol Save-nya

## **History Tags**

Tag adalah label singkat untuk sebuah perubahan, misalnya **Salary revision** atau **Data correction**. Dibaca dari kode produk: ketika seseorang menyimpan perubahan yang tercatat di riwayat, jendela menawarkan judul, deskripsi, sakelar highlight, dan tag-tag ini, sehingga entri tersebut dapat ditemukan kemudian. Daftarnya memiliki kolom **Title**, **Highlight** (Ya atau Tidak), dan **Actions** (ikon edit dan hapus). Contohnya memiliki enam: Policy update, Onboarding, Data correction, Promotion, Salary revision, dan Contract change; dua yang terakhir di-highlight.

Klik **Create** untuk menambah satu.

![Jendela Create Audit Tag](media/settings-audit-history-tag-form.png)

1. Title
2. Highlight
3. Tombol-tombol Save

**Title** wajib diisi. **Highlight** adalah sakelar yang membuat entri menonjol dalam daftar riwayat. **Save And Add Another** menyimpan dan membiarkan jendela tetap terbuka untuk tag berikutnya. Jendela edit ("Audit Tag Update") memiliki dua bidang yang sama.

## **Audit Tracking**

**Tracked Models** memilih jenis record apa saja yang mendapatkan riwayat perubahan. Catatan di atasnya berbunyi: *Choose which models should record their changes in the audit log. The default models (Employee, Employee Work Information, Employee Bank Details) are always tracked and cannot be removed.* Daftar drop-down menampilkan 191 jenis record, ditulis sebagai modul dan nama, misalnya *attendance, Attendance Activity (default)*. Jenis yang membawa penanda **(default)** dilacak sejak awal.

Dua hal yang perlu diperhatikan, keduanya dibaca dari kode produk:

- Catatan tersebut hanya menyebut tiga model bawaan, tetapi produk melacak jauh lebih banyak secara bawaan: record karyawan, informasi kerja, dan bank; kontrak; payslip; struktur gaji; tunjangan; potongan; pinjaman; reimbursement; pengajuan dan saldo cuti; serta record kehadiran. Tabel di bawah kotak menampilkan yang sedang aktif.
- Kotak ini terbuka **kosong** meskipun ada model yang aktif, karena nama yang tersimpan dan nama dalam daftar ditulis secara berbeda. Jika Anda menekan **Save** saat kotak kosong atau baru terisi sebagian, model yang bukan bawaan akan dihapus dari pelacakan. Pilih ulang setiap model yang ingin dipertahankan sebelum menyimpan, atau biarkan kotak ini saja dan gunakan editor bidang di bawah.

## **Pemilihan Bidang per Model**

Di bawah kotak tersebut, sebuah tabel mencantumkan setiap model yang dilacak, bidang-bidang yang dicatat untuknya (atau *All fields*), dan tombol **Edit Fields**.

![Tabel Per-model Field Selection](media/settings-audit-history-models.png)

1. Judul kolom
2. Tombol Edit Fields
3. Model-modelnya

Contohnya melacak 22 model, termasuk Employee, EmployeeWorkInformation, EmployeeBankDetails, Attendance, LeaveRequest, Payslip, Contract, dan Objective. Salah satunya, Asset, hanya mencatat tiga bidang (asset_name, asset_status, dan asset_tracking_id); semua model lain mencatat seluruh bidang. **Edit Fields** membuka halaman untuk model tersebut.

![Halaman Audit Fields untuk satu model](media/settings-audit-history-fields.png)

1. Nama model
2. Tautan Back
3. Daftar Tracked Fields
4. Save Fields dan Cancel

Pilih bidang yang akan dicatat dan klik **Save Fields**, atau biarkan daftar kosong untuk mencatat setiap bidang. **Cancel** dan **Back** kembali ke tabel tanpa menyimpan. Kami hanya membuka halaman ini.
