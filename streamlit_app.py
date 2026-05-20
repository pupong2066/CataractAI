import streamlit as st

import streamlit as stream
from PIL import Image
import time

# 1. Konfigurasi Halaman & Tema Warna via CSS
stream.set_page_config(
    page_title="FruitRipeAI - Deteksi AI",
    page_icon="🍊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS untuk menyamakan tampilan dengan gambar (Gradasi Oranye & Font)
stream.markdown("""
    <style>
    /* Mengubah font global */
    html, body, [class*="css"] {
        font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
    }
    
    /* Header/Hero Section dengan gradasi oranye */
    .hero-container {
        background: linear-gradient(135deg, #FFB703 0%, #FB8500 100%);
        padding: 60px;
        border-radius: 15px;
        text-align: center;
        color: white;
        margin-bottom: 30px;
    }
    .hero-title {
        font-size: 3rem;
        font-weight: bold;
        margin-bottom: 10px;
    }
    .hero-subtitle {
        font-size: 1.2rem;
        opacity: 0.9;
    }
    
    /* Kartu Fitur & Cara Kerja */
    .card-box {
        background-color: #FFFDF6;
        border: 1px solid #FFEAA7;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        box-shadow: 0px 4px 6px rgba(0,0,0,0.02);
        height: 100%;
    }
    .circle-number {
        background-color: #FB8500;
        color: white;
        border-radius: 50%;
        width: 35px;
        height: 35px;
        display: flex;
        align-items: center;
        justify-content: center;
        margin: 0 auto 15px auto;
        font-weight: bold;
    }
    
    /* Footer */
    .footer-container {
        background-color: #1E293B;
        color: #94A3B8;
        padding: 40px;
        border-radius: 15px 15px 0 0;
        margin-top: 50px;
    }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# NAVBAR & HERO SECTION
# ==========================================
stream.markdown("""
    <div class="hero-container">
        <div class="hero-title">Deteksi Buah Anda</div>
        <div class="hero-subtitle">Unggah foto buah Anda untuk mendapatkan hasil analisis AI secara instan tentang tingkat kematangan buah.</div>
    </div>
""", unsafe_allow_html=True)

# ==========================================
# TENTANG FRUITRIPEAI
# ==========================================
stream.write("## Tentang FruitRipeAI")
col_about1, col_about2 = stream.columns([3, 2])

with col_about1:
    stream.write(
        "FruitRipeAI adalah aplikasi berbasis kecerdasan buatan yang dirancang untuk "
        "membantu Anda mendeteksi tingkat kematangan buah dengan mudah dan akurat."
    )
    stream.write(
        "Menggunakan teknologi deep learning dan computer vision terkini, aplikasi kami "
        "dapat menganalisis gambar buah dan memberikan hasil yang dapat diandalkan dalam hitungan detik."
    )
    
    # Statistik singkat
    c1, c2, c3 = stream.columns(3)
    c1.metric(label="Akurasi", value="95%")
    c2.metric(label="Proses", value="<1s")
    c3.metric(label="Pengguna", value="10K+")

with col_about2:
    # Menggunakan gambar placeholder dari Unsplash yang mirip dengan isi keranjang buah di sketsamu
    stream.image("https://images.unsplash.com/photo-1619546813926-a78fa6372cd2?q=80&w=600", use_container_width=True)

stream.markdown("---")

# ==========================================
# BAGAIMANA CARA KERJANYA?
# ==========================================
stream.markdown("<h2 style='text-align: center;'>Bagaimana Cara Kerjanya?</h2>", unsafe_allow_html=True)
stream.markdown("<p style='text-align: center; color: gray;'>Proses deteksi yang sederhana dan cepat</p>", unsafe_allow_html=True)

step1, step2, step3, step4 = stream.columns(4)
with step1:
    stream.markdown('<div class="card-box"><div class="circle-number">1</div><b>Upload Gambar</b><br><small>Unggah foto buah yang jelas dan fokus</small></div>', unsafe_allow_html=True)
with step2:
    stream.markdown('<div class="card-box"><div class="circle-number">2</div><b>AI Analisis</b><br><small>Model YOLO memproses gambar</small></div>', unsafe_allow_html=True)
with step3:
    stream.markdown('<div class="card-box"><div class="circle-number">3</div><b>Deteksi</b><br><small>Identifikasi kematangan buah secara otomatis</small></div>', unsafe_allow_html=True)
with step4:
    stream.markdown('<div class="card-box"><div class="circle-number">4</div><b>Hasil Akurat</b><br><small>Lihat hasil dengan confidence score</small></div>', unsafe_allow_html=True)

stream.markdown("---")

# ==========================================
# FITUR LENGKAP
# ==========================================
stream.markdown("<h2 style='text-align: center;'>Fitur Lengkap</h2>", unsafe_allow_html=True)
stream.markdown("<p style='text-align: center; color: gray;'>Berbagai fitur yang dirancang untuk memberikan pengalaman deteksi terbaik</p>", unsafe_allow_html=True)

f1, f2, f3, f4 = stream.columns(4)
f1.markdown('<div class="card-box">📤<br><b>Upload Mudah</b><br><small>Drag & drop atau klik untuk mengunggah gambar.</small></div>', unsafe_allow_html=True)
f2.markdown('<div class="card-box">⚡<br><b>Proses Kilat</b><br><small>Hasil deteksi dalam waktu kurang dari 1 detik.</small></div>', unsafe_allow_html=True)
f3.markdown('<div class="card-box">🔟<br><b>Confidence Score</b><br><small>Menampilkan tingkat kepercayaan hasil deteksi.</small></div>', unsafe_allow_html=True)
f4.markdown('<div class="card-box">🎯<br><b>Akurat & Terpercaya</b><br><small>Hasil ditampilkan dengan bounding box yang jelas.</small></div>', unsafe_allow_html=True)

stream.markdown("---")

# ==========================================
# AREA DETEKSI (DRAG & DROP)
# ==========================================
stream.markdown("<h3 style='text-align: center;'>Mulai Deteksi Sekarang</h3>", unsafe_allow_html=True)

uploaded_file = stream.file_uploader("Drag & Drop atau Klik untuk mengunggah gambar buah (JPG, PNG, JPEG)", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    
    # Layout pembagian hasil seperti di gambar kedua
    col_img, col_res = stream.columns(2)
    
    with col_img:
        stream.subheader("🖼️ Gambar Input")
        stream.image(image, use_container_width=True)
        
    with col_res:
        stream.subheader("📊 Hasil Deteksi")
        
        # Simulasi Loading Tombol Analisis
        if stream.button("Analisis Sekarang", type="primary"):
            with stream.spinner('Model AI sedang menganalisis...'):
                time.sleep(1) # Simulasi delay loading
            
            # Box Hasil Sukses Hijau
            stream.success("### Deteksi Berhasil!")
            
            # Di sini nanti kamu bisa masukkan logika pemanggilan model aslimu
            # Contoh Dummy Output:
            stream.info("**Hasil:** Buah Matang (Atau sesuaikan ke Katarak jika ini proyek Katarak)")
            stream.metric(label="Confidence Score", value="91.78%")
            stream.write("Buah Anda siap dikonsumsi.")

# ==========================================
# FOOTER SECTION
# ==========================================
stream.markdown("""
    <div class="footer-container">
        <div style="display: flex; justify-content: space-between;">
            <div>
                <h4>🍊 FruitRipeAI</h4>
                <p><small>Deteksi kematangan buah dengan teknologi AI terdepan.</small></p>
            </div>
            <div>
                <h4>Tautan Cepat</h4>
                <p><small>Beranda | Tentang | Fitur | Deteksi</small></p>
            </div>
            <div>
                <h4>Kontak</h4>
                <p><small>📧 info@fruitripeai.id<br>📞 +62 812-3456-7890<br>📍 Jakarta, Indonesia</small></p>
            </div>
        </div>
        <hr style="border-color: #334155;">
        <p style="text-align: center; font-size: 0.8rem;">© 2026 FruitRipeAI. All rights reserved.</p>
    </div>
""", unsafe_allow_html=True)
