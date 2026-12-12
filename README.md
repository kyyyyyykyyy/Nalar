<!-- ====================================================================== -->
<!-- NALAR — HYBRID EDGE-CLOUD AI REASONING STUDIO                          -->
<!-- README EDITION: SIGNATURE / ELEGANT / SECURITY-AWARE                       -->
<!-- Simpan file ini sebagai README.md di direktori utama repositori.        -->
<!-- ====================================================================== -->

<div align="center">

<!-- Elegant animated header: one restrained animation is enough. -->
<img
  src="https://capsule-render.vercel.app/api?type=waving&color=0:050816,45:101b35,100:1d4ed8&height=230&section=header&text=NALAR&fontSize=76&fontColor=f8fafc&fontAlignY=38&animation=fadeIn&desc=HYBRID%20EDGE-CLOUD%20AI%20REASONING%20STUDIO&descAlignY=60&descSize=16"
  width="100%"
  alt="NALAR — Hybrid Edge-Cloud AI Reasoning Studio"
/>

<br />

<!-- Subtle typing animation: slow, readable, and intentionally non-flashing. -->
<a href="https://github.com/kyyyyyykyyy">
  <img
    src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=500&size=16&duration=3800&pause=1700&color=93C5FD&center=true&vCenter=true&repeat=true&width=820&height=58&lines=Local+Intelligence.+Cloud+Reasoning.;Privacy-Aware+Processing+%7C+Semantic+Memory+%7C+3D+Interface;A+modular+AI+workspace+built+for+reasoning."
    alt="NALAR project tagline"
  />
</a>

<br />

<!-- Compact badges for a cleaner visual hierarchy. -->
<img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
<img src="https://img.shields.io/badge/FastAPI-Async_API-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI" />
<img src="https://img.shields.io/badge/PyTorch-CUDA%20%7C%20CPU-EE4C2C?style=flat-square&logo=pytorch&logoColor=white" alt="PyTorch" />
<img src="https://img.shields.io/badge/DistilBERT-Local_Router-FFD21E?style=flat-square&logo=huggingface&logoColor=black" alt="DistilBERT" />
<img src="https://img.shields.io/badge/Gemini-Cloud_Reasoning-4285F4?style=flat-square&logo=googlegemini&logoColor=white" alt="Gemini" />
<img src="https://img.shields.io/badge/Three.js-3D_Interface-111827?style=flat-square&logo=threedotjs&logoColor=white" alt="Three.js" />
<img src="https://img.shields.io/badge/LanceDB-Semantic_Memory-7C3AED?style=flat-square" alt="LanceDB" />
<img src="https://img.shields.io/badge/SQLite-WAL-003B57?style=flat-square&logo=sqlite&logoColor=white" alt="SQLite" />
<img src="https://img.shields.io/badge/Tests-Pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white" alt="Pytest" />

<br /><br />

**Local Intelligence · Contextual Memory · Cloud Reasoning**

<sub>DESIGNED FOR CLARITY · BUILT FOR MODULARITY · DOCUMENTED WITH CARE</sub>

<br />

[Overview](#-overview) ·
[Features](#-core-capabilities) ·
[Architecture](#-system-architecture) ·
[Technology](#-technology-stack) ·
[Installation](#-installation) ·
[Configuration](#-configuration) ·
[API](#-api-reference) ·
[Limitations](#-limitations--considerations)

</div>

---

## 🧠 Overview

**NALAR** adalah studio penalaran kecerdasan buatan yang menggunakan pendekatan **Hybrid Edge-Cloud**. Sistem ini membagi pekerjaan antara proses lokal dan layanan cloud agar tahap awal pemrosesan dapat dilakukan di perangkat pengguna, sementara tugas penalaran utama dapat memanfaatkan kemampuan model cloud.

NALAR tidak dirancang sebagai antarmuka chat biasa. Sistem ini menggabungkan beberapa lapisan yang saling melengkapi: pemeriksaan dan ekstraksi berkas, penyaringan informasi sensitif, klasifikasi domain permintaan, pencarian memori semantik, orkestrasi model AI, penyimpanan riwayat, serta antarmuka web interaktif berbasis 3D.

Pada alur yang dijelaskan dalam proyek ini, permintaan pengguna terlebih dahulu melewati lapisan lokal. **File Guard** menangani pemeriksaan dan ekstraksi berkas, sedangkan **PII Sanitizer** membantu menyamarkan pola informasi pribadi. **Smart Router** berbasis DistilBERT mengidentifikasi kategori permintaan seperti `code`, `math`, `paper`, dan `general`. Sistem kemudian dapat mengambil konteks relevan dari **LanceDB** sebelum permintaan diteruskan ke **Reasoning Engine** yang terhubung dengan **Gemini API**.

Hasil pemrosesan ditampilkan melalui antarmuka web dan dapat dialirkan secara bertahap menggunakan **Server-Sent Events (SSE)**. Riwayat percakapan, metrik, serta umpan balik disimpan melalui SQLite, sedangkan memori semantik dikelola melalui LanceDB.

> **Prinsip utama NALAR:** proses awal secara lokal, gunakan konteks yang relevan, teruskan permintaan ke mesin penalaran yang sesuai, lalu simpan informasi operasional yang dibutuhkan untuk evaluasi dan kesinambungan sesi.

### Project at a glance

| Area | Komponen | Tanggung jawab |
| :--- | :--- | :--- |
| User Interface | HTML, CSS, JavaScript, Three.js | Antarmuka percakapan dan visualisasi neural 3D. |
| API Layer | FastAPI, Uvicorn, Pydantic | Menyediakan endpoint aplikasi dan mengatur aliran request/response. |
| Input Protection | File Guard, PII Sanitizer | Memeriksa berkas dan menyamarkan pola data sensitif. |
| Local Intelligence | DistilBERT, PyTorch, CUDA | Mengklasifikasikan domain dan intent permintaan secara lokal. |
| Semantic Context | Sentence-Transformers, LanceDB | Membentuk embedding dan mencari konteks semantik. |
| Reasoning | Google GenAI SDK, Gemini API | Menangani penalaran utama dan kebutuhan generasi berbasis cloud. |
| Persistence | SQLite WAL, SHA-256 audit chain | Menyimpan sesi, pesan, metrik, feedback, dan jejak audit. |
| Experimentation | PyTorch, DPO data pipeline, DKT | Menyediakan fondasi evaluasi dan eksperimen pembelajaran mesin. |

---

## ✨ Core Capabilities

### 1. Local CUDA Smart Domain Router

NALAR memiliki lapisan klasifikasi lokal yang dirancang untuk mengenali jenis permintaan sebelum permintaan memasuki proses penalaran utama.

**Fine-Tuned DistilBERT** digunakan untuk mengklasifikasikan domain permintaan ke dalam kategori berikut:

| Domain | Fokus permintaan |
| :--- | :--- |
| `code` | Pemrograman, pembacaan kode, debugging, dan pembahasan struktur program. |
| `math` | Perhitungan, rumus, pembuktian, dan penalaran matematis. |
| `paper` | Pembahasan dokumen ilmiah, materi penelitian, dan konteks akademik. |
| `general` | Pertanyaan umum dan permintaan yang tidak masuk kategori khusus di atas. |

Router lokal juga dirancang untuk menghasilkan **confidence score** sebagai gambaran tingkat keyakinan klasifikasi. Model dapat memanfaatkan akselerasi NVIDIA CUDA ketika lingkungan mendukungnya. Jika model fine-tuned belum tersedia, proyek menyediakan **heuristic fallback router** agar aplikasi tetap memiliki jalur klasifikasi alternatif.

**Manfaat utama:** klasifikasi awal dilakukan di sisi lokal sehingga sistem dapat menentukan konteks domain sebelum memulai proses penalaran utama.

### 2. PII Sanitizer & Tamper-Evident Audit Chain

Lapisan keamanan NALAR mencakup dua fungsi yang berbeda.

- **PII Sanitizer** membantu mendeteksi dan menyamarkan pola informasi sensitif seperti alamat email, nomor telepon, dan kredensial sebelum permintaan diteruskan keluar dari mesin lokal.
- **Audit Logger** mencatat aktivitas ke berkas `audit_chain.jsonl` menggunakan mekanisme hash SHA-256 berantai untuk membantu mendeteksi perubahan pada catatan audit.

Penyamaran informasi sensitif dan pencatatan audit bukan pengganti pengamanan kredensial, kontrol akses, atau kebijakan retensi data. Pengguna tetap perlu menjaga isi dokumen yang diunggah dan tidak memasukkan rahasia yang tidak diperlukan.

### 3. Universal Document & Code Parser

NALAR menyediakan lapisan **File Guard** untuk memeriksa dan mengekstrak konten dari beberapa jenis berkas. Proyek yang didokumentasikan mendukung penanganan berkas berikut:

| Jenis | Format yang dicantumkan |
| :--- | :--- |
| Dokumen | `.docx`, `.pdf` |
| Presentasi | `.pptx` |
| Spreadsheet | `.xlsx` |
| Arsip | `.zip` |
| Kode sumber | Berbagai berkas bahasa pemrograman |
| Visual | Gambar |

Antarmuka mendukung alur pemilihan atau *drag-and-drop* berkas. Setelah diterima, berkas melewati proses validasi dan ekstraksi oleh lapisan File Guard sebelum konteksnya dipakai pada alur analisis.

**Catatan:** dukungan format tidak berarti semua konten dari setiap berkas pasti dapat diekstrak dengan sempurna. Hasil ekstraksi dapat dipengaruhi struktur dokumen, ukuran, format internal, dan kualitas kontennya.

### 4. Dual-Layer Memory: SQLite WAL + LanceDB

NALAR memisahkan penyimpanan data operasional dari pencarian konteks semantik.

**SQLite dengan Write-Ahead Logging (WAL)** digunakan untuk menyimpan informasi terstruktur, antara lain:

- Riwayat sesi percakapan.
- Pesan yang terkait dengan sesi.
- Metrik latensi dan penggunaan.
- Umpan balik atau penilaian respons.

**LanceDB** digunakan sebagai penyimpanan vektor untuk pencarian memori semantik. Embedding dibuat menggunakan model **`BAAI/bge-small-en-v1.5`** melalui Sentence-Transformers.

Pemisahan tersebut memungkinkan data percakapan dan telemetri dikelola secara relasional, sementara pencarian berdasarkan kemiripan makna dilakukan melalui indeks vektor.

### 5. Adaptive Interactive Quiz Generator

NALAR menyediakan generator kuis yang dapat menggunakan topik bebas atau konteks sesi percakapan aktif sebagai bahan pembentukan pertanyaan.

Kemampuan yang dicantumkan dalam proyek meliputi:

- Pembuatan kuis pilihan ganda.
- Penyesuaian tingkat kesulitan secara adaptif.
- Penilaian jawaban secara langsung pada antarmuka.
- Penyajian pembahasan untuk membantu pengguna memahami jawaban.

Fitur ini mengubah materi diskusi menjadi sarana evaluasi pemahaman, bukan sekadar menghasilkan jawaban percakapan.

### 6. 3D Neural Studio Interface

Antarmuka NALAR dibangun sebagai aplikasi web dengan tampilan gelap dan visualisasi inti neural 3D interaktif menggunakan **Three.js**.

Komponen frontend yang tercantum dalam proyek meliputi:

- **Three.js r128** untuk visualisasi 3D.
- **Tailwind CSS melalui CDN** untuk styling antarmuka.
- **Marked.js** untuk rendering Markdown.
- **KaTeX** untuk menampilkan notasi matematika dan LaTeX.
- **Highlight.js** untuk pewarnaan sintaks kode.

Frontend didokumentasikan dalam satu berkas utama, yaitu `frontend/index.html`, sehingga proyek tidak membutuhkan proses bundling frontend berbasis `node_modules` pada konfigurasi yang dijelaskan.

### 7. ML Lab: DPO & Deep Knowledge Tracing

Direktori `ml_lab/` menyediakan fondasi eksperimen machine learning yang terpisah dari alur aplikasi utama.

| Modul | Peran |
| :--- | :--- |
| `dpo_self_learn.py` | Membentuk pasangan data preferensi `chosen` dan `rejected` dari feedback yang tersimpan. |
| `evaluate_router.py` | Mengevaluasi akurasi dan latensi Smart Router. |
| `train_dkt.py` | Melatih model LSTM untuk Deep Knowledge Tracing menggunakan PyTorch. |

Pipeline DPO berfokus pada penyusunan data preferensi untuk eksperimen **Direct Preference Optimization**. Modul DKT menyediakan eksperimen untuk memetakan perkembangan penguasaan materi berdasarkan urutan interaksi atau evaluasi.

**Penting:** keberadaan pipeline DPO dan DKT tidak otomatis berarti model utama melakukan pembaruan bobot secara langsung setelah setiap percakapan. Proses pelatihan, evaluasi, dan penerapan model tetap merupakan tahapan eksperimen tersendiri.

---

## 🏗️ System Architecture

Arsitektur NALAR menerapkan pembagian tanggung jawab antara antarmuka pengguna, pemrosesan lokal, layanan penalaran cloud, dan lapisan penyimpanan.

### High-level architecture

```mermaid
flowchart TD
    USER["Pengguna"] --> UI["3D Web Interface<br/>HTML · CSS · JavaScript · Three.js"]
    UI --> API["FastAPI Application"]
    API --> GUARD["File Guard<br/>Validation & Extraction"]
    GUARD --> SAN["PII Sanitizer<br/>Local Redaction"]
    SAN --> ROUTER["Local Smart Router<br/>Fine-Tuned DistilBERT"]
    ROUTER --> MEMORY["Semantic Memory<br/>LanceDB + bge-small"]
    MEMORY --> ENGINE["Reasoning Engine"]
    ENGINE --> GEMINI["Gemini API<br/>Cloud Reasoning"]
    GEMINI --> STREAM["SSE Response Stream"]
    STREAM --> UI
    ENGINE --> SQLITE["SQLite WAL<br/>Sessions · Messages · Metrics"]
    ENGINE --> AUDIT["SHA-256 Audit Chain"]
    SQLITE --> MLLAB["ML Lab<br/>DPO Data · Router Evaluation · DKT"]
```

### Request lifecycle

Secara konseptual, satu permintaan berjalan melalui tahapan berikut.

**Tahap 1 — Input pengguna**  
Pengguna mengirim pertanyaan melalui antarmuka web atau menyertakan berkas yang ingin dianalisis.

**Tahap 2 — API menerima permintaan**  
FastAPI menerima request dan meneruskannya ke lapisan aplikasi yang sesuai.

**Tahap 3 — Pemeriksaan berkas dan penyaringan informasi**  
File Guard memeriksa serta mengekstrak konten berkas jika terdapat lampiran. PII Sanitizer kemudian membantu menyamarkan pola informasi sensitif.

**Tahap 4 — Klasifikasi domain lokal**  
Smart Router menganalisis permintaan dan memprediksi domain seperti `code`, `math`, `paper`, atau `general`. Model lokal dapat menggunakan CUDA jika perangkat dan instalasi mendukungnya.

**Tahap 5 — Pengambilan konteks**  
Sistem memanfaatkan lapisan memori semantik LanceDB untuk mencari konteks historis yang relevan.

**Tahap 6 — Penalaran utama**  
Reasoning Engine mengorkestrasi konteks dan permintaan sebelum memanggil Gemini API untuk proses penalaran yang membutuhkan layanan cloud.

**Tahap 7 — Pengiriman respons**  
Respons dapat dikirim secara bertahap melalui Server-Sent Events (SSE) dan ditampilkan pada antarmuka web.

**Tahap 8 — Penyimpanan dan evaluasi**  
Informasi operasional seperti sesi, pesan, metrik, dan feedback dikelola melalui SQLite. Catatan audit disimpan melalui audit logger, sedangkan data feedback dapat digunakan oleh pipeline evaluasi di ML Lab.

### Logical component map

| Lapisan | Komponen | Input utama | Output / hasil |
| :--- | :--- | :--- | :--- |
| Presentation | `frontend/index.html` | Interaksi pengguna | Prompt, tampilan hasil, visualisasi, dan kuis. |
| API | `api/main.py`, `api/routes/` | HTTP request | Pemanggilan fungsi aplikasi dan response. |
| Validation | `core/file_guard.py` | Lampiran dan konten input | Konten yang telah diperiksa atau diekstrak. |
| Privacy | `core/sanitizer.py` | Teks permintaan | Teks dengan pola PII yang disamarkan. |
| Routing | `core/router.py` | Prompt yang telah diproses | Domain, intent, dan confidence score. |
| Context | `storage/vector_db.py` | Query semantik | Konteks relevan dari LanceDB. |
| Reasoning | `core/reasoning_engine.py` | Prompt dan konteks | Permintaan ke penyedia model dan hasil penalaran. |
| Persistence | `storage/sqlite_db.py` | Data sesi, pesan, dan metrik | Penyimpanan relasional lokal. |
| Audit | `core/audit_logger.py` | Peristiwa yang dicatat | Catatan audit berantai SHA-256. |
| Experiment | `ml_lab/` | Dataset dan feedback | Evaluasi router, data preferensi, dan model DKT. |

---

## 🔁 Local Processing vs Cloud Reasoning

Salah satu karakteristik utama NALAR adalah pembagian proses berdasarkan peran komponen.

| Proses | Lokasi pemrosesan | Komponen |
| :--- | :--- | :--- |
| Pemeriksaan dan ekstraksi berkas | Lokal | File Guard |
| Penyaringan pola PII | Lokal | PII Sanitizer |
| Klasifikasi domain | Lokal | DistilBERT Smart Router |
| Pencarian memori semantik | Lokal | Sentence-Transformers + LanceDB |
| Penyimpanan sesi dan metrik | Lokal | SQLite WAL |
| Pencatatan audit | Lokal | SHA-256 Audit Logger |
| Penalaran utama | Cloud | Gemini API |
| Pengiriman token respons | Melalui koneksi aplikasi | FastAPI + SSE |

### Mengapa menggunakan pendekatan hybrid?

**Pemrosesan lokal** membantu menangani pekerjaan awal yang tidak selalu membutuhkan model cloud besar. Klasifikasi domain, penyaringan pola PII, dan pencarian konteks dapat dijalankan pada lingkungan lokal.

**Penalaran cloud** digunakan untuk pekerjaan generatif dan penalaran utama yang pada konfigurasi proyek ini ditangani oleh Gemini API.

Dengan pembagian tersebut, NALAR berusaha menghindari penggunaan model cloud untuk setiap tahap kecil pemrosesan. Namun, karena penalaran utama dan pembuatan kuis membutuhkan Gemini API, NALAR bukan aplikasi yang sepenuhnya offline.

---

## 🧬 Memory Architecture

Sistem memori NALAR terdiri atas dua lapisan yang memiliki fungsi berbeda.

### Layer 1 — Relational Memory

**SQLite WAL** mengelola informasi operasional yang membutuhkan struktur tabel, misalnya sesi, pesan, metrik, dan feedback.

Mode WAL (*Write-Ahead Logging*) digunakan sebagai konfigurasi penyimpanan SQLite pada proyek ini. Implementasi tabel dan operasi database berada pada `storage/sqlite_db.py`.

### Layer 2 — Semantic Vector Memory

**LanceDB** digunakan untuk menyimpan representasi vektor dari konten yang akan dicari berdasarkan kedekatan semantik.

Model embedding yang dicantumkan adalah:

```text
BAAI/bge-small-en-v1.5
```

Model ini digunakan melalui Sentence-Transformers. Pada penggunaan pertama fitur memori semantik, bobot model dapat diunduh otomatis apabila belum tersedia di lingkungan lokal.

### Perbedaan fungsi kedua lapisan

| Aspek | SQLite WAL | LanceDB |
| :--- | :--- | :--- |
| Bentuk data | Relasional / tabel | Vektor / embedding |
| Fokus | Sesi, pesan, metrik, feedback | Pencarian kemiripan makna |
| Fungsi | Penyimpanan operasional | Pengambilan konteks semantik |
| Modul proyek | `storage/sqlite_db.py` | `storage/vector_db.py` |

---

## 🛡️ Security & Privacy Design

NALAR menyertakan beberapa mekanisme untuk membantu mengurangi paparan data dan menjaga keterlacakan proses.

### PII sanitization

PII Sanitizer dirancang untuk menyamarkan pola tertentu yang berpotensi mengidentifikasi atau mengekspos informasi pengguna, seperti:

- Alamat email.
- Nomor telepon.
- Kredensial atau pola rahasia yang dikenali oleh aturan sanitizer.

### Tamper-evident audit log

Audit Logger menggunakan hash SHA-256 berantai dan menyimpan catatan pada:

```text
audit_chain.jsonl
```

Mekanisme hash berantai membantu menunjukkan indikasi perubahan pada rangkaian catatan. Mekanisme ini tidak sama dengan tanda tangan digital, enkripsi, atau jaminan bahwa seluruh sumber data telah terlindungi.

### Pengelolaan API key

Kunci Gemini disimpan melalui variabel lingkungan `GEMINI_API_KEY` di file `.env`. Jangan menulis API key langsung ke source code, README publik, tangkapan layar, atau riwayat Git.

### Batas perlindungan yang perlu dipahami

- Sanitizer hanya dapat menyamarkan pola yang berhasil dikenali oleh aturan atau implementasinya.
- Konten yang diteruskan ke Gemini API tetap keluar dari perangkat lokal setelah melalui tahapan pemrosesan aplikasi.
- Jangan mengunggah dokumen yang berisi rahasia, data pribadi, atau informasi terbatas kecuali pengguna memang memiliki kewenangan dan memahami kebijakan layanan yang digunakan.
- File `.env`, database lokal, dataset privat, dan artefak model sebaiknya tidak dimasukkan ke repositori publik.
- Mekanisme audit hash membantu pemeriksaan integritas catatan, tetapi bukan pengganti kontrol akses dan backup.

---

## 🛠️ Technology Stack

| Kategori | Teknologi | Peran |
| :--- | :--- | :--- |
| Programming Language | Python 3.10+, JavaScript ES6+, HTML5, CSS3 | Backend, logika aplikasi, dan antarmuka. |
| API Framework | FastAPI | REST API dan pengelolaan endpoint. |
| ASGI Server | Uvicorn | Menjalankan aplikasi FastAPI. |
| Validation | Pydantic v2 | Validasi skema request dan response. |
| Streaming | Server-Sent Events (SSE) | Pengiriman respons secara bertahap. |
| Local ML | PyTorch | Komputasi model lokal dan eksperimen DKT. |
| Model Router | Hugging Face Transformers / DistilBERT | Klasifikasi domain permintaan. |
| Embedding | Sentence-Transformers | Menghasilkan representasi vektor teks. |
| Embedding Model | `BAAI/bge-small-en-v1.5` | Model embedding untuk memori semantik. |
| Vector Database | LanceDB | Menyimpan dan mencari embedding. |
| Relational Database | SQLite WAL | Sesi, pesan, metrik, dan feedback. |
| Cloud AI | Google GenAI SDK (`google-genai`) | Integrasi Gemini API. |
| 3D Rendering | Three.js r128 | Visualisasi neural 3D. |
| CSS Utility | Tailwind CSS CDN | Styling antarmuka. |
| Markdown | Marked.js | Rendering konten Markdown. |
| Math Rendering | KaTeX | Rendering rumus matematika. |
| Code Highlighting | Highlight.js | Pewarnaan sintaks blok kode. |
| Testing | Pytest, Pytest-Asyncio | Pengujian otomatis aplikasi. |
| Code Verification | Python AST (`ast.parse`) | Pemeriksaan sintaks kode Python. |

---

## 💻 Requirements & Prerequisites

Sebelum memasang NALAR, siapkan lingkungan berikut.

### Required software

| Software | Keterangan |
| :--- | :--- |
| Python | Python 3.10 atau lebih baru; Python 3.11+ direkomendasikan sesuai badge dan stack proyek. |
| Git | Untuk mengambil repositori dan mengelola source code. |
| pip | Untuk memasang dependensi Python. |
| Browser modern | Untuk membuka antarmuka web lokal. |

### Optional software / hardware

| Komponen | Keterangan |
| :--- | :--- |
| NVIDIA GPU | Direkomendasikan untuk akselerasi model lokal. |
| NVIDIA Driver | Diperlukan agar GPU NVIDIA dapat digunakan oleh lingkungan PyTorch yang sesuai. |
| CUDA-compatible PyTorch | Untuk menjalankan komputasi PyTorch pada GPU yang didukung. |
| Visual Studio Code | Editor kode opsional. |

Proyek mencantumkan pengujian pada **NVIDIA RTX 2050 dengan VRAM 4 GB**. GPU bukan syarat mutlak untuk menjalankan seluruh aplikasi karena router memiliki jalur fallback CPU ketika GPU atau model GPU tidak tersedia. Kinerja aktual bergantung pada perangkat, driver, versi PyTorch, CUDA, serta beban aplikasi.

### Required API credential

NALAR membutuhkan **Gemini API Key** untuk proses penalaran utama dan fitur kuis yang menggunakan layanan Gemini.

Buat atau kelola API key melalui:

- [Google AI Studio — API Key](https://aistudio.google.com/apikey)

Simpan kunci pada variabel lingkungan berikut:

```env
GEMINI_API_KEY=masukkan_api_key_anda_di_sini
```

Jangan pernah mengunggah `.env` yang berisi kunci aktif ke GitHub.

---

## 📁 Project Structure

Struktur direktori berikut mengikuti susunan proyek yang disediakan.

```text
nalar/
│
├── api/                              # HTTP layer dan routing FastAPI
│   ├── routes/
│   │   ├── analyze.py                # Chat, SSE streaming, dan upload file
│   │   ├── feedback.py               # Rating respons dan ekspor evaluasi
│   │   ├── metrics.py                # Telemetri, latensi, dan statistik sesi
│   │   └── quiz.py                   # Generator kuis pilihan ganda
│   ├── dependencies.py               # Dependency injection aplikasi
│   ├── main.py                       # Entrypoint FastAPI dan static serving
│   └── schemas.py                    # Skema validasi Pydantic
│
├── core/                             # Logika inti dan keamanan aplikasi
│   ├── audit_logger.py               # Audit log berantai SHA-256
│   ├── config.py                     # Konfigurasi dan environment variables
│   ├── diagnostic_tutor.py           # Analisis celah pemahaman
│   ├── file_guard.py                 # Validasi dan ekstraksi berkas
│   ├── knowledge_graph.py            # Relasi konsep antar topik
│   ├── mistake_memory.py             # Memori koreksi dari feedback negatif
│   ├── reasoning_engine.py            # Orkestrasi prompt, konteks, dan Gemini
│   ├── router.py                      # DistilBERT router dan fallback
│   ├── sanitizer.py                   # Deteksi dan penyamaran PII
│   └── verifier.py                    # Verifikasi sintaks Python dan delimiter LaTeX
│
├── plugins/                          # Arsitektur plugin modular
│   ├── providers/                    # Adapter penyedia LLM
│   ├── subjects/                     # Plugin berdasarkan domain analisis
│   └── registry.py                   # Registri plugin domain
│
├── storage/                          # Penyimpanan persisten
│   ├── data/                         # Data SQLite, audit, dan LanceDB (lokal)
│   ├── sqlite_db.py                  # Sesi, pesan, metrik, dan feedback
│   └── vector_db.py                  # Embedding dan pencarian semantik
│
├── ml_lab/                           # Eksperimen dan pelatihan model
│   ├── datasets/                     # Dataset mentah dan terproses
│   ├── artifacts/                    # Bobot model dan hasil evaluasi
│   ├── dpo_self_learn.py             # Penyusun pasangan preferensi DPO
│   ├── evaluate_router.py             # Benchmark akurasi dan latensi router
│   └── train_dkt.py                  # Pelatihan LSTM Deep Knowledge Tracing
│
├── frontend/                         # Antarmuka web interaktif
│   └── index.html                    # Single-file 3D web interface
│
├── scripts/                          # Utilitas setup dan pemeriksaan
│   ├── scaffold_check.py              # Pemeriksaan struktur proyek
│   └── setup_env.ps1                 # Bantuan setup environment Windows
│
├── tests/                            # Suite pengujian otomatis
│   ├── test_api.py                   # Pengujian endpoint API
│   ├── test_audit_chain.py           # Pengujian integritas audit chain
│   ├── test_file_guard.py            # Pengujian ekstraksi berkas
│   ├── test_router_split.py          # Pengujian klasifikasi domain
│   ├── test_sanitizer.py             # Pengujian penyamaran PII
│   └── test_verifier.py              # Pengujian verifikasi kode dan LaTeX
│
├── .env.example                      # Template environment variables
├── .gitignore                        # Pengecualian file privat dan artefak
├── pyproject.toml                    # Metadata proyek dan konfigurasi Pytest
├── requirements.txt                  # Dependensi Python
└── README.md                         # Dokumentasi proyek
```

### Tanggung jawab direktori

**`api/` — Application Interface**  
Menjadi pintu masuk komunikasi HTTP. Endpoint dipisahkan berdasarkan fungsi seperti analisis, feedback, metrik, dan kuis.

**`core/` — Intelligence & Protection Layer**  
Berisi komponen yang menangani sanitasi, routing, orkestrasi penalaran, pemeriksaan, memori kesalahan, dan pencatatan audit.

**`plugins/` — Extensible Domain Layer**  
Menyediakan struktur untuk adapter penyedia model dan plugin analisis berdasarkan domain.

**`storage/` — Persistence Layer**  
Mengelola database relasional dan database vektor. Direktori `storage/data/` ditujukan untuk data lokal yang tidak perlu ikut masuk ke repositori.

**`ml_lab/` — Experimentation Layer**  
Memisahkan eksperimen pelatihan dan evaluasi dari aplikasi yang digunakan sehari-hari.

**`frontend/` — Presentation Layer**  
Menyediakan antarmuka web interaktif, termasuk visualisasi Three.js.

**`scripts/` — Setup & Validation Tools**  
Berisi skrip pembantu untuk menyiapkan environment dan memeriksa struktur proyek.

**`tests/` — Quality Assurance**  
Berisi pengujian otomatis untuk endpoint, audit chain, File Guard, router, sanitizer, dan verifier.

---

## 🚀 Installation

Panduan berikut menggunakan susunan direktori dan perintah yang tercantum dalam proyek.

### 1. Clone repository

```bash
git clone https://github.com/kyyyyyykyyy/nalar.git
cd nalar
```

### 2. Create a virtual environment

**Windows — PowerShell**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Apabila PowerShell menolak aktivasi skrip karena kebijakan eksekusi, tinjau kebijakan PowerShell yang berlaku pada perangkat. Jangan mengubah kebijakan keamanan sistem tanpa memahami dampaknya.

**Linux / macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

Pastikan virtual environment sudah aktif, kemudian jalankan:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Create the environment file

**Windows — PowerShell**

```powershell
Copy-Item .env.example .env
```

Buka `.env`, lalu masukkan Gemini API Key:

```env
GEMINI_API_KEY=masukkan_api_key_anda_di_sini
```

Jangan menggunakan tanda kutip tambahan kecuali memang dipersyaratkan oleh implementasi konfigurasi proyek.

**Linux / macOS**

```bash
cp .env.example .env
```

Setelah itu, edit `.env` dan isi `GEMINI_API_KEY`.

### 5. Optional — Set Hugging Face cache directory

Jika ingin menyimpan unduhan model Hugging Face pada drive lain di Windows, variabel `HF_HOME` dapat diarahkan ke folder cache yang diinginkan.

Contoh PowerShell untuk sesi terminal aktif:

```powershell
$env:HF_HOME = "D:\.cache\huggingface"
```

Contoh nilai pada file environment apabila konfigurasi proyek memuat variabel tersebut:

```env
HF_HOME=D:\.cache\huggingface
```

Pastikan folder tujuan tersedia dan memiliki ruang penyimpanan yang cukup.

### 6. Validate the project structure

```bash
python scripts/scaffold_check.py
```

Skrip tersebut digunakan untuk memeriksa kelengkapan struktur file dan konfigurasi yang diharapkan proyek.

### 7. Run the automated tests

```bash
pytest -v
```

Suite pengujian yang tersedia mencakup API, audit chain, ekstraksi file, router, sanitizer, dan verifier. Hasil aktual harus dilihat dari output Pytest pada mesin yang menjalankan proyek; status badge pada README tidak digunakan untuk mengklaim hasil pengujian tertentu.

### 8. Start the application

```bash
uvicorn api.main:app --host 127.0.0.1 --port 8000
```

Jika server berhasil dijalankan, buka browser dan akses:

```text
http://127.0.0.1:8000
```

Untuk menghentikan server, fokuskan terminal tempat Uvicorn berjalan, lalu tekan `Ctrl + C`.

---

## ⚙️ Configuration

### Environment variables yang disebutkan

| Variabel | Fungsi | Status |
| :--- | :--- | :--- |
| `GEMINI_API_KEY` | Kredensial untuk mengakses Gemini API. | Wajib untuk penalaran cloud. |
| `HF_HOME` | Lokasi cache model Hugging Face. | Opsional. |
| `MAX_UPLOAD_SIZE_MB` | Batas ukuran unggahan pada konfigurasi yang didokumentasikan. | Nilai default yang disebutkan: 15 MB. |

### Upload size

Dokumentasi proyek mencantumkan batas unggahan default sebesar **15 MB** melalui `MAX_UPLOAD_SIZE_MB`. Batas aktual mengikuti konfigurasi yang dibaca aplikasi. Untuk mengubahnya, periksa implementasi konfigurasi pada `core/config.py` dan mekanisme validasi pada `core/file_guard.py` sebelum menyesuaikan nilainya.

### Local model assets

Bobot model DistilBERT hasil fine-tuning dapat ditempatkan pada direktori:

```text
ml_lab/artifacts/models/
```

Apabila bobot model tersebut belum tersedia, proyek mendokumentasikan penggunaan heuristic fallback router.

Embedding model `BAAI/bge-small-en-v1.5` dapat diunduh otomatis melalui Sentence-Transformers ketika fitur memori semantik pertama kali digunakan dan model belum tersedia di cache lokal.

---

## 🌐 API Reference

Endpoint utama yang tercantum pada dokumentasi proyek adalah sebagai berikut.

| Method | Endpoint | Fungsi |
| :--- | :--- | :--- |
| `GET` | `/health` | Memeriksa status kesehatan server dan perangkat komputasi aktif. |
| `POST` | `/api/v1/analyze/stream` | Mengirim prompt teks dan menerima respons melalui SSE. |
| `POST` | `/api/v1/analyze/stream-upload` | Mengirim prompt bersama lampiran melalui `multipart/form-data`. |
| `POST` | `/api/v1/quiz/generate` | Membuat kuis pilihan ganda dari topik atau sesi aktif. |
| `POST` | `/api/v1/feedback` | Menyimpan penilaian pengguna untuk evaluasi. |
| `GET` | `/api/v1/sessions` | Mengambil daftar sesi percakapan yang tersimpan. |
| `GET` | `/api/v1/metrics` | Mengambil ringkasan metrik latensi dan statistik penggunaan. |

### Health check

Setelah server aktif, endpoint kesehatan dapat diperiksa melalui browser:

```text
http://127.0.0.1:8000/health
```

Atau melalui terminal:

```bash
curl http://127.0.0.1:8000/health
```

### API schema and request payloads

Bentuk payload request, nama field, validasi, dan struktur response perlu mengikuti skema yang diterapkan pada:

```text
api/schemas.py
api/routes/
```

README ini sengaja tidak menuliskan contoh JSON request untuk endpoint yang bentuk payload-nya tidak dicantumkan pada dokumentasi sumber, agar contoh integrasi tidak menyesatkan.

---

## 🧪 Testing & Quality Assurance

Pengujian otomatis NALAR menggunakan **Pytest** dan **Pytest-Asyncio**. File pengujian dikelompokkan berdasarkan tanggung jawab komponen.

| File pengujian | Fokus pemeriksaan |
| :--- | :--- |
| `tests/test_api.py` | Endpoint health, metrics, dan sessions. |
| `tests/test_audit_chain.py` | Integritas rangkaian hash pada audit log. |
| `tests/test_file_guard.py` | Ekstraksi konten berkas dan dokumen. |
| `tests/test_router_split.py` | Klasifikasi domain dan confidence score. |
| `tests/test_sanitizer.py` | Penyamaran informasi pribadi. |
| `tests/test_verifier.py` | Validasi sintaks Python dan delimiter LaTeX. |

Jalankan semua pengujian dengan:

```bash
pytest -v
```

Untuk menjalankan satu berkas pengujian tertentu:

```bash
pytest -v tests/test_api.py
```

Untuk melihat ringkasan hasil tanpa output terlalu panjang:

```bash
pytest -q
```

Hasil pengujian dapat berbeda berdasarkan versi dependensi, konfigurasi environment, ketersediaan model, dan kondisi perangkat. Cantumkan angka atau status kelulusan hanya berdasarkan hasil eksekusi aktual.

---

## 📊 Observability & Feedback

NALAR menyediakan endpoint metrik dan feedback sebagai bagian dari pemantauan serta evaluasi aplikasi.

### Metrics

Endpoint:

```text
GET /api/v1/metrics
```

Digunakan untuk mengambil ringkasan metrik latensi dan statistik penggunaan yang disediakan aplikasi.

### Sessions

Endpoint:

```text
GET /api/v1/sessions
```

Digunakan untuk mengambil daftar sesi percakapan yang tersimpan.

### User feedback

Endpoint:

```text
POST /api/v1/feedback
```

Feedback pengguna dapat menjadi sumber data evaluasi preferensi. Modul `ml_lab/dpo_self_learn.py` didokumentasikan untuk membentuk pasangan preferensi `chosen` dan `rejected` dari feedback yang tersimpan.

### Why feedback matters

Feedback menyediakan sinyal evaluasi tambahan di luar keberhasilan teknis endpoint. Data ini dapat digunakan untuk meninjau kualitas respons dan menyiapkan dataset eksperimen. Kualitas model tidak otomatis meningkat hanya karena feedback sudah dikumpulkan; proses kurasi data, pelatihan, dan evaluasi tetap diperlukan.

---

## ⚡ Performance Considerations

Kinerja NALAR bergantung pada beberapa faktor berikut.

### GPU and CPU execution

- DistilBERT dapat menggunakan akselerasi CUDA pada perangkat dan instalasi yang kompatibel.
- Jika GPU tidak tersedia, jalur fallback CPU dapat digunakan sesuai implementasi router.
- Pelatihan DKT dan proses embedding dapat memiliki kebutuhan komputasi yang berbeda dari proses API biasa.

### First-run model download

Pada penggunaan pertama, model embedding `BAAI/bge-small-en-v1.5` dapat diunduh melalui Sentence-Transformers. Proses ini memerlukan koneksi internet dan dapat membuat pemanggilan pertama terasa lebih lambat.

### Document upload

Ekstraksi dokumen dan arsip dapat menggunakan memori serta CPU sesuai ukuran dan kompleksitas file. Batas unggahan yang didokumentasikan adalah 15 MB melalui `MAX_UPLOAD_SIZE_MB`.

### Local database scale

SQLite dan LanceDB lokal cocok untuk penggunaan personal atau tim kecil sebagaimana dijelaskan dalam rancangan proyek. Untuk skenario deployment dengan jumlah pengguna bersamaan yang jauh lebih besar, arsitektur penyimpanan perlu dievaluasi ulang. Migrasi menuju PostgreSQL dan pgvector merupakan salah satu opsi yang disebutkan dalam pertimbangan skalabilitas.

---

## 🧭 Usage Workflow

Gambaran penggunaan NALAR dari sisi pengguna dapat diringkas sebagai berikut.

1. Jalankan server menggunakan Uvicorn.
2. Buka alamat aplikasi lokal melalui browser.
3. Masukkan pertanyaan atau pilih berkas yang ingin dianalisis.
4. Sistem memeriksa input dan memproses lampiran jika tersedia.
5. Smart Router mengidentifikasi domain permintaan.
6. Sistem mengambil konteks semantik yang relevan dari memori lokal.
7. Reasoning Engine meneruskan permintaan ke Gemini API sesuai alur aplikasi.
8. Respons ditampilkan melalui antarmuka, dengan streaming SSE pada endpoint yang mendukungnya.
9. Pengguna dapat memberikan feedback dan memanfaatkan fitur kuis jika diperlukan.
10. Data operasional yang ditangani aplikasi disimpan pada lapisan storage terkait.

---

## ⚖️ Strengths & Limitations

### Strengths

**1. Hybrid computing architecture**  
Pekerjaan awal seperti klasifikasi domain, penyaringan pola PII, dan pencarian konteks dapat dilakukan secara lokal. Penalaran utama memanfaatkan layanan cloud.

**2. Local-first preprocessing**  
Tidak semua tahap harus langsung dikirim ke layanan cloud. Sistem memiliki lapisan lokal sebelum proses penalaran utama.

**3. Layered memory design**  
SQLite WAL dan LanceDB memiliki pembagian fungsi yang jelas antara penyimpanan operasional dan pencarian semantik.

**4. Modular application structure**  
Pemisahan `api/`, `core/`, `plugins/`, `storage/`, `frontend/`, dan `ml_lab/` membantu membedakan tanggung jawab sistem.

**5. Interactive learning support**  
Materi percakapan atau topik bebas dapat digunakan sebagai dasar pembuatan kuis pilihan ganda.

**6. Extensible experimentation layer**  
Pipeline feedback, evaluasi router, DPO, dan DKT memberi fondasi untuk pengembangan dan penelitian lanjutan.

**7. Minimal frontend build overhead**  
Antarmuka utama dikemas dalam satu file HTML dengan library frontend yang digunakan melalui CDN, sehingga tidak memerlukan struktur `node_modules` pada setup yang didokumentasikan.

### Limitations & considerations

**1. Cloud dependency**  
Penalaran utama dan pembuatan kuis memerlukan koneksi internet serta Gemini API Key yang valid.

**2. First-run latency**  
Unduhan dan pemuatan model embedding dapat meningkatkan waktu tunggu pada penggunaan pertama.

**3. Upload size limit**  
Batas unggahan default yang didokumentasikan adalah 15 MB. Dokumen yang lebih besar memerlukan penyesuaian konfigurasi dan evaluasi penggunaan memori.

**4. Local storage scalability**  
SQLite dan LanceDB lokal lebih ditujukan untuk penggunaan personal atau tim kecil. Deployment besar membutuhkan evaluasi kapasitas dan kemungkinan perubahan arsitektur database.

**5. Privacy is not absolute**  
PII Sanitizer membantu menyamarkan pola tertentu, tetapi tidak dapat menjamin seluruh informasi sensitif terdeteksi. Data yang diteruskan ke Gemini API tetap diproses oleh layanan eksternal.

**6. Hardware-dependent performance**  
Akselerasi GPU bergantung pada kompatibilitas GPU, driver, CUDA, dan paket PyTorch yang dipasang.

---

## 🔧 Troubleshooting

Bagian ini berisi pemeriksaan awal berdasarkan dependensi dan alur yang dijelaskan dalam proyek. Pesan error spesifik tetap perlu diperiksa dari terminal dan log aplikasi.

### 1. `GEMINI_API_KEY` tidak terbaca

Periksa hal berikut:

- Pastikan file `.env` sudah dibuat dari `.env.example`.
- Pastikan variabel ditulis dengan nama `GEMINI_API_KEY`.
- Pastikan nilainya valid dan tidak berisi spasi yang tidak disengaja.
- Pastikan `.env` berada pada lokasi yang dibaca konfigurasi aplikasi.
- Jangan pernah menampilkan nilai API key saat membagikan log.

### 2. CUDA tidak terdeteksi

Periksa kompatibilitas GPU, driver NVIDIA, CUDA, dan instalasi PyTorch. Jika konfigurasi GPU tidak tersedia, router didokumentasikan memiliki jalur fallback CPU. Ketersediaan fallback tidak berarti performanya akan sama dengan GPU.

### 3. Respons pertama terasa lambat

Periksa apakah model embedding sedang diunduh atau dimuat untuk pertama kalinya. Pastikan koneksi internet tersedia ketika model belum berada di cache lokal.

### 4. Gagal mengunggah dokumen

Periksa ukuran berkas, format, dan batas `MAX_UPLOAD_SIZE_MB`. Untuk nilai default yang didokumentasikan, batasnya adalah 15 MB. Periksa juga log File Guard apabila ekstraksi berkas mengalami kendala.

### 5. Port 8000 sudah digunakan

Jika port 8000 sedang digunakan proses lain, hentikan proses yang tidak diperlukan atau jalankan server pada port lain. Contoh:

```bash
uvicorn api.main:app --host 127.0.0.1 --port 8001
```

Kemudian buka alamat:

```text
http://127.0.0.1:8001
```

### 6. Struktur proyek tidak lengkap

Jalankan pemeriksaan berikut dari direktori utama proyek:

```bash
python scripts/scaffold_check.py
```

Periksa kembali file atau folder yang dilaporkan belum tersedia.

---

## 🧩 Design Principles

NALAR dibangun berdasarkan beberapa prinsip desain yang menjadi dasar pemisahan komponennya.

### Local-first preprocessing

Tahap awal pemrosesan ditempatkan di lingkungan lokal agar klasifikasi, penyaringan pola sensitif, dan pengambilan konteks tidak selalu bergantung pada layanan cloud.

### Separation of concerns

API, logika inti, penyimpanan, plugin, antarmuka, dan eksperimen machine learning dipisahkan ke dalam direktori yang berbeda.

### Context-aware reasoning

Penalaran tidak hanya bergantung pada prompt terbaru. Sistem juga memiliki lapisan pencarian memori semantik untuk memperoleh konteks historis yang relevan.

### Observable operations

Riwayat, metrik, feedback, dan catatan audit menjadi bagian dari rancangan agar proses aplikasi dapat ditinjau dan dievaluasi.

### Expandable experimentation

Direktori ML Lab memisahkan eksperimen DPO, evaluasi router, dan DKT dari jalur aplikasi utama.

---

## 🗺️ Development Areas

Struktur yang tersedia memberikan beberapa area yang dapat menjadi fokus pengembangan berikutnya. Bagian ini merupakan arah pengembangan potensial, bukan pernyataan bahwa seluruh fungsi berikut sudah diterapkan.

- Memperluas evaluasi kualitas klasifikasi domain dan confidence score Smart Router.
- Menambah pengujian untuk variasi format dokumen dan kondisi ekstraksi yang berbeda.
- Memperkuat evaluasi deteksi serta penyamaran PII pada pola input yang beragam.
- Mengembangkan dashboard metrik untuk memantau latensi dan penggunaan komponen.
- Mengembangkan proses kurasi feedback sebelum digunakan sebagai dataset preferensi DPO.
- Mengevaluasi strategi backup dan migrasi database untuk deployment dengan beban lebih besar.
- Menambah dokumentasi skema request dan response API berdasarkan `api/schemas.py`.

---

## 📚 Important Project Files

| File | Kegunaan |
| :--- | :--- |
| `api/main.py` | Titik masuk aplikasi FastAPI. |
| `api/schemas.py` | Skema validasi request dan response. |
| `core/config.py` | Konfigurasi aplikasi dan environment. |
| `core/reasoning_engine.py` | Orkestrasi konteks dan layanan penalaran. |
| `core/router.py` | Smart Router lokal. |
| `core/sanitizer.py` | Penyaringan pola informasi sensitif. |
| `core/file_guard.py` | Validasi dan ekstraksi berkas. |
| `core/audit_logger.py` | Pencatatan audit berantai. |
| `storage/sqlite_db.py` | Penyimpanan data relasional. |
| `storage/vector_db.py` | Penyimpanan dan pencarian vektor. |
| `frontend/index.html` | Antarmuka web utama. |
| `ml_lab/evaluate_router.py` | Evaluasi performa router. |
| `ml_lab/dpo_self_learn.py` | Persiapan data preferensi DPO. |
| `ml_lab/train_dkt.py` | Pelatihan model DKT. |
| `tests/` | Pengujian otomatis. |

---

## 🤝 Contribution & Development Notes

Kontribusi pengembangan sebaiknya tetap mengikuti pemisahan tanggung jawab direktori yang sudah tersedia.

Sebelum mengubah komponen inti:

1. Pahami alur yang berjalan pada modul terkait.
2. Periksa skema request dan response apabila perubahan menyentuh endpoint API.
3. Pastikan perubahan konfigurasi tetap kompatibel dengan `.env.example`.
4. Tambahkan atau sesuaikan pengujian pada direktori `tests/`.
5. Jalankan `python scripts/scaffold_check.py` dan `pytest -v` sebelum menggabungkan perubahan.
6. Jangan memasukkan API key, database privat, dataset pribadi, atau artefak lokal yang tidak dimaksudkan untuk publik.

Perubahan pada routing, sanitizer, File Guard, dan reasoning engine perlu ditinjau dengan cermat karena komponen tersebut berada pada jalur utama pemrosesan permintaan.

---

## 🌌 Visual Experience & Motion Design

Tampilan README NALAR menggunakan animasi sebagai aksen visual, bukan sebagai gangguan. Elemen bergerak ditempatkan terutama pada banner dan tagline agar identitas proyek terasa hidup, sementara isi dokumentasi tetap mudah dibaca.

### Elemen animasi yang digunakan

| Elemen | Peran visual | Karakter |
| :--- | :--- | :--- |
| Animated wave header | Membentuk identitas visual pada bagian pembuka. | Gradasi gelap-biru dengan transisi lembut. |
| Typing tagline | Menampilkan pesan inti proyek secara bergantian. | Kecepatan lambat dan warna biru muda. |
| Footer wave | Menutup halaman dengan komposisi yang konsisten. | Gelombang sederhana, tanpa efek berkedip. |
| Technology badges | Memperjelas teknologi utama. | Statis agar mudah dibaca. |

Animasi banner dan typing text menggunakan layanan SVG eksternal. Karena itu, tampilannya memerlukan koneksi internet dan dapat berubah apabila penyedia layanan mengubah endpoint atau kebijakannya. Konten inti README tetap berupa Markdown dan tetap dapat dibaca tanpa animasi.

**Prinsip visual NALAR:**

- Gunakan gerakan yang lambat dan tidak berkedip.
- Pertahankan kontras teks yang cukup terhadap latar belakang.
- Hindari GIF besar, autoplay video, dan animasi berulang yang mengganggu.
- Jangan menampilkan indikator performa, jumlah pengguna, atau status pengujian yang belum diukur.
- Jaga agar animasi hanya menjadi pelengkap, bukan tempat menyimpan informasi penting.

---

## 🔐 Security Hardening Checklist

Bagian ini merupakan rekomendasi pengamanan operasional untuk pengembang dan pengguna NALAR. Checklist berikut tidak berarti seluruh kontrol telah diimplementasikan atau diaudit pada source code. Terapkan dan verifikasi setiap kontrol sesuai lingkungan deployment.

### 1. Lindungi secret dan kredensial

- Simpan `GEMINI_API_KEY` hanya pada environment lokal atau secret manager yang sesuai.
- Pastikan `.env` masuk ke `.gitignore`.
- Publikasikan `.env.example` hanya dengan nama variabel dan placeholder, tanpa nilai rahasia.
- Jangan menaruh token di source code, commit, issue, screenshot, log, atau dokumentasi publik.
- Jika secret pernah terunggah, segera cabut atau rotasi key melalui penyedia layanan. Menghapus teks dari commit terbaru saja tidak cukup.
- Gunakan key terpisah untuk development dan production jika penyedia layanan mendukungnya.
- Batasi akses terhadap secret hanya untuk proses dan orang yang membutuhkannya.

### 2. Periksa aturan `.gitignore`

Pastikan file dan direktori sensitif tidak ikut terunggah. Contoh aturan awal yang perlu disesuaikan dengan struktur aktual proyek:

```gitignore
# Environment and credentials
.env
.env.*
!.env.example

# Python environments and cache
.venv/
venv/
__pycache__/
*.py[cod]
.pytest_cache/
.mypy_cache/

# Local databases, runtime data, and logs
storage/data/
*.db
*.sqlite
*.sqlite3
*.wal
*.shm
*.log
audit_chain.jsonl

# Private datasets and trained artifacts
ml_lab/datasets/
ml_lab/artifacts/

# Local editor and operating-system files
.vscode/
.idea/
.DS_Store
Thumbs.db
```

**Penting:** periksa kembali aturan ini sebelum digunakan. Jika repository memang perlu menyertakan file contoh, migrasi database, model publik, atau fixture pengujian, atur pengecualian secara eksplisit. Jangan mengabaikan file yang dibutuhkan aplikasi.

Untuk memeriksa apakah file sensitif masih dilacak Git:

```bash
git status --short
 git ls-files .env
```

Jika `.env` sudah pernah masuk ke riwayat Git, tambahkan aturan `.gitignore` saja tidak akan menghapus riwayat tersebut. Rotasi secret terlebih dahulu, lalu bersihkan riwayat dengan prosedur yang dipahami seluruh kontributor.

### 3. Validasi berkas unggahan

File Guard disebutkan sebagai lapisan pemeriksaan dan ekstraksi dokumen. Untuk deployment yang aman, pastikan implementasi aktual juga mempertimbangkan hal berikut:

- Batasi ukuran berkas dan ukuran hasil ekstraksi.
- Periksa ekstensi sekaligus format konten; jangan hanya mempercayai nama file.
- Terapkan allowlist tipe berkas yang benar-benar diperlukan.
- Tolak arsip dengan path traversal, nama file berbahaya, atau rasio dekompresi ekstrem.
- Hindari mengeksekusi file yang diunggah, termasuk script dan macro.
- Simpan unggahan sementara di lokasi yang tidak dapat dieksekusi sebagai aplikasi.
- Berikan batas waktu dan batas memori untuk proses parsing.
- Jangan menampilkan path lokal, stack trace, atau detail internal server kepada pengguna.
- Hapus file sementara setelah pemrosesan sesuai kebijakan retensi.

Batas unggahan 15 MB yang disebutkan dalam konfigurasi awal bukan pengganti validasi isi file, pembatasan hasil ekstraksi, atau isolasi proses parsing.

### 4. Pahami batas PII Sanitizer

PII Sanitizer membantu menyamarkan pola sensitif yang dikenali, tetapi tidak dapat menjamin bahwa seluruh informasi rahasia telah terdeteksi. Nama, alamat, nomor identitas, informasi kontekstual, potongan kode, dan data khusus dapat luput dari pola sederhana.

Sebelum mengirim data ke layanan cloud:

1. Tinjau isi prompt dan dokumen.
2. Hapus informasi yang tidak diperlukan.
3. Jangan mengirim password, private key, token, atau kredensial.
4. Pastikan pengguna berwenang membagikan data tersebut.
5. Periksa kebijakan privasi dan retensi penyedia API yang digunakan.

Pemrosesan awal lokal tidak berarti seluruh data tetap berada di perangkat. Permintaan yang diteruskan ke Gemini API tetap diproses oleh layanan eksternal.

### 5. Amankan server dan jaringan

- Jalankan server pada `127.0.0.1` untuk penggunaan lokal.
- Jangan membuka server ke jaringan publik dengan mengubah host menjadi `0.0.0.0` tanpa autentikasi, kontrol akses, HTTPS, dan konfigurasi deployment yang sesuai.
- Jangan menganggap endpoint lokal otomatis aman hanya karena berjalan di komputer sendiri.
- Jika aplikasi dipublikasikan, gunakan reverse proxy dan HTTPS yang dikonfigurasi dengan benar.
- Tambahkan autentikasi, otorisasi, pembatasan request, dan proteksi penyalahgunaan sesuai kebutuhan deployment.
- Batasi CORS ke origin yang memang diperlukan; hindari wildcard untuk aplikasi yang menggunakan kredensial.
- Jangan mengekspos endpoint diagnostik atau metrik sensitif kepada publik tanpa kontrol akses.

### 6. Lindungi database dan audit log

- Batasi izin baca/tulis direktori `storage/data/`.
- Jangan mengunggah database lokal atau audit log yang berisi prompt pengguna ke repository publik.
- Tentukan kebijakan retensi dan penghapusan data.
- Buat backup terenkripsi jika data perlu dipertahankan.
- Uji proses pemulihan backup secara berkala.
- Ingat bahwa SHA-256 hash chain membantu mendeteksi perubahan pada urutan catatan, tetapi tidak mengenkripsi isi log dan tidak otomatis mencegah penghapusan seluruh file.

### 7. Jaga rantai dependensi

Gunakan versi dependensi yang kompatibel dan tinjau pembaruan sebelum memasangnya. Untuk lingkungan produksi, pertimbangkan lockfile atau mekanisme pinning versi yang konsisten, pemeriksaan kerentanan dependensi, serta proses pembaruan terjadwal.

Perintah pemeriksaan opsional, jika tool terkait sudah dipasang:

```bash
python -m pip check
```

Jangan memasang paket dari sumber tidak dikenal hanya untuk mengatasi error instalasi. Verifikasi nama paket, penerbit, dokumentasi, dan versi sebelum digunakan.

### 8. Security release checklist

Sebelum membagikan repository atau menjalankan deployment:

- [ ] Tidak ada API key, password, token, atau private key di source code.
- [ ] File `.env` dan data lokal tidak ikut ter-commit.
- [ ] File `.env.example` hanya berisi placeholder.
- [ ] File upload memiliki batas ukuran dan validasi konten.
- [ ] Error aplikasi tidak membocorkan stack trace atau secret.
- [ ] Endpoint yang dapat diakses publik memiliki autentikasi dan kontrol akses yang sesuai.
- [ ] CORS dan konfigurasi jaringan tidak terlalu permisif.
- [ ] Log dan database tidak memuat data sensitif yang tidak diperlukan.
- [ ] Dependensi diperiksa dan diperbarui secara terkontrol.
- [ ] Pengujian dijalankan dan hasil aktualnya ditinjau.
- [ ] Kebijakan penggunaan layanan cloud dan pengelolaan data telah dipahami.

---

## 🧾 Data Handling & Responsible Use

NALAR menggabungkan pemrosesan lokal dengan layanan penalaran cloud. Pengguna perlu memahami bahwa data dapat melewati beberapa lapisan aplikasi, termasuk parser dokumen, sanitizer, router, memori semantik, database lokal, dan penyedia model eksternal.

### Data yang mungkin diproses

| Jenis data | Area pemrosesan yang disebutkan | Catatan kehati-hatian |
| :--- | :--- | :--- |
| Prompt percakapan | API, router, reasoning engine | Jangan sertakan rahasia yang tidak diperlukan. |
| Dokumen unggahan | File Guard dan parser | Periksa hak akses dan isi dokumen sebelum unggah. |
| Pola informasi pribadi | PII Sanitizer | Sanitasi berbasis pola tidak menjamin deteksi sempurna. |
| Riwayat dan feedback | SQLite | Atur akses, retensi, dan penghapusan. |
| Embedding semantik | LanceDB | Embedding tetap dapat merepresentasikan informasi dari sumbernya. |
| Catatan audit | SHA-256 audit chain | Hash bukan enkripsi; lindungi file log. |

### Penggunaan yang bertanggung jawab

- Gunakan hanya data yang boleh diproses dan dibagikan.
- Hindari memasukkan informasi rahasia perusahaan, data pribadi pihak lain, atau materi terbatas tanpa izin.
- Periksa kembali keluaran AI sebelum digunakan untuk keputusan penting.
- Jangan memperlakukan hasil model sebagai pengganti verifikasi manusia pada konteks berisiko tinggi.
- Sediakan cara untuk menghapus data lokal sesuai kebutuhan dan kebijakan organisasi.

---

## 🧭 Suggested Maintenance Routine

| Frekuensi | Aktivitas | Tujuan |
| :--- | :--- | :--- |
| Setiap perubahan kode | Jalankan pengujian yang relevan | Menemukan regresi sedini mungkin. |
| Sebelum commit | Tinjau `git diff` dan status file | Menghindari secret atau file lokal ikut terunggah. |
| Secara berkala | Periksa dependensi | Menjaga kompatibilitas dan mengurangi risiko kerentanan. |
| Secara berkala | Periksa ukuran database dan log | Mengelola ruang penyimpanan dan retensi. |
| Sebelum rilis | Jalankan seluruh tes dan checklist keamanan | Memastikan kesiapan rilis berdasarkan hasil aktual. |
| Setelah perubahan konfigurasi | Uji startup dan endpoint utama | Memastikan aplikasi tetap dapat dijalankan. |

---

## 📄 License

Proyek ini didokumentasikan menggunakan **MIT License**. Pastikan file lisensi `LICENSE` tersedia pada repositori dan berisi teks lisensi yang sesuai agar distribusi proyek memiliki keterangan lisensi yang jelas.

---

<div align="center">

### NALAR

**A Hybrid Edge-Cloud AI Reasoning Studio**

Local preprocessing. Contextual memory. Cloud-powered reasoning.

<br />

**Developed & Maintained by**  
# Muhamad Adzky Maulana

<br />

<a href="https://github.com/kyyyyyykyyy">
  <img src="https://img.shields.io/badge/GitHub-Project_Repository-111827?style=flat-square&logo=github&logoColor=white" alt="GitHub Repository" />
</a>
<a href="https://aistudio.google.com/apikey">
  <img src="https://img.shields.io/badge/Google_AI_Studio-Gemini_API-4285F4?style=flat-square&logo=googlegemini&logoColor=white" alt="Google AI Studio" />
</a>

<br /><br />

<img
  src="https://capsule-render.vercel.app/api?type=waving&color=0:1d4ed8,55:101b35,100:050816&height=115&section=footer&animation=fadeIn"
  width="100%"
  alt="NALAR footer"
/>

</div>

<!-- ====================================================================== -->
<!-- End of NALAR README                                                    -->
<!-- ====================================================================== -->