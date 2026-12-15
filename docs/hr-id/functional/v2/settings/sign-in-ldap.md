# **Sign-In dan LDAP**

Ketiga halaman grup Integrasi ini adalah formulir biasa, dan hanya untuk administrator (superuser). **Microsoft Sign-In** dan **Google Sign-In** membiarkan staf masuk dengan akun kerja mereka sebagai pengganti kata sandi MAX HRMS. **LDAP** menyimpan alamat server direktori perusahaan. Empat integrasi lainnya ada di [Integrations](/hr-id/functional/v2/settings/integrations). Semua rahasia yang Anda ketik di sini hanya seaman orang yang dapat membuka halaman-halaman ini, jadi jaga izin tetap ketat.

## **Microsoft Sign-In**

**Settings → Integrations → Microsoft Sign-In** (`/settings/microsoft-sso/`). Halaman ini membiarkan staf masuk dengan akun kerja Microsoft mereka (Microsoft Entra ID, sebelumnya Azure AD) sebagai pengganti kata sandi MAX HRMS. Hanya administrator (superuser).

![Pengaturan Microsoft Sign-In](media/settings-microsoft-signin.png)

1. Redirect URI
2. Enable
3. Tenant Id
4. Client Id
5. Client Secret
6. Allowed Email Domains
7. Hide Password Sign-In
8. Save

**Sebelum memulai, di sisi Microsoft.** Di pusat administrasi Entra daftarkan aplikasi (App registrations, New registration). Pilih *Single tenant* untuk penggunaan perusahaan. Tambahkan alamat redirect **Web** yang persis sama dengan yang ditampilkan di kotak (1), termasuk `https` dan garis miring penutup. Salin **Application (client) ID** dan **Directory (tenant) ID**, lalu buat client secret di bawah Certificates & secrets dan salin **Value**-nya (bukan Secret ID) seketika, karena Microsoft menampilkannya sekali. Izin bawaan `User.Read` sudah cukup; scope yang diminta MAX HRMS adalah `openid profile email`. Catat tanggal kedaluwarsa secret: ketika kedaluwarsa, tidak ada yang dapat menggunakan Microsoft sign-in sampai Anda menempelkan yang baru.

**Bidang-bidangnya**

- **Redirect URI** (1). Ditampilkan untuk disalin. Ia dibangun dari alamat yang Anda gunakan membuka MAX HRMS, jadi buka MAX HRMS dengan alamat publik sebelum menyalinnya.
- **Enable Microsoft Sign-In** (2). Nonaktif secara bawaan.
- **Tenant Id** (3). Wajib. Directory (tenant) ID Anda, domain seperti `contoso.com`, atau salah satu dari `organizations`, `common`, `consumers`. Tenant ID tunggal adalah pilihan teraman; dengan `organizations` atau `common`, siapa pun dengan akun kerja Microsoft dapat mencapai sign-in, dan MAX HRMS lalu mencocokkan orang hanya berdasarkan nama sign-in mereka.
- **Client Id** (4). Application (client) ID. Harus berbentuk `12345678-1234-1234-1234-123456789abc`.
- **Client Secret** (5). Nilai secret. Disimpan terenkripsi, terisi pada kunjungan berikutnya, dan dapat ditampilkan dengan ikon mata. Spasi, pemisah baris, atau Secret ID yang tertempel ditolak.
- **Allowed Email Domains** (6). Opsional, dipisahkan koma, hanya domain (`contoso.com`, bukan alamat email). Kosong berarti domain apa pun.
- **Hide Password Sign-In** (7). Satu sakelar yang dibagi Microsoft dan Google. Hanya dapat dinyalakan selama satu penyedia aktif.

Di workspace ini sakelarnya mati, Tenant Id `organizations`, dan Client Id adalah nilai pengganti, dan tidak ada secret tersimpan, sehingga Microsoft sign-in tidak ditawarkan.

**Siapa yang masuk.** Microsoft sign-in tidak membuat karyawan. Orang tersebut harus sudah menjadi karyawan aktif yang **Email** (atau **Work Email**) -nya cocok dengan alamat Microsoft. Jika dua karyawan berbagi alamat itu, sign-in ditolak. Orang yang masuk dengan cara ini tidak diminta kata sandi MAX HRMS atau kode dua langkah.

**Apa yang dilihat pengguna.** Pada halaman login, tombol **Sign In With Microsoft** muncul di bawah tombol Sign In, setelah pembatas "Or". Ia hanya tampil ketika sakelar aktif dan tenant, client ID, serta secret semuanya terisi. Dengan *Hide Password Sign-In* aktif, hanya tombol-tombol yang ditampilkan dan tautan kecil **Sign In With Password** membuka formulir biasa, sehingga administrator tidak akan pernah terkunci. Jika Microsoft menolak sign-in, halaman login menampilkan "The Microsoft Sign-In Was Not Completed." diikuti alasan Microsoft. (Dibaca dari kode produk dan panduan setup yang dikirim; kami tidak dapat menguji Microsoft sign-in sungguhan.)

![Halaman login saat belum ada penyedia sign-in yang aktif](media/settings-login-page.png)

1. Formulir nama pengguna dan kata sandi

*Inilah halaman login hari ini di workspace ini, diperiksa dalam keadaan keluar tanpa masuk. Tombol-tombol penyedia akan berada di bawah tombol Sign In.*

**Ketika tidak terkonfigurasi.** Tombol tidak pernah muncul. Memanggil `/login/microsoft/` secara manual mengembalikan pengunjung ke halaman login dengan "Microsoft Sign-In Is Not Available."

## **Google Sign-In**

**Settings → Integrations → Google Sign-In** (`/settings/google-sso/`). Gagasan yang sama untuk akun Google Workspace. Hanya administrator (superuser).

![Pengaturan Google Sign-In](media/settings-google-signin.png)

1. Authorized Redirect URI
2. Enable
3. Client Id
4. Client Secret
5. Allowed Workspace Domains
6. Hide Password Sign-In
7. Save

**Sebelum memulai, di sisi Google.** Di Google Cloud Console buat atau pilih proyek, siapkan layar persetujuan OAuth (pilih **Internal** jika Anda memakai Workspace, sehingga hanya staf Anda sendiri yang dapat masuk), lalu buat **OAuth client ID bertipe Web application** dengan alamat di kotak (1) sebagai authorized redirect URI. Salin Client ID (berakhiran `.apps.googleusercontent.com`) dan Client secret. Scope bawaan `openid`, `email`, `profile` sudah cukup.

**Bidang-bidangnya**

- **Authorized Redirect URI** (1). Ditampilkan untuk disalin; harus cocok persis dengan Google.
- **Enable Google Sign-In** (2). Nonaktif secara bawaan.
- **Client Id** (3). Harus berbentuk `1234567890-abc123.apps.googleusercontent.com`.
- **Client Secret** (4). Disimpan terenkripsi, ditampilkan dengan ikon mata. Client ID yang tertempel ke kotak ini ditolak.
- **Allowed Workspace Domains** (5). **Wajib ketika diaktifkan.** Hanya akun Google Workspace dari domain ini yang boleh masuk. Akun pribadi `@gmail.com` tidak pernah lolos, meskipun tersimpan pada karyawan.
- **Hide Password Sign-In** (6). Sakelar bersama yang sama seperti di halaman Microsoft.

Di workspace ini sakelarnya mati, Client Id adalah nilai contoh, dan secret kosong.

**Siapa yang masuk dan apa yang dilihat pengguna.** Sama persis seperti Microsoft: orang tersebut harus karyawan aktif dengan Email atau Work Email yang cocok, tombol **Sign In With Google** tampil di bawah tombol Sign In hanya ketika semuanya terisi, dan kode dua langkah dilewati. MAX HRMS juga bersikeras bahwa Google menyatakan alamat terverifikasi dan bahwa domain Workspace akun serta domain alamat keduanya ada dalam daftar yang diizinkan. Ketika tidak terkonfigurasi, `/login/google/` kembali ke halaman login dengan "Google Sign-In Is Not Available." (Dibaca dari kode produk; tidak diuji dengan akun Google sungguhan.)

## **LDAP**

**Settings → Integrations → LDAP** (`/settings/ldap-settings/`). Ia menyimpan alamat server direktori perusahaan. Hanya administrator (superuser).

![Formulir pengaturan LDAP](media/settings-ldap.png)

1. Ldap Server
2. Bind Dn
3. Bind password
4. Base Dn
5. Save

- **Ldap Server** (1). Alamatnya, misalnya `ldap://ldap.example.com:389`. Bawaan pertama kali adalah `ldap://127.0.0.1:389`.
- **Bind Dn** (2). Akun direktori yang dipakai MAX HRMS untuk masuk dan membaca orang, misalnya `cn=admin,dc=example,dc=com`.
- **Bind password** (3). Kata sandi akun tersebut. Kotaknya selalu kosong saat Anda membuka halaman, bahkan ketika satu tersimpan, dan ia wajib, jadi Anda harus mengetiknya ulang setiap kali menyimpan apa pun.
- **Base Dn** (4). Cabang yang dicari, misalnya `ou=people,dc=example,dc=com`.

Keempatnya wajib. Halaman hanya menyimpan keempat nilai ini dan menampilkan "Configuration updated successfully."

**Apa yang dilakukan dan tidak dilakukannya.** Teks halaman menyatakan "authenticate and sync employees", tetapi pada 2.4.0 ia tidak melakukan keduanya sendiri. Backend sign-in LDAP dinonaktifkan dalam kode, sehingga staf tidak dapat masuk dengan kata sandi direktori mereka. Satu-satunya yang memakai nilai-nilai ini adalah perintah server, `import_ldap_users`, yang dijalankan administrator secara manual. Perintah itu menyalin orang dengan object class `inetOrgPerson` ke MAX HRMS dan, untuk pengguna yang ditemukannya, **menetapkan kata sandi MAX HRMS sebagai digit nomor telepon yang tersimpan di direktori**. Jangan jalankan tanpa memahami itu. Kata sandi bind disimpan sebagai teks biasa dalam basis data. (Dibaca dari kode produk; kami tidak menyimpan formulirnya.)

::: info Setelah 2.4.0: masalah kata sandi diperbaiki pada sumber terbaru
(dibaca dari sumber 2 Desember 2026; tidak dijalankan). Perintah impor kini **tidak pernah menyentuh kata sandi**: karyawan yang sudah ada mempertahankan kata sandi MAX HRMS-nya. Ia mencari orang berdasarkan `uid` direktori (dicocokkan dengan nama pengguna MAX HRMS) lebih dulu dan email kedua, membuat atau memperbarui nama, email, dan telepon karyawan, dan berakhir dengan baris seperti "Done. Created: 3, Updated: 12, No MAX HRMS user: 0, Skipped: 0, Failed: 0." Satu entri buruk tidak lagi menghentikan sisanya. Perintah sebaliknya, yang menyalin orang MAX HRMS ke direktori, juga tidak lagi menetapkan `userPassword` yang dibuat dari nomor telepon; entri-entri itu tidak dapat masuk sampai kata sandi diatur di direktori itu sendiri. Perintah lama disimpan sebagai `import_ldap_users_legacy`. **Masih benar pada sumber terbaru:** backend sign-in nonaktif, kata sandi bind disimpan sebagai teks biasa, dan halaman masih meminta Anda mengetiknya ulang pada setiap penyimpanan.
:::

**Ketika kosong.** Tidak ada lagi dalam MAX HRMS yang memperhatikan. Sofia diarahkan kembali ke dashboard (teruji).
