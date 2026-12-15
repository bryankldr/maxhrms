# **Peran dan Izin**

**Roles and Permissions** mengendalikan apa yang boleh dilakukan setiap orang dalam MAX HRMS. Anda membangun peran bernama, memasukkan orang ke dalamnya, dan, bila perlu, memberikan izin tambahan secara langsung kepada seseorang.

**Lokasi:** Settings → General → Roles and Permissions (`/settings/user-group-view/`).

**Siapa:** Hanya superuser. Administrator melihatnya; Ravi, Sofia, dan Tom diarahkan kembali ke dashboard mereka, meskipun Tom memegang izin penggajian.

Halaman ini mengendalikan apa yang boleh dilakukan setiap orang dalam MAX HRMS. Ia memiliki dua tab:

- **Roles** adalah tempat Anda membangun kumpulan izin bernama (user group produk) dan memasukkan orang ke dalamnya. Ini adalah cara normal memberikan akses.
- **Permissions** mencantumkan orang yang sudah memiliki akses dan memungkinkan Anda memberikan izin tambahan kepada individu di atas peran mereka.

## **Bagaimana peran bekerja**

**Peran** adalah bundel izin bernama, misalnya "HR Manager" atau "Payroll Manager". Seseorang dapat berada dalam beberapa peran dan mendapat semua izin dari setiap peran yang dipegangnya, ditambah izin apa pun yang diberikan langsung kepadanya. Halaman menjelaskan alurnya di bagian atas tab Roles: **1. Create a role, 2. Add employees (Members), 3. Set what they can do (Permissions)**.

Perusahaan contoh memiliki sepuluh peran: Admin, Asset Manager, Attendance Manager, HR Manager, Helpdesk Agent, Leave Manager, Payroll Manager, Performance Manager, Project Manager, dan Recruiter. Akun administrator adalah superuser, jadi ia tidak memerlukan peran dan peran Admin tidak memiliki anggota.

![Tab Roles dengan HR Manager terbuka pada tab Members-nya](media/settings-roles-permissions.png)

1. Tab Roles dan Permissions
2. Search
3. Create role
4. Nama peran dan jumlahnya
5. Delete
6. Tab Members dan Permissions dari peran yang terbuka
7. Add
8. Anggota

Setiap baris dalam daftar adalah satu peran, dengan inisialnya, namanya, berapa banyak **employees** yang ada di dalamnya, dan berapa banyak **permissions** yang dipegangnya. Klik panah di akhir baris untuk membukanya. Peran besar dapat memerlukan beberapa detik untuk dimuat; panel menampilkan "Loading..." sampai siap.

::: warning Hati-hati
Nama peran adalah bidang yang dapat diedit. Mengkliknya membuatnya dapat diedit, dan nama baru tersimpan saat Anda meninggalkan bidang (nama memerlukan setidaknya empat karakter, dibaca dari kode produk). Klik panah di ujung kanan baris untuk membuka atau menutup peran.
:::

Tombol **Delete** menanyakan "Delete this role? Employees will keep their accounts, but will no longer get permissions from this role." Orang dalam peran kehilangan izinnya; hal lain tentang mereka tidak berubah.

## **Tab Members**

Tertulis "People in this role get all of its permissions." Di bawahnya ada kotak pencarian ("Search members by name, email or company"), filter perusahaan, dan satu kartu per orang dengan nama, email, dan perusahaan-perusahaan yang menjadi tempat peran berlaku. Setiap kartu memiliki tautan **Edit** dan **Remove**, dan setiap chip perusahaan memiliki tanda silang kecil yang hanya menghapus perusahaan itu.

**Bagaimana seseorang ditambahkan ke peran:** klik **Add** (7). Jendela **Role members** terbuka.

![Jendela role members untuk menambah orang ke HR Manager](media/settings-roles-add-members.png)

1. Pesannya
2. Pencarian karyawan dengan Filter-nya
3. Pilihan Companies
4. Tombol Cancel dan Add members

1. Cari orang di kotak **Employees to add** (tautan **Filter** mempersempit pencarian menurut departemen, posisi pekerjaan, dan sebagainya) dan pilih satu atau lebih.
2. Di bawah **Companies**, centang perusahaan-perusahaan di mana orang-orang mendapat izin peran ini. Membiarkan semuanya kosong berarti setiap perusahaan yang Anda kelola. Lakeside memiliki satu perusahaan, jadi satu kotak.
3. Klik **Add members**. Menyimpan hanya menambah orang; tidak pernah menghapus siapa pun yang sudah ada dalam peran.

Tautan **Edit** pada anggota membuka jendela yang sama untuk orang tersebut ("Update which companies Daniel Okafor gets this role's permissions in. Other members of this role are not affected") dengan tombol **Save changes**. **Remove** mengeluarkan orang dari peran. Kami membuka kedua jendela dan menutupnya.

Dibaca dari kode produk: bagian **Companies** hanya ada ketika instalasi berjalan dengan izin ber-scope perusahaan, yang memang berlaku di workspace contoh. Tanpanya, peran berlaku untuk setiap perusahaan.

## **Tab Permissions dari sebuah peran**

Buka peran dan klik tab **Permissions**-nya. MAX HRMS menyatakan: "Pick a module on the left, then turn Create / View / Edit / Delete on. Use View only or Full access for faster setup. Changes save automatically."

![Permissions dari peran HR Manager, modul Employee](media/settings-roles-permissions-matrix.png)

1. Kotak pencarian
2. Jumlah izin yang dipilih
3. Daftar modul
4. Tombol-tombol pintasan
5. Grid izin

- **Daftar modul** di kiri menampilkan 21 modul (Auth, Base, Employee, Documents, Automations, Appearance, Recruitment, Leave, Performance, Onboarding, Asset, Attendance, Payroll, Biometric, Ticket, Offboarding, Project, Meet, LDAP, Additional Info, dan Single Sign-On). Angka di samping modul adalah berapa banyak izin yang dipegang peran dalam modul itu. Untuk HR Manager, Base memiliki 140, Employee 54, dan Recruitment 57, sementara Payroll memiliki 0.
- **Grid** mencantumkan hal-hal yang dikelola sebuah modul (untuk Employee: Employee, Employee tag, Historical employee work information, Employee work information, Employee bank details, dan lainnya). Kolomnya adalah **Create, View, Edit, Delete, Export**, dan **Other**. Other menyimpan izin khusus, seperti *Update own profile* dan *View Own Profile* pada baris Employee. Centang berarti peran diizinkan melakukannya.
- **View only**, **Full access**, dan **Clear** mengubah seluruh modul sekaligus. Kotak centang di atas pada grid memilih setiap baris modul.
- Kotak pencarian menemukan modul atau fitur berdasarkan nama.

::: warning Hati-hati
Setiap centang langsung tersimpan dan langsung berlaku untuk semua orang dalam peran. Buka tab ini untuk melihat, bukan untuk bereksperimen.
:::

Jumlah pada baris peran dan jumlah pada tab Permissions-nya dapat berbeda. HR Manager menampilkan **781 permissions** pada barisnya dan **621 selected** di tab, karena baris menghitung setiap izin yang tersimpan untuk peran dan grid hanya menghitung yang dapat ditampilkannya.

## **Membuat peran**

Klik **Create role**.

![Jendela create role](media/settings-roles-create.png)

1. Role name
2. Pencarian izin
3. Jumlah terpilih
4. Daftar modul
5. Pintasan-pintasan
6. Grid
7. Cancel dan Create role

**Role name** wajib diisi (petunjuknya berbunyi "e.g. HR Managers"). Memilih izin opsional: Anda dapat membuat peran kosong dan mengisinya nanti. Grid bekerja seperti yang di atas. Setelah menyimpan, peran baru muncul dalam daftar dengan 0 employees; tambahkan anggotanya seperti dijelaskan di atas.

## **Tab Permissions (izin langsung)**

Tab kedua di bagian atas halaman, **Permissions**, diberi judul **User Permissions: Review or assign permissions directly to individual employees**. Ia mencantumkan karyawan yang memegang izin atau peran apa pun (di contoh: Daniel Okafor dan Tom Becker, masing-masing dengan posisi pekerjaan, peran pekerjaan, dan departemennya) dan membuka masing-masing untuk menampilkan izin gabungan yang mereka dapat dari peran dan pemberian langsung.

![Tab User Permissions](media/settings-roles-direct-permissions.png)

1. Tab Roles dan Permissions
2. Peringatannya
3. Kotak pencarian
4. Tombol Assign
5. Karyawan-karyawannya

Catatan kuning menyatakan: **Permissions assigned directly to an employee here apply in all companies. Use Roles to grant company-specific permissions.** Dengan kata lain, izin langsung tidak dapat dibatasi pada satu perusahaan; peran dapat. Tombol **Assign** memberikan izin langsung kepada karyawan. Kami tidak membukanya. Utamakan peran kapan pun bisa: lebih mudah ditinjau dan dicabut.
