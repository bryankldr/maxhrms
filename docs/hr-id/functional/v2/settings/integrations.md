# **Integrasi**

Grup Integrasi memiliki tujuh halaman. Halaman ini mencakup empat di antaranya: Google Drive Backup, LinkedIn, Google Meet, dan WhatsApp. Halaman sign-in (Microsoft, Google) dan LDAP ada di [Sign-In and LDAP](/hr-id/functional/v2/settings/sign-in-ldap).

Google Drive Backup adalah formulir biasa. LinkedIn, Google Meet, dan WhatsApp dimulai dengan sakelar **Enable** dan hanya menampilkan daftar kredensialnya setelah Anda mengaktifkannya. Semua rahasia yang Anda ketik di sini (client secret, token, kata sandi) hanya seaman orang yang dapat membuka halaman-halaman ini, jadi jaga izin tetap ketat.

Di workspace ini sakelar untuk LinkedIn, Google Meet, dan WhatsApp mati dan tidak ada penyedia yang terhubung, sehingga halaman-halaman tersebut hanya menampilkan sakelarnya. Bidang-bidang formulir ketiganya berasal dari kode produk, dan teksnya menyatakannya demikian.

## **Google Drive Backup**

**Settings → Integrations → Google Drive Backup** (`/backup/gdrive/`). Halaman ini dimaksudkan menyalin basis data dan berkas yang diunggah ke folder Google Drive sesuai jadwal.

![Halaman Google Drive Backup](media/settings-google-drive-backup.png)

1. Tombol Start dan Remove
2. Berkas kredensial OAuth
3. Drive folder ID
4. Dua kotak token
5. Backup Media
6. Backup Db
7. Interval
8. Fixed
9. Hour
10. Minute
11. Save

**Sebelum memulai, di sisi Google (langkah umum).** Buat proyek di Google Cloud, aktifkan Google Drive API, buat OAuth client bertipe **Web application**, dan unduh berkas JSON-nya. Buat folder Drive untuk cadangan dan salin ID-nya dari alamat folder. Akun Google di balik kredensial tersebut harus dapat menulis ke folder itu.

**Bidang-bidangnya**

- **OAuth Credentials File** (2). Berkas JSON yang Anda unduh. Saat Anda menyimpan, MAX HRMS memeriksa bahwa isinya JSON yang valid dan memiliki bagian `web` dengan `client_id` dan `client_secret`; jika tidak, ia mengatakan "Please provide a valid OAuth credentials file". Setelah penyimpanan pertama halaman menampilkan nama berkas tersimpan dan zona letakkan "Change".
- **Google Drive Folder ID** (3). Wajib. ID folder yang akan menampung cadangan.
- **Access Token, Refresh Token, Token Expiry** (4). Ditandai "automatically managed". Anda tidak pernah mengetik ini.
- **Backup Media** (5) dan **Backup Db** (6). Apa yang akan disalin. Pilih setidaknya satu ("Please select any backup option"). Basis data di-dump dengan `pg_dump` dan diunggah sebagai `backupdb.dump`. Folder media di-zip dan diunggah sebagai `media.zip`.
- **Interval** (7). Jalankan setiap sekian detik. Kotak **Seconds** muncul saat aktif.
- **Fixed** (8) dengan **Hour** (9) dan **Minute** (10). Jalankan sekali sehari pada jam jam tersebut menurut jam server. Pilih salah satu dari Interval atau Fixed ("Please select any backup automate option"). Formulir menerima 0 sampai 24 untuk jam dan 0 sampai 60 untuk menit.
- **Start / Stop** dan tempat sampah merah (1). **Start** memulai jadwal, **Stop** mengakhirinya. Tempat sampah menghapus seluruh konfigurasi. Keduanya tautan polos yang langsung beraksi, tanpa "are you sure". **Menyimpan formulir selalu menghentikan jadwal yang berjalan**, jadi tekan Start lagi setelah setiap edit.

Di workspace ini halaman memuat konfigurasi contoh: Backup Db aktif, Fixed pada 03:00, Backup Media nonaktif, dan jadwal belum dimulai.

**Penting: halaman ini tidak menyelesaikan cadangan pada 2.4.0.** Dengan membaca kode, token tidak memiliki layar yang mengisinya, dan pekerjaan cadangan masih mencari berkas service-account yang sudah tidak ada pada formulir, sehingga ia gagal saat berjalan. Sampai ini diperbaiki, lakukan cadangan basis data dan media di tingkat server dan jangan mengandalkan halaman ini. (Dibaca dari kode produk; kami tidak menekan Start atau Save.)

**Kondisi lain.** Halaman ini hanya bekerja dengan basis data PostgreSQL; dengan basis data lain halaman menampilkan "Only work with postgresql database". Ada satu konfigurasi untuk seluruh instalasi, meskipun banner menyatakan "company-specific". Jadwal disimpan di memori, sehingga nonaktif setiap kali server dimulai ulang.

**Siapa yang dapat menggunakannya.** Entri menu memerlukan *view Google Drive backup*. Membuka formulir memerlukan *add local backup*, Start/Stop memerlukan *change local backup*, dan Remove memerlukan *delete local backup* (nama izinnya dibagi dengan fitur local-backup lama). Sofia diarahkan kembali ke dashboard (teruji).

## **LinkedIn**

**Settings → Integrations → LinkedIn** (`/recruitment/linkedin-integration-setting/`). Halaman ini memungkinkan lowongan pekerjaan diposting ke profil LinkedIn dari MAX HRMS.

![Halaman LinkedIn dengan sakelar mati](media/settings-linkedin.png)

1. Sakelar Enable LinkedIn

*Sakelarnya mati di workspace ini, jadi tidak ada yang lain yang tercantum.*

**Sakelnya.** Nyalakan **Enable LinkedIn** untuk menampilkan daftar akun LinkedIn. Ia tersimpan seketika dan disimpan per perusahaan. Dalam kode produk, mengubahnya memerlukan izin untuk melihat kredensial Google Meet, bukan izin LinkedIn, sehingga administrator yang hanya memiliki hak LinkedIn tidak dapat mengubahnya.

**Daftar akun** (dibaca dari kode produk). Kolom: App Name, Email, Company, dan sakelar Active. Tombol baris: **Check Connection** (memanggil LinkedIn dengan token tersimpan dan melaporkan berhasil atau gagal), **Edit**, dan **Delete**. Ada kotak pencarian dan tombol **Create** bagi orang yang boleh menambah akun.

![Formulir Create LinkedIn Account](media/settings-linkedin-form.png)

1. App Name
2. Email
3. API Token
4. Active
5. Tombol-tombol Save

*Formulir ini yang dibuka oleh tombol Create; di sini dibuka langsung karena daftar tetap tersembunyi selama sakelar mati.*

- **App Name.** Label pilihan Anda.
- **Email.** Alamat email anggota LinkedIn pemilik token.
- **API Token.** Token akses LinkedIn untuk anggota tersebut. Kode memanggil layanan `userinfo` dan `ugcPosts` LinkedIn, jadi di sisi LinkedIn Anda memerlukan aplikasi developer dengan Sign In with LinkedIn (OpenID Connect) dan Share on LinkedIn, serta token yang membawa izin openid, profile, email, dan `w_member_social`.
- **Active.** Matikan untuk menyimpan akun tetapi menghentikan pemakaiannya.
- **Company** muncul ketika ada lebih dari satu perusahaan.

**Apa yang dilakukan Save.** Menyimpan memanggil LinkedIn sekali dengan token. Jika LinkedIn menolaknya Anda mendapat "Check the credentials". Jika email token berbeda dari Email yang Anda ketik Anda mendapat "Email mismatched". Pada keberhasilan MAX HRMS mengingat ID LinkedIn anggota tersebut.

**Apa yang diubahnya di tempat lain.** Dengan LinkedIn aktif, formulir lowongan pekerjaan menampilkan **Publish in LinkedIn** dan pilihan akun. Menyimpan lowongan dengan kotak tersebut dicentang mempostingnya ke umpan anggota dengan tautan ke formulir lamaran. Menyimpannya lagi menghapus posting lama dan memposting yang baru, dan menghapus lowongan pekerjaan menghapus postingnya. Jika LinkedIn menolak posting (misalnya karena token kedaluwarsa), MAX HRMS diam-diam menghilangkan centang kotak publish dan tidak menampilkan kesalahan. Dengan LinkedIn nonaktif, bidang publish disembunyikan.

**Siapa yang dapat menggunakannya.** *View LinkedIn account* untuk halaman, *add* untuk Create, *change* untuk Edit dan sakelar Active, *delete* untuk Delete. Sofia diarahkan kembali ke dashboard (teruji).

## **Google Meet**

**Settings → Integrations → Google Meet** (`/meet/gmeet-setting/`). Halaman ini memungkinkan MAX HRMS membuat tautan Google Meet untuk wawancara dan rapat.

![Halaman Google Meet dengan sakelar mati](media/settings-google-meet.png)

1. Tab "Google Meet Rules"
2. Sakelar Enable Google meet

*Sakelarnya mati di workspace ini.*

**Sakelnya.** **Enable Google meet** disimpan per perusahaan dan tersimpan seketika. Ketika mati, tidak ada yang lain yang tercantum dan tombol Google Meet disembunyikan di mana-mana. Ketika aktif, tab **Meetings** muncul di samping tab Rules bagi orang yang boleh melihat rapat, dan daftar kredensial Google Cloud muncul.

**Daftar kredensial dan formulirnya** (dibaca dari kode produk). Kolom: Project ID, Client ID, Client Secret (ditampilkan sebagai bintang, terlihat saat hover), Redirect URIs, dan Company, dengan tombol Edit dan Delete serta tombol Create. Formulir meminta:

- **Project ID.** Proyek Google Cloud, opsional.
- **Client ID** dan **Client Secret.** Dari OAuth client bertipe **Web application** di proyek Google Cloud.
- **Redirect URIs.** Dipisahkan koma. Harus menyertakan `https://<alamat MAX HRMS Anda>/meet/auth-callback/`, dan alamat yang sama harus didaftarkan pada OAuth client di Google.
- **Company.** Milik perusahaan mana kredensial ini.

Di sisi Google, aktifkan Google Calendar API dan Google Meet API untuk proyek tersebut (disimpulkan dari scope yang diminta MAX HRMS: `calendar` dan `meetings.space.created`).

**Bagaimana orang terhubung.** Setiap orang terhubung satu kali. Ketika seseorang pertama kali membuat rapat, MAX HRMS mengirimnya ke Google untuk menyetujui akses, dan persetujuan itu disimpan untuk karyawan tersebut. Rapat kemudian dibuat di kalender orang itu.

**Apa yang diubahnya di tempat lain.** Dengan sakelar aktif, aksi wawancara di Recruitment dan rapat di Performance mendapat tombol Google Meet. Dengan sakelar mati, atau tanpa kredensial tersimpan untuk perusahaan, tombol-tombol tersebut hilang atau langkah koneksi melaporkan "Google Cloud Credential not found."

**Siapa yang dapat menggunakannya.** *View Google Cloud credential* membuka halaman (dan, anehnya, izin yang sama mengubah sakelar untuk setiap integrasi). Sofia diarahkan kembali ke dashboard (teruji). Selama sakelar mati, daftar kredensial dan formulir menolak semua orang, termasuk administrator, dengan "You don't have permission".

## **WhatsApp**

**Settings → Integrations → WhatsApp** (`/whatsapp/whatsapp-credential-view/`). Halaman ini menghubungkan WhatsApp Business Cloud API dari Meta agar MAX HRMS dapat mengirim pesan dan menjawab pesan karyawan.

![Halaman WhatsApp dengan sakelar mati](media/settings-whatsapp.png)

1. Sakelar Enable WhatsApp

*Ia mati di workspace ini.*

**Sakelnya.** **Enable WhatsApp** berlaku per perusahaan dan tersimpan seketika. Nonaktif menyembunyikan daftar kredensial dan menghentikan semua aktivitas WhatsApp.

**Formulir kredensial** (dibaca dari kode produk). Setiap kredensial memiliki:

- **Meta Token.** Token akses aplikasi WhatsApp Business Anda.
- **Meta Business ID**, **Meta Phone Number ID**, dan **Meta Phone Number.** Disalin dari bagian WhatsApp di konsol developer Meta.
- **Webhook Token.** Kata rahasia apa pun yang Anda pilih; Meta mengirimnya kembali saat memeriksa webhook.
- **App Secret.** Dari pengaturan dasar aplikasi Meta. Tanpanya setiap pesan masuk ditolak, karena MAX HRMS menggunakannya untuk membuktikan pesan benar-benar berasal dari Meta.
- **Company** (beberapa boleh) dan **Is Primary.** Satu perusahaan dapat memiliki satu kredensial utama; kredensial pertama sebuah perusahaan menjadi utama dengan sendirinya.

Di konsol Meta, daftarkan alamat webhook MAX HRMS `https://<alamat MAX HRMS Anda>/whatsapp/` dan gunakan Webhook Token yang sama.

**Tombol dalam daftar.** Daftar menampilkan nomor telepon, phone number ID, business ID, awal webhook token, dan awal Meta token. **Edit**, **Delete**, **Send Test Message** (mengirim "This is a test message" ke nomor yang Anda ketik), dan **Create Message Template and Flows** (membuat template standar dan formulir permintaan di WhatsApp Manager satu kali; tombol menjadi abu-abu setelahnya).

**Apa yang diubahnya di tempat lain.** Ketika aktif, setiap notifikasi dalam aplikasi yang dibuat MAX HRMS juga dikirim sebagai teks WhatsApp ke **nomor telepon pada record karyawan**. Karyawan juga dapat menulis ke nomor bisnis (misalnya "leave", "shift", "asset", "help") dan menerima formulir yang mengajukan permintaan di MAX HRMS. Periksa bahwa nomor telepon karyawan benar dan bahwa orang setuju menerima pesan sebelum Anda mengaktifkannya.

**Siapa yang dapat menggunakannya.** Entri menu ditampilkan kepada pemegang *add WhatsApp credentials*. Kerangka halaman terbuka untuk orang yang masuk mana pun (Sofia dapat membukanya) tetapi daftar dan formulirnya menolak siapa pun tanpa izin.
