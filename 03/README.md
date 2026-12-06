# Sertifikat 03 — YugabyteDB Managed Basics

<p align="justify">Laporan ini mendokumentasikan proses penyelesaian sertifikasi <strong>YugabyteDB Managed Basics</strong> dari <strong>YugabyteDB University</strong>. Praktik mencakup pembuatan klaster <em>YugabyteDB Managed Free</em>, penyiapan akses jaringan dan <em>CA certificate</em>, pembuatan database melalui <strong>YugabyteDB Managed Shell</strong>, serta koneksi dan eksekusi SQL script menggunakan <strong>pgAdmin 4</strong>.</p>

## 📋 Informasi Sertifikasi

| Komponen       | Keterangan                                                                                  |
| -------------- | ------------------------------------------------------------------------------------------- |
| Peserta        | Muhammad Rezky Ayyriel Ramadhan                                                             |
| Penyelenggara  | YugabyteDB University                                                                       |
| Topik          | YugabyteDB Managed Basics                                                                   |
| Level          | Practitioner                                                                                |
| Tanggal terbit | 6 Desember 2026                                                                             |
| Berlaku hingga | 5 Desember 2028                                                                             |
| ID Kredensial  | `770a39af-5727-401d-9c3f-37728e1b6628`                                                      |
| Verifikasi     | [credential.net](https://www.credential.net/770a39af-5727-401d-9c3f-37728e1b6628#acc.yvznVTF1) |

---

<a id="ringkasan"></a>

## 📌 Ringkasan

<p align="justify">Sertifikasi ini memperkenalkan <strong>YugabyteDB Managed</strong> sebagai layanan database terkelola (<em>Database as a Service</em>). Peserta membuat klaster gratis di cloud, mengatur akses jaringan, dan mengunduh <em>CA certificate</em> untuk koneksi TLS. Praktik dilanjutkan dengan pembuatan database <code>ybdemo</code> melalui <strong>YugabyteDB Managed Shell</strong>, registrasi server pada <strong>pgAdmin 4</strong>, serta eksekusi SQL script untuk membuat tabel <code>products</code>, mengisi data, dan memverifikasi hasilnya. Rangkaian ini menunjukkan bahwa YSQL pada YugabyteDB Managed kompatibel dengan PostgreSQL.</p>

---

<a id="tujuan"></a>

## 🎯 Tujuan Pembelajaran

Setelah menyelesaikan praktik ini, peserta mampu:

- Membuat dan mengelola klaster YugabyteDB Managed Free melalui konsol cloud.
- Mengatur <em>IP allow list</em> dan menggunakan <em>CA certificate</em> untuk koneksi aman.
- Membuat database melalui YugabyteDB Managed Shell.
- Menghubungkan pgAdmin 4 ke klaster YugabyteDB Managed.
- Menjalankan SQL script untuk membuat tabel, mengisi data, dan melakukan verifikasi.
- Memahami kompatibilitas YSQL dengan PostgreSQL.

---

<a id="lingkungan"></a>

## 🧰 Prasyarat

Prasyarat yang perlu disiapkan:

- Akun YugabyteDB Managed (dapat mendaftar melalui LinkedIn, GitHub, Google, atau email).
- Browser untuk mengakses konsol YugabyteDB Managed.
- **pgAdmin 4** yang sudah terpasang.
- File **CA certificate** klaster yang sudah diunduh.
- Alamat IP komputer yang terdaftar pada <em>IP allow list</em> klaster.

---

<a id="daftar-isi"></a>

## 🗂️ Daftar Isi

1. [Lab 1 — Membuat Klaster YugabyteDB Managed Free](#lab-1)
2. [Lab 2 — Menyiapkan Network Access dan CA Certificate](#lab-2)
3. [Lab 3 — Membuat Database via Managed Shell](#lab-3)
4. [Lab 4 — Menyiapkan pgAdmin 4](#lab-4)
5. [Lab 5 — Menghubungkan pgAdmin ke Klaster Managed](#lab-5)
6. [Lab 6 — Membuat Tabel dan Data via SQL Script](#lab-6)
7. [Lab 7 — Verifikasi dan Kompatibilitas PostgreSQL](#lab-7)
8. [Sertifikat](#sertifikat)
9. [Kesimpulan](#kesimpulan)
10. [Referensi](#referensi)

---

## ⏩ Langkah-Langkah Sertifikasi

<a id="lab-1"></a>

### Lab 1 — Membuat Klaster YugabyteDB Managed Free

<p align="justify">Masuk ke <a href="https://cloud.yugabyte.com">cloud.yugabyte.com</a>, lalu pada halaman <strong>Getting Started</strong> pilih <strong>Create a free cluster</strong>. Ikuti wizard pembuatan klaster dengan pengaturan berikut.</p>

| Pengaturan     | Nilai                        |
| -------------- | ---------------------------- |
| Jenis klaster  | YugabyteDB Managed Free      |
| Penyedia cloud | AWS                          |
| Nama klaster   | `cluster-1`                  |
| Region         | `us-west-2` (atau terdekat)  |

<p align="justify">Setelah memilih jenis klaster dan penyedia, pilih region, lalu atur kredensial database. Gunakan kredensial default atau tentukan sendiri, kemudian pilih <strong>Download credentials</strong> dan simpan file <code>cluster-1 credentials.txt</code>. Terakhir, pilih <strong>Create Cluster</strong> dan tunggu hingga status klaster menjadi <strong>Active</strong>.</p>

<p align="justify">File kredensial berisi informasi yang diperlukan saat koneksi, antara lain host, port, nama database, username, dan password. Simpan file tersebut di lokasi yang aman.</p>

---

<a id="lab-2"></a>

### Lab 2 — Menyiapkan Network Access dan CA Certificate

<p align="justify">Klaster YugabyteDB Managed menggunakan TLS, sehingga komputer yang akan terhubung harus diizinkan dan memiliki <em>CA certificate</em>. Pada halaman klaster, buka <strong>Settings → Network Access</strong>, lalu tambahkan alamat IP publik komputer Anda ke <em>IP allow list</em>. Untuk praktik, satu alamat IP komputer sudah cukup; hindari membuka akses ke seluruh internet pada lingkungan produksi.</p>

<p align="justify">Selanjutnya buka <strong>Connect</strong>, pilih <strong>Connect to your Application</strong> atau <strong>YugabyteDB Client Shell</strong>, lalu pilih <strong>Download CA Cert</strong>. Simpan file tersebut, misalnya sebagai <code>root.crt</code>.</p>

<p align="justify">Verifikasi file CA certificate melalui terminal:</p>

```bash
ls -l ~/certs/root.crt
openssl x509 -in ~/certs/root.crt -noout -subject -dates
```

<p align="justify">Perintah tersebut menampilkan subjek dan masa berlaku sertifikat. Jika file tidak ditemukan, periksa kembali lokasi unduhan dan sesuaikan path pada langkah koneksi berikutnya.</p>

---

<a id="lab-3"></a>

### Lab 3 — Membuat Database via Managed Shell

<p align="justify">YugabyteDB Managed menyediakan <strong>Managed Shell</strong> berbasis browser sehingga Anda tidak perlu memasang client secara lokal. Pada halaman klaster, pilih <strong>Connect → Cloud Shell</strong>, lalu jalankan shell tersebut. Shell akan terbuka dengan <code>ysqlsh</code> yang sudah terhubung ke database default <code>yugabyte</code> sebagai user <code>admin</code>.</p>

<p align="justify">Buat database baru bernama <code>ybdemo</code>, lalu beralih ke database tersebut:</p>

```sql
CREATE DATABASE ybdemo;
\c ybdemo
```

<p align="justify">Pastikan database aktif dengan perintah berikut:</p>

```sql
SELECT current_database();
```

<p align="justify">Hasil yang diharapkan adalah <code>ybdemo</code>. Jika database sudah pernah dibuat, gunakan <code>DROP DATABASE IF EXISTS ybdemo;</code> sebelum membuatnya kembali.</p>

---

<a id="lab-4"></a>

### Lab 4 — Menyiapkan pgAdmin 4

<p align="justify">Unduh dan pasang <strong>pgAdmin 4</strong> dari <a href="https://www.pgadmin.org/download/">pgadmin.org/download</a> sesuai sistem operasi yang digunakan. Setelah aplikasi dijalankan, Anda akan diminta membuat <em>master password</em> untuk mengamankan kredensial server yang disimpan pgAdmin.</p>

<p align="justify">pgAdmin 4 umumnya sudah menyertakan driver PostgreSQL yang diperlukan. Jika koneksi gagal karena driver tidak ditemukan, pasang <em>PostgreSQL JDBC driver</em> dari <a href="https://jdbc.postgresql.org/download/">jdbc.postgresql.org</a>. Setelah aplikasi siap, lanjutkan ke registrasi server pada lab berikutnya.</p>

---

<a id="lab-5"></a>

### Lab 5 — Menghubungkan pgAdmin ke Klaster Managed

<p align="justify">Pada panel kiri pgAdmin, klik kanan <strong>Servers → Register → Server</strong>, lalu isi tab <strong>General</strong> dan <strong>Connection</strong> sebagai berikut.</p>

| Tab        | Isian                                                                 |
| ---------- | --------------------------------------------------------------------- |
| General    | Name: `YugabyteDB Managed`                                            |
| Connection | Host: hostname klaster dari halaman <strong>Settings → Infrastructure</strong> |
| Connection | Port: `5433`                                                          |
| Connection | Maintenance database: `yugabyte`                                       |
| Connection | Username: `admin`                                                     |
| Connection | Password: password dari file `cluster-1 credentials.txt`              |

<p align="justify">Selanjutnya buka tab <strong>SSL</strong> dan atur:</p>

| Isian             | Nilai                              |
| ----------------- | ---------------------------------- |
| SSL mode          | `verify-full`                      |
| Root certificate  | path ke file `root.crt`            |

<p align="justify">Pilih <strong>Save</strong>. Jika koneksi berhasil, server akan muncul di panel kiri dan daftar database dapat diperluas. Bila koneksi gagal, periksa kembali <em>IP allow list</em>, hostname, password, dan path CA certificate.</p>

<p align="justify">Sebagai pembanding, koneksi yang sama dapat diuji melalui terminal menggunakan <code>psql</code>:</p>

```bash
psql "host=<HOST_CLUSTER> port=5433 user=admin dbname=yugabyte \
sslmode=verify-full sslrootcert=$HOME/certs/root.crt"
```

<p align="justify">Ganti <code>&lt;HOST_CLUSTER&gt;</code> dengan hostname klaster Anda. Jika berhasil, prompt <code>yugabyte=#</code> akan muncul.</p>

---

<a id="lab-6"></a>

### Lab 6 — Membuat Tabel dan Data via SQL Script

<p align="justify">Pada panel pgAdmin, perluas <strong>Databases → ybdemo</strong>, lalu buka <strong>Query Tool</strong>. Jalankan script berikut untuk membuat tabel <code>products</code>, mengisi data sampel, dan menampilkan hasilnya.</p>

```sql
DROP TABLE IF EXISTS products;

CREATE TABLE products (
  id         bigserial PRIMARY KEY,
  name       text NOT NULL,
  category   text,
  price      numeric(10,2),
  created_at timestamptz DEFAULT now()
);

INSERT INTO products (name, category, price) VALUES
  ('Rustic Paper Wallet', 'Gizmo', 29.46),
  ('Small Marble Shoes', 'Doohickey', 70.08),
  ('Synergistic Granite Chair', 'Doohickey', 35.39),
  ('Enormous Marble Wallet', 'Gadget', 82.75);

SELECT * FROM products ORDER BY id;
```

<p align="justify">Script di atas menggunakan tipe data dan sintaks PostgreSQL, sehingga dapat dijalankan langsung pada YSQL. Simpan script melalui <strong>File → Save</strong> dengan nama <code>01_create_products.sql</code> agar dapat dijalankan ulang.</p>

---

<a id="lab-7"></a>

### Lab 7 — Verifikasi dan Kompatibilitas PostgreSQL

<p align="justify">Masih di Query Tool, jalankan query verifikasi berikut:</p>

```sql
SELECT count(*) AS total_products FROM products;
SELECT version();
```

<p align="justify">Query pertama menampilkan jumlah baris pada tabel <code>products</code>, sedangkan query kedua menampilkan versi server. Output <code>version()</code> memuat keterangan PostgreSQL dengan akhiran <code>-YB</code>, yang menunjukkan bahwa YSQL berjalan di atas basis kode PostgreSQL.</p>

<p align="justify">Verifikasi juga dapat dilakukan melalui Managed Shell:</p>

```sql
\dt
\d products
```

<p align="justify">Perintah <code>\dt</code> menampilkan daftar tabel, sedangkan <code>\d products</code> menampilkan struktur tabel beserta indeks dan tipe datanya.</p>

---

<a id="sertifikat"></a>

## 🏅 Sertifikat

<p align="justify">Setelah seluruh rangkaian praktik dan ujian diselesaikan, sertifikat dapat diakses melalui halaman <strong>My Certificates</strong> pada akun YugabyteDB University. Sertifikat yang diperoleh adalah <strong>Practitioner: YugabyteDB Managed Basics</strong>, diterbitkan pada 6 Desember 2026 dan berlaku hingga 5 Desember 2028.</p>

<p align="center">
  <img src="images/01_Certificate.png" width="700" alt="Halaman kredensial Practitioner: YugabyteDB Managed Basics">
  <br>
  <em>Gambar 1. Halaman kredensial <strong>Practitioner: YugabyteDB Managed Basics</strong>.</em>
</p>

<p align="justify">Kredensial juga menampilkan wallet pass yang memuat nama pemilik, tanggal terbit, masa berlaku, dan ID kredensial. Kredensial dapat diverifikasi melalui halaman Accredible pada tautan di bawah.</p>

<p align="center">
  <img src="images/02_Certificate.png" width="700" alt="Pratinjau wallet pass kredensial YugabyteDB Managed Basics">
  <br>
  <em>Gambar 2. Pratinjau wallet pass kredensial dengan tanggal terbit, masa berlaku, dan ID kredensial.</em>
</p>

### Tautan Kredensial

- **Verifikasi kredensial:** [credential.net](https://www.credential.net/770a39af-5727-401d-9c3f-37728e1b6628#acc.yvznVTF1)
- **LinkedIn:** [https://lnkd.in/geJaVc3U](https://lnkd.in/geJaVc3U)

---

<a id="kesimpulan"></a>

## ✅ Kesimpulan

<p align="justify">Melalui sertifikasi ini, praktik pengelolaan database terkelola menggunakan YugabyteDB Managed berhasil diselesaikan. Klaster <code>cluster-1</code> dibuat pada penyedia AWS, akses jaringan diatur melalui <em>IP allow list</em>, dan CA certificate digunakan untuk koneksi TLS. Database <code>ybdemo</code> berhasil dibuat melalui YugabyteDB Managed Shell, kemudian pgAdmin 4 digunakan untuk terhubung dan menjalankan SQL script pembuatan tabel <code>products</code> beserta data sampel. Verifikasi melalui <code>count(*)</code>, <code>version()</code>, <code>\dt</code>, dan <code>\d products</code> menunjukkan bahwa data tersimpan dengan baik dan YSQL kompatibel dengan PostgreSQL. Dengan demikian, tujuan pembelajaran YugabyteDB Managed Basics telah tercapai.</p>

---

<a id="referensi"></a>

## 📚 Referensi

- [YugabyteDB Managed Basics — YugabyteDB University](https://university.yugabyte.com/courses/yugabytedb-managed-basics)
- [Connect using Cloud Shell](https://docs.yugabyte.com/stable/yugabyte-cloud/cloud-connect/connect-cloud-shell/)
- [Connect via client shells](https://docs.yugabyte.com/stable/yugabyte-cloud/cloud-connect/connect-client-shell/)
- [Use pgAdmin with YugabyteDB YSQL](https://docs.yugabyte.com/stable/integrations/tools/pgadmin/)
- [GUI clients](https://docs.yugabyte.com/stable/integrations/tools/)

<p align="justify"><em>Catatan: langkah-langkah disusun berdasarkan silabus publik kursus dan dokumentasi resmi Yugabyte. Nilai seperti hostname, password, dan path CA certificate perlu disesuaikan dengan klaster masing-masing.</em></p>
