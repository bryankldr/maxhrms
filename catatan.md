Backend setup selesai dan terverifikasi. Status akhir:

Yang sudah jalan:

venv di horilla-hr-2.4.0/ — semua requirements terinstall (Django 5.2.20, pip check bersih)
.env — SQLite untuk dev lokal, ALLOWED_HOSTS sudah include 10.0.2.2 (alamat host dari emulator Android), TIME_ZONE=Asia/Jakarta
migrate — semua migration applied, 13 theme default terbuat
compilemessages + collectstatic — selesai
runserver sedang berjalan di 0.0.0.0:8000 (background)
Verifikasi endpoint:

GET /health/ → {"status":"ok","product":"horilla","api":1} — lolos probe app (api: 1 = minimum contract yang diterima)
/api/v1/auth/login/ → 405 (ada, POST-only) — versi API v1 termount
Langkah terakhir di sisi kamu:

Buka http://localhost:8000 di browser → halaman sign-in menampilkan tombol Initialize Database → masukkan DB_INIT_PASSWORD = dev-init-password-change-in-production → buat admin pertama.
Di app mobile (emulator), isi server: http://10.0.2.2:8000 — http:// diterima karena 10.0.2.2 IP privat. Login pakai akun admin tadi.
Opsional: run_scheduler untuk background jobs — untuk dev bisa diskip.
Catatan: runserver saya jalankan di background session ini — kalau session berakhir, server mati. Untuk pemakaian rutin jalankan sendiri: venv/bin/python manage.py runserver dari folder backend.









Berikut cara menjalankannya dari terminal:

Backend (Django)


bash
cd ~/PROYEK_2026/HRM/HRM_BACKEND/horilla-hr-2.4.0
 
# Jalankan server (port 8000)
venv/bin/python manage.py runserver 0.0.0.0:8000
atau aktifkan venv dulu supaya bisa pakai python/pip langsung:



bash
cd ~/PROYEK_2026/HRM/HRM_BACKEND/horilla-hr-2.4.0
source venv/bin/activate
python manage.py runserver 0.0.0.0:8000
Opsional — scheduler untuk background jobs (payslip otomatis, reminder, dll), di terminal terpisah:




bash
python manage.py run_scheduler
Akses web: http://localhost:8000 — pertama kali akan muncul tombol Initialize Database, password-nya dev-init-password-change-in-production (dari .env).

Mobile (Flutter)


bash
cd ~/PROYEK_2026/HRM/HRM_MOBILE/horilla-hr-mobile-master/horilla_mobile
 
# Run di emulator/device yang sedang nyala
flutter run
 
# Build APK debug
flutter build apk --debug
# hasil: build/app/outputs/flutter-apk/app-debug.apk
Di app, isi server: http://10.0.2.2:8000 (untuk emulator Android — 10.0.2.2 = localhost PC). Kalau pakai device fisik satu WiFi, pakai http://<IP-PC>:8000.

Catatan: runserver yang saya jalankan tadi masih aktif di background — kalau mau pakai punya kamu sendiri, hentikan dulu session saya atau biarkan (port 8000 akan bentrok kalau dua-duanya jalan).