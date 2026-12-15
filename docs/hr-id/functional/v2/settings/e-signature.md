# **E-Signature**

Grup **E-Signature** berisi satu halaman, **Firma E-Signature**, yang menghubungkan MAX HRMS ke layanan e-signature daring agar surat penawaran dapat dikirim ke kandidat untuk ditandatangani.

::: info Setelah 2.4.0: dinonaktifkan pada sumber terbaru
Firma ditambahkan pada 26 November 2026, dan pada 1 Desember 2026 dihapus dari daftar aplikasi yang dimuat ("still under testing and not ready to be enabled by default"). Pada sumber 2 Desember 2026 tidak ada grup **E-Signature** pada menu Settings, tidak ada halaman `/firma/settings/`, dan tidak ada tab E-Signatures pada kandidat. Tangkapan layar dan teks di bawah berasal dari workspace demo yang dibangun saat Firma masih dimuat. Anggap bagian ini sebagai pratinjau: hanya berlaku untuk build yang masih memuat aplikasi Firma, dan tidak akan ada pada instalasi standar sampai aplikasi itu diaktifkan kembali.
:::

**Settings → E-Signature → Firma E-Signature** (`/firma/settings/`). Halaman ini menghubungkan MAX HRMS ke Firma (firma.dev), layanan e-signature daring, agar surat penawaran dapat dikirim ke kandidat untuk ditandatangani. Dokumen yang ditandatangani disimpan pada tab **E-Signatures** kandidat. Maya (administrator) melihat halaman ini; Sofia diarahkan kembali ke dashboard (teruji).

![Pengaturan Firma E-Signature](media/settings-firma-esignature.png)

1. Alamat webhook
2. Peringatan tentang webhook
3. Enable Firma E-Signature
4. Default Expiration (Hours)
5. API key dan webhook secret
6. Save

**Sebelum memulai, di sisi Firma.** Buat **API key** pada dasbor Firma di bawah Settings, API Keys. Pada dasbor yang sama (Settings, Webhook Configuration) daftarkan alamat webhook yang ditampilkan di (1), aktifkan **Enable Webhooks**, dan salin **Webhook Signing Secret**. Firma mematikan sakelar ini secara bawaan dan tidak dapat mengubahnya melalui API-nya, dan pengiriman uji dari Firma tetap tiba meskipun sakelar dimatikan, jadi pengujian yang berhasil tidak membuktikan event sebenarnya akan tiba (halaman menyatakannya dalam kotak kuning).

**Bidang-bidangnya**

- **Webhook URL** (1). Alamat baca-saja yang harus dipanggil Firma. Ia dibangun dari alamat yang Anda gunakan membuka MAX HRMS.
- **Enable Firma E-Signature** (3). Kotak centang; mati di workspace ini.
- **Default Expiration (Hours)** (4). Berapa lama permintaan penandatanganan tetap terbuka. 168 (tujuh hari) di sini. Baris bantuan menyatakan untuk mengosongkannya agar menggunakan masa kedaluwarsa Firma sendiri.
- **Firma Api Key** dan **Webhook Signing Secret** (5). Kotak kata sandi. Kosongkan untuk mempertahankan nilai tersimpan.

**Apa yang dapat kami periksa.** Halaman ini berasal dari build yang lebih baru daripada kode 2.4.0 yang dapat kami baca, jadi teksnya berasal dari halaman itu sendiri dan bukan dari kode. Formulirnya tidak berformat (label polos, kotak centang dan kotak kata sandi tanpa bingkai). Intro menyebut aksi "Register Webhook", tetapi hanya Save yang terlihat; mungkin muncul setelah kunci disimpan. Di mana tombol Send for Signature berada pada kandidat dan apa yang terjadi setelah penandatanganan tidak diuji.

**Ketika nonaktif.** Tidak ada yang dikirim ke Firma.
