# HR Production Certification - Odoo 15 Custom Module

Modul custom untuk mencatat sertifikat karyawan produksi.
Terintegrasi dengan Manufacturing (MRP) sehingga hanya karyawan yang punya sertifikat valid yang bisa ditugaskan ke Work Center di Manufacturing Order.


## Fitur

- Pencatatan sertifikat karyawan (nama, tanggal berlaku, tanggal kadaluarsa)
- Hubungan sertifikat dengan karyawan (hr.employee) dan Work Center (mrp.workcenter)
- Status otomatis (badge hijau "Berlaku" / merah "Kadaluarsa") berdasarkan tanggal kadaluarsa
- Validasi otomatis di Manufacturing Order saat assign operator
- Hak akses: HR Manager bisa CRUD, user biasa read-only


## Dependensi

- hr
- mrp


## Instalasi

1. Copy folder hr_production_certification ke direktori addons Odoo
2. Restart Odoo
3. Masuk ke Apps, klik Update Apps List
4. Cari "HR Production Certification", klik Install


## Cara Pakai

Demo user yang tersedia:
- Rina Wulandari (login: rina / pw: rina) — HR Manager, full akses ke sertifikat
- Budi Santoso (login: budi / pw: budi) — Staff Operasional, read-only

### 1. Install Modul

- Login sebagai admin
- Buka Apps > Update Apps List
- Cari "HR Production Certification", klik Install

![Install modul](static/descriptions/screenshots/manajer_module.png)

### 2. Login sebagai HR Manager (Rina)

- Login dengan akun rina / rina
- Buka menu Employees > Sertifikasi Produksi > Sertifikat Produksi

![Menu sertifikat](static/descriptions/screenshots/manajer_module_tree.png)

### 3. Buat Sertifikat untuk Budi

- Klik Create
- Isi data:
  - Nama Sertifikat: Sertifikat Operator Mesin CNC
  - Karyawan: Budi Santoso
  - Work Center: (pilih work center yang ada)
  - Tanggal Berlaku: tanggal hari ini
  - Tanggal Kadaluarsa: tanggal di masa depan
- Klik Save

![Form sertifikat](static/descriptions/screenshots/manajer_module_form.png)

### 4. Lihat Daftar Sertifikat (Tree View)

- Kembali ke list, setiap sertifikat memiliki badge status:
  - Hijau "Berlaku" = sertifikat masih aktif
  - Merah "Kadaluarsa" = sertifikat sudah expired
- Baris sertifikat yang kadaluarsa juga ditampilkan dengan teks merah

![Tree view dengan badge status](static/descriptions/screenshots/manajer_module_tree_status.png)

### 5. Test Validasi di Manufacturing Order (Sukses)

- Buka Manufacturing > Manufacturing Orders
- Buat MO baru, isi product, qty, dll
- Isi Work Center dengan work center yang sama seperti di sertifikat Budi
- Isi Operator dengan Budi Santoso
- Klik Save — berhasil karena Budi punya sertifikat valid

![MO berhasil](static/descriptions/screenshots/manajer_mo_success.png)

### 6. Test Validasi di Manufacturing Order (Gagal / ValidationError)

- Buat MO baru
- Isi Work Center dengan work center yang BERBEDA (yang Budi tidak punya sertifikatnya)
- Isi Operator dengan Budi Santoso
- Klik Save — akan muncul ValidationError

![ValidationError](static/descriptions/screenshots/manajer_mo_failed.png)

### 7. Login sebagai Staff Operasional (Budi)

- Logout dari Rina, login dengan akun budi / budi
- Buka Employees > Sertifikasi Produksi > Sertifikat Produksi
- Budi bisa melihat daftar sertifikat (read-only)
- Coba klik Create — tidak bisa / tidak ada tombol Create

![Budi - tree view read-only](static/descriptions/screenshots/staff_module_tree.png)
![Budi - form view read-only](static/descriptions/screenshots/staff_module_form.png)


## Struktur Modul

```
hr_production_certification/
  __init__.py
  __manifest__.py
  models/
    __init__.py
    hr_production_certification.py    - model sertifikat
    mrp_production.py                 - extend MO dengan validasi
  security/
    hr_production_certification_security.xml
    ir.model.access.csv
  views/
    hr_production_certification_views.xml
    mrp_production_views.xml
  data/
    demo_data.xml
  static/
    descriptions/
      screenshots/                    - screenshot dokumentasi
  README.md
```

## Catatan Soal Bahasa

Seluruh string di modul ini (field label, menu, pesan error, deskripsi) ditulis langsung dalam Bahasa Indonesia karena target pengguna adalah perusahaan Indonesia. Pendekatan ini memastikan semua teks tampil konsisten tanpa bergantung pada konfigurasi bahasa Odoo.

## Deploy ke Server Production

Tahapan teknis ini menjelaskan proses deployment dari Development ke Production menggunakan alur Git via CLI, Docker, dan Linux.

### 1. Persiapan Source Code

Pada tahap ini, custom modul yang telah dikembangkan perlu disiapkan agar layak untuk dirilis ke server production:

- Membersihkan kode dari sisa-sisa debugging (seperti `print()`, `_logger.debug()`, atau `pdb.set_trace()`) dan comments yang tidak relevan di modelnya
- Memperbarui nomor versi di dalam file `__manifest__.py` (misalnya menjadi `15.0.1.0.1`) agar sistem Odoo mengenali adanya pembaruan modul
- Melakukan commit dan push source code yang sudah stabil ke repository Git terpusat (GitHub/GitLab)

```bash
git add hr_production_certification/
git commit -m "feat: rilis modul certification v1"
git push origin main
```

### 2. Proses Deploy & Transfer ke Server (Linux)

- Remote login ke server production via SSH

```bash
ssh user@ip_server
```

- Masuk ke direktori addons Odoo, lalu tarik source code terbaru:

**Docker:**
```bash
cd /var/dc/o15/addons/
git pull origin main
```

**Tanpa Docker (Odoo native):**
```bash
cd /opt/odoo/extra-addons/
git pull origin main
```

### 3. Testing Sebelum Deploy

Sebelum modul dirilis ke production, jalankan unit test bawaan Odoo untuk memastikan modul tidak merusak fungsionalitas yang sudah ada:

**Docker:**
```bash
docker compose exec web odoo -d nama_database --test-enable --log-level=test -u hr_production_certification --stop-after-init
```

**Tanpa Docker:**
```bash
odoo -d nama_database --test-enable --log-level=test -u hr_production_certification --stop-after-init
```

Setelah unit test lolos, modul di-deploy ke environment Staging/UAT terlebih dahulu. Di environment ini, QA atau Key User dari tim operasional melakukan User Acceptance Test (UAT) untuk memvalidasi bahwa fitur sesuai kebutuhan bisnis sebelum dilanjutkan ke production.

### 4. Backup Database

Sebelum menyentuh database production, pastikan ada backup.

**Docker:**
```bash
docker compose exec db pg_dump -U odoo -F c -f /var/lib/postgresql/data/backup_sebelum_deploy.dump nama_database
```

**Tanpa Docker:**
```bash
pg_dump -U odoo -h localhost -F c -f /tmp/backup_sebelum_deploy.dump nama_database
```

### 5. Update Modul ke Database Production

Setelah kode terbaru masuk ke direktori addons server, beri tahu engine Odoo untuk membaca ulang dan menginstall/mengupdate modul:

**Docker:**
```bash
docker compose exec web odoo -d nama_database -u hr_production_certification --stop-after-init
docker compose restart web
```

**Tanpa Docker:**
```bash
odoo -d nama_database -u hr_production_certification --stop-after-init
sudo systemctl restart odoo
```

Atau lewat UI: Apps > Update Apps List > cari modul > Upgrade

### 6. Meminimalkan Risiko Error & Downtime

- **Test Environment (Staging):** Pastikan seluruh langkah (1-5) dicoba dulu di environment duplikat (server staging/lokal) sebelum dieksekusi di server Live/Production.

- **Maintenance Window:** Lakukan restart service di luar jam kerja aktif user (misal malam hari), karena proses restart akan memutus koneksi selama ~5-10 detik.

- **Siapkan Skema Rollback:** Jika setelah di-update muncul Error 500, kembalikan state kode segera (`git checkout HEAD~1` di server) dan kembalikan database menggunakan `pg_restore`:

  **Docker:**
  ```bash
  docker compose exec db pg_restore -U odoo -d nama_database --clean /var/lib/postgresql/data/backup_sebelum_deploy.dump
  ```

  **Tanpa Docker:**
  ```bash
  pg_restore -U odoo -h localhost -d nama_database --clean /tmp/backup_sebelum_deploy.dump
  ```

- **Pantau Log secara Real-Time:** Begitu service direstart, langsung pantau log untuk memastikan tidak ada error traceback.

  **Docker:**
  ```bash
  docker compose logs -f web
  ```

  **Tanpa Docker:**
  ```bash
  tail -f /var/log/odoo/odoo-server.log
  ```

- **Blue/Green Deployment (Opsional, untuk zero-downtime):**

  Untuk menghilangkan downtime sepenuhnya saat proses deploy, dapat digunakan strategi Blue/Green Deployment dengan Docker dan Nginx sebagai reverse proxy / load balancer.

  Kedua container (Blue dan Green) menggunakan database PostgreSQL yang sama. Yang berbeda hanya kode Python/addons yang berjalan di masing-masing container. Karena database-nya satu, tidak ada masalah sinkronisasi data. Data yang ditulis oleh user di container Blue langsung bisa dibaca oleh container Green.

  Konsepnya: dua versi container Odoo dijalankan secara bersamaan:
  - "Blue" = container yang sedang aktif melayani user (versi lama)
  - "Green" = container baru dengan modul yang sudah diupdate

  Alurnya:
  1. Container Blue tetap berjalan dan melayani traffic user seperti biasa
  2. Jalankan container Green baru (misal `docker compose up -d web-green`) dengan kode modul terbaru, lalu jalankan update modul di container Green ini
  3. Setelah container Green sudah selesai update dan berjalan normal (cek via log), ubah konfigurasi Nginx agar mengarahkan traffic dari container Blue ke container Green
  4. Reload Nginx (`nginx -s reload`) — proses ini instan dan tidak memutus koneksi user
  5. Container Blue yang sudah tidak menerima traffic bisa dimatikan

  Jika ternyata container Green bermasalah, tinggal arahkan Nginx kembali ke container Blue yang masih utuh. Tidak ada data yang rusak, tidak ada downtime.
