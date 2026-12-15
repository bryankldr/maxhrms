# **Jadwal Kerja**

**Work Schedules** untuk jadwal berulang dan roster harian, bukan permintaan sekali jalan.

Buka **Employee → Work Schedules**. Ini untuk jadwal berulang, bukan permintaan sekali jalan. Ada tiga tab.

## **Rotating Shift Assign**

![Tab Rotating Shift Assign](media/work-schedules-rotating-shift.png)

1. Tab-tab
2. Toolbar
3. Daftar
4. Aksi baris

Di sini Anda menempatkan orang pada pola shift, misalnya "Pagi ke Malam, rotasi setiap 7 hari". Kolomnya adalah Employee, Rotating Shift, Based on, Rotate, Start Date, Current Shift, Next Switch, dan Next Shift. Tanggal *Next Switch* dan *Next Shift* dihitungkan untuk Anda.

![Formulir Rotating Shift Assign](media/work-schedules-rotating-shift-form.png)

1. Employees
2. Rotating Shift
3. Start Date
4. Based On
5. Rotate After Day
6. Save

**Based On** dapat berupa *After* (jumlah hari), *Weekend* (pergantian mingguan pada hari yang dipilih), atau *Monthly* (hari dalam sebulan). Pola rotating shift itu sendiri didefinisikan di [Konfigurasi](/hr-id/functional/v2/employee/configuration).

::: info Setelah 2.4.0: rotasi pada roster
Dibaca dari sumber 2 Desember 2026. Menyimpan rotasi menulis shift untuk setiap hari ke roster, 60 hari ke depan, dan pekerjaan yang berjalan setiap malam pukul 00:10 menjaga jendela itu tetap terisi. Kolom **Current Shift**, **Next Switch**, dan **Next Shift** disegarkan darinya. Rotasi tidak lagi mengubah shift pada Work Information; roster yang menentukan. Menghapus rotasi membersihkan hari-hari mendatangnya. Permintaan shift pada hari yang sama mengalahkan rotasi, dan hari yang ditetapkan planner secara manual mengalahkan keduanya. Pekerjaan lama tiap empat jam yang mengganti shift dinonaktifkan pada sumber ini. Rotating **work type** masih menggunakan pekerjaannya sendiri, tidak berubah.
:::

## **Rotating Work Type Assign**

![Tab Rotating Work Type Assign](media/work-schedules-rotating-work-type.png)

1. Tab-tab
2. Toolbar
3. Daftar

Konsep yang sama untuk work type, seperti "WFO to WFH".

## **Shift Roster**

![Tab Shift Roster dengan Roster Planner](media/work-schedules-shift-roster.png)

1. Tab-tab
2. Toolbar
3. Filter rentang tanggal
4. Roster

**Roster Planner** merencanakan shift dan week-off per hari untuk rentang tanggal. Ia terbuka pada minggu berjalan. Hanya orang dengan izin *change roster* yang dapat merencanakan untuk orang lain. Sisanya hanya melihat bawahan langsungnya. Setiap baris adalah satu orang dan setiap kolom satu hari, dengan nama shift di sel dan **OFF** untuk week-off.

## **Setelah 2.4.0: roster menentukan siapa bekerja kapan**

*Semua bagian ini dibaca dari sumber 2 Desember 2026 (33 perubahan setelah rilis 2.4.0). Workspace demo belum menjalankannya, sehingga tangkapan layar di atas dari sebelum perubahan ini dan planner mungkin sedikit berbeda. Kami belum menjalankan layar-layar ini.*

Pada 2.4.0 roster adalah papan perencanaan di samping data shift yang sebenarnya. Pada sumber terbaru ia **adalah** data shift yang sebenarnya. Untuk setiap orang dan setiap hari, MAX HRMS menghitung satu jawaban: bekerja (pada shift apa, dari jam berapa ke jam berapa, dengan berapa jam minimum), week off, hari libur, atau hari libur mingguan. Ia memilih aturan pertama yang cocok:

1. **Entri roster yang Anda buat manual** (shift atau hari libur) dan diterbitkan. Ia mengalahkan segalanya, bahkan hari libur.
2. **Hari libur** yang berlaku untuk semua orang, atau yang mencantumkan orang tersebut.
3. **Hari libur mingguan** dari Settings → Organization → Weekly Off Days.
4. **Entri roster yang ditulis oleh permintaan shift atau rotasi.**
5. **Shift orang itu sendiri** dari Work Information: jadwalnya untuk hari kerja tersebut. Bila shift tidak memiliki jadwal pada hari kerja itu, hari tersebut adalah week off. Orang tanpa shift sama sekali dihitung bekerja, tanpa shift.

Kehadiran membaca jawaban ini saat seseorang absen masuk atau pulang (shift apa, waktu mulai dan selesai, jam minimum, apakah hari itu night shift, dan apakah hari itu dihitung hari libur untuk lembur), saat catatan kerja harian dibuat, dalam ringkasan dan laporan bulanan, saat hari cuti dihitung, pada angka "expected today" dasbor, dan dalam ringkasan kehadiran yang digunakan payroll. Jadi perubahan yang dibuat pada roster muncul di semuanya.

**Perubahan Roster Planner**

- **Klik sel** untuk mengedit satu orang dan satu hari. Jendela menampilkan apa yang berlaku sekarang (*Current*): hari libur, weekly off, hari libur, atau shift dengan waktunya. Ia juga menampilkan asalnya (*Manual*, *Shift Request*, *Rotating Shift*, atau *Default*), apakah ia *Draft*, dan cuti yang disetujui hari itu.
- Kolomnya adalah **Shift**, **Day off**, **Published**, **Start Time**, **End Time**, **Minimum Working Hours**, dan **Notes**. Centang **Day off** dan shift serta waktu dikosongkan. Tiga kolom waktu untuk hari ketika shift yang Anda pilih tidak memiliki jadwal pada hari kerja itu: saat itu mereka wajib. Bila shift memang memiliki jadwal, biarkan saja dan jadwal yang dipakai.
- **Clear** menghapus entri Anda, dan hari kembali ke aturan berikutnya dalam daftar di atas.
- **Tanggal sebelum hari ini tidak dapat diubah.** Jendela terbuka read-only untuknya.
- **Draft dan Publish.** Entri yang belum diterbitkan adalah draf dan tidak terlihat oleh karyawan maupun kehadiran. **Publish** meminta departemen (atau semua), *From Date*, dan *To Date* opsional, dan membuat draf dalam rentang itu terlihat. Hanya tanggal mulai hari ini dan seterusnya yang diterbitkan.
- **Import Roster** membaca file yang Anda isi dari **Download Roster Template**, untuk *Start Date* dan *End Date*. Jendela hasil menghitung baris *Created*, *Updated*, dan *Skipped*, dan mencantumkan baris *Before today* yang ditinggalkan.
- Filter cepatnya adalah **This Week**, **Next Week**, **Previous Week**, **This Month**, **Next Month**, dan **Previous Month**.

**Siapa yang dapat menggunakannya.** *View roster* membuka planner untuk roster semua orang. *Change roster* mengedit sel dan menerbitkan. *Add roster* mengimpor. Orang tanpa izin hanya melihat roster bawahan langsungnya. Karyawan melihat hari-hari terbitnya di bawah **My Roster**.
