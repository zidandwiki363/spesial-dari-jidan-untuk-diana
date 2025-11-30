import streamlit as st
from datetime import datetime

# Konfigurasi halaman
st.set_page_config(
    page_title="Hadiah Sederhana Untuk Kamu Yang Istimewa",
    page_icon="💝",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# CSS styling dengan background pink soft yang lebih estetik
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&family=Poppins:wght@300;400;500;600&display=swap');
    
    .main {
        background: linear-gradient(135deg, #ffeef8 0%, #ffe5f1 25%, #ffd4e8 50%, #ffc3de 75%, #ffb3d9 100%);
        padding: 2rem 1rem;
    }
    
    .block-container {
        padding-top: 3rem;
        padding-bottom: 3rem;
        max-width: 900px;
    }
    
    /* Sembunyikan elemen Streamlit default */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Styling tombol */
    .stButton>button {
        background: linear-gradient(135deg, #ff9fc5 0%, #ffb3d4 100%);
        color: white;
        border: none;
        padding: 16px 40px;
        text-align: center;
        font-size: 16px;
        font-weight: 600;
        font-family: 'Poppins', sans-serif;
        margin: 8px 4px;
        cursor: pointer;
        border-radius: 30px;
        width: 100%;
        max-width: 240px;
        transition: all 0.4s ease;
        box-shadow: 0 4px 15px rgba(255, 107, 139, 0.3);
        letter-spacing: 0.5px;
    }
    
    .stButton>button:hover {
        background: linear-gradient(135deg, #ff85b3 0%, #ff9fc5 100%);
        transform: translateY(-3px);
        box-shadow: 0 6px 25px rgba(255, 107, 139, 0.5);
    }
    
    .stButton>button:active {
        transform: translateY(-1px);
    }
    
    /* Typography */
    .title {
        text-align: center;
        font-size: 3em;
        margin: 40px 0 25px 0;
        font-weight: 700;
        font-family: 'Playfair Display', serif;
        color: #d63384;
        text-shadow: 2px 2px 4px rgba(214, 51, 132, 0.1);
        line-height: 1.3;
        letter-spacing: 1px;
    }
    
    .subtitle {
        text-align: center;
        font-size: 1.4em;
        margin: 25px 0;
        font-weight: 500;
        font-family: 'Poppins', sans-serif;
        color: #d63384;
        letter-spacing: 0.5px;
    }
    
    .message {
        text-align: center;
        font-size: 1.15em;
        line-height: 1.8;
        margin: 30px auto;
        padding: 30px 40px;
        background: rgba(255, 255, 255, 0.65);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        color: #5a5a5a;
        font-family: 'Poppins', sans-serif;
        font-weight: 400;
        box-shadow: 0 8px 32px rgba(214, 51, 132, 0.15);
        border: 1px solid rgba(255, 255, 255, 0.6);
        max-width: 700px;
    }
    
    .message strong {
        color: #d63384;
        font-weight: 600;
    }
    
    /* Container untuk tombol */
    .button-container {
        display: flex;
        justify-content: center;
        gap: 20px;
        margin: 40px 0;
        flex-wrap: wrap;
    }
    
    /* Divider styling */
    hr {
        margin: 40px 0;
        border: none;
        height: 1px;
        background: linear-gradient(90deg, transparent, rgba(214, 51, 132, 0.3), transparent);
    }
    
    /* Gallery styling */
    .stImage {
        border-radius: 18px;
        overflow: hidden;
        box-shadow: 0 6px 20px rgba(214, 51, 132, 0.2);
        transition: all 0.3s ease;
        margin-bottom: 20px;
    }
    
    .stImage:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 30px rgba(214, 51, 132, 0.35);
    }
    
    /* Caption styling */
    .stImage > div {
        font-family: 'Poppins', sans-serif;
        color: #d63384;
        font-weight: 500;
        margin-top: 10px;
        text-align: center;
    }
    
    /* Footer styling */
    .footer-text {
        text-align: center;
        color: rgba(214, 52, 132, 0.7);
        font-family: 'Poppins', sans-serif;
        font-size: 0.95em;
        font-weight: 400;
        margin-top: 50px;
        padding: 20px;
        letter-spacing: 0.5px;
    }
    
    /* Gallery header */
    h3 {
        text-align: center;
        font-family: 'Playfair Display', serif;
        color: #d63384;
        font-size: 1.8em;
        margin: 30px 0;
        font-weight: 600;
    }
    
    /* Spacing untuk columns */
    [data-testid="column"] {
        padding: 0 10px;
    }
    
    /* Animasi fade in */
    @keyframes fadeIn {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .main > div {
        animation: fadeIn 0.6s ease-out;
    }
</style>
""", unsafe_allow_html=True)

# Inisialisasi session state
if 'page' not in st.session_state:
    st.session_state.page = 'main'

def main_page():
    st.markdown('<div class="title">💝 Happy Anniversary Kedua Kita Sayangg 💝</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="message">Hadiah Sederhana Untuk Kamu yang Istimewa Sayangg ✨</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="subtitle">Kamu Mau Liat Hadiahnya Tida Sayang?</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Tombol pilihan dengan spacing lebih baik
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        col_a, col_b = st.columns(2)
        with col_a:
            if st.button("Mau Dongg 💖", key="yes_main"):
                st.session_state.page = 'gift_menu'
                st.rerun()
        with col_b:
            if st.button("GAMAU 😝", key="no_main"):
                st.session_state.page = 'no_thanks'
                st.rerun()

def no_thanks_page():
    st.markdown('<div class="title">💔 Really? 💔</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="message">Pacarmu yang lucu udah buatain ini spesial untukmu lochh.. 🥺<br><br>Come on, give it a chance! 💕</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Tombol return di tengah
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("↩️ Kembali", key="return_main"):
            st.session_state.page = 'main'
            st.rerun()

def gift_menu_page():
    st.markdown('<div class="title">🎁 Ini Untukmu Dianakuuu! 🎁</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="message">Semoga kamu sukak yaaah. I love you! 💕</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown('<div class="subtitle">✨ Hadiah Untuk Kamuhhh ✨</div>', unsafe_allow_html=True)
    
    # Container dengan padding untuk center tombol-tombol
    col_left, col_center, col_right = st.columns([1, 3, 1])
    
    with col_center:
        # Baris pertama - 2 tombol
        col1, col2 = st.columns(2, gap="large")
        with col1:
            if st.button("💌 Love Letter", key="love_letter_btn", use_container_width=True):
                st.session_state.page = 'love_letter'
                st.rerun()
        with col2:
            if st.button("❤️ Pesan Spesial", key="message_btn", use_container_width=True):
                st.session_state.page = 'special_message'
                st.rerun()
        
        # Baris kedua - 2 tombol
        col3, col4 = st.columns(2, gap="large")
        with col3:
            if st.button("🎵 Musik Untukmu", key="music_btn", use_container_width=True):
                st.session_state.page = 'music'
                st.rerun()
        with col4:
            if st.button("📸 Kenangan Kita", key="memories_btn", use_container_width=True):
                st.session_state.page = 'memories'
                st.rerun()
    
    st.markdown("---")
    
    # Tombol kembali di tengah
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("↩️ Kembali", key="back_main_menu"):
            st.session_state.page = 'main'
            st.rerun()

def love_letter_page():
    st.markdown('<div class="title">💌 Love Letter</div>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="message">
    <strong>Dianaku Sayangg,</strong><br><br>
    
    Happy Anniversary yang kedua kita sayangkuu! Dua tahun kita bersama adalah part 
    paling indah dalam hidup aku sayang. Ga kerasa yah kita udah dua tahun jadi pasangan 
    yang lucuwww.. kita kadang ketawa bareng, sedih bareng, bahkan kadang kita saling marahan,
    tapi aku tau kalo semua itu bagian dari cerita kita, dari situ kita belajar 
    gimana saling ngertiin satu sama lain dan gimana bikin hubungan kita bisa jadi lebih baik.<br><br>
    
    Maaf yaah kalo dalam dua tahun bersama ini aku sering bikin kamu kesel, bikin kamu marah, 
    makasih juga kamu selalu maafin aku yang kadang suka egois dan ga mau ngalah. 
    730 hari bersamamu, aku belajar bahwa cinta sejati bukan tentang kesempurnaan, 
    tapi tentang saling menerima, memaafkan dan tumbuh bersama. Tetap lucu dan sabar ya sayangkuuu. 
    Terimakasih atas semua kebaikan yang kamu kasih ke akuu. I Love You So Muchhh <3 <br><br>
    
    <strong>Forever yours,</strong><br>
    Pacarmu yang nyebelin 💕
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Tombol return di tengah
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("↩️ Kembali", key="back_love_letter"):
            st.session_state.page = 'gift_menu'
            st.rerun()

def special_message_page():
    st.markdown('<div class="title">❤️ Pesan Spesial</div>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="message">
    <strong>Pesan Spesial Untukmu Perempuanku</strong><br><br>
    
    <strong>Kamu adalah:</strong><br>
    💫 Teman Terbaikku<br>
    💖 Penyemangatku<br>
    ✨ My favorite person<br>
    🏡 Rumahku<br>
    🌟 Segalanya Buatku<br><br>
    
    Terimakasih kamu udah hadir dalam hidup aku, hadirnya kamu membuat hidupku penuh warna sayang 💖. 
    I love you more than words can express! 💫<br><br>
    
    Aku ga nyangka aku bisa bersamamu sejauh ini, dari yang awalnya kita cuma temen sekelas. 
    Aku harap kita bisa terus merayakan hari ini setiap tahun sayangg. 🌟
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Tombol return di tengah
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("↩️ Kembali", key="back_message"):
            st.session_state.page = 'gift_menu'
            st.rerun()

def music_page():
    st.markdown('<div class="title">🎵 Musik Untukmu</div>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="message">
    <strong>Lagu Spesial Dariku Hanya Untukmu</strong><br><br>
    Tekan Putar dan Dengarkan Musik yang aku Nyanyiin... 💕
    </div>
    """, unsafe_allow_html=True)
    
    # Audio player untuk rekaman suara
    try:
        audio_file = open('our_song.mp3', 'rb')
        audio_bytes = audio_file.read()
        st.audio(audio_bytes, format='audio/mp3')
        audio_file.close()
    except FileNotFoundError:
        st.warning("🎵 Audio file 'our_song.mp3' tidak ditemukan. Pastikan file ada di folder yang sama dengan kode ini.")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.markdown("""
    <div class="message">
    <em>"I would never fall in love again until I found her
    I said, "I would never fall unless it's you I fall into"
    I was lost within the darkness, but then I found her
    I found you..."</em><br><br>
    
    Lirik Ini Aku Nyanyiin Spesial Aku Nyanyikan Hanya Untukmu 🎶<br><br>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Tombol return di tengah
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("↩️ Kembali", key="back_music"):
            st.session_state.page = 'gift_menu'
            st.rerun()

def memories_page():
    st.markdown('<div class="title">📸 Kenangan Kita</div>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="message">
    <strong>Kenangan Manis Saat Bersama Denganmu</strong><br><br>
    Ada Kenangan Indah Yang Kita Simpan Dalam Setiap Foto Ini... 💕
    </div>
    """, unsafe_allow_html=True)
    
    # Grid foto 3x6 dengan spacing konsisten
    st.markdown("### ✨ Sedikit Momen Saat Bersamamu ✨")
    
    # Baris 1
    col1, col2, col3 = st.columns(3, gap="medium")
    with col1:
        st.image("foto1.png", caption="Gymdate 💪🤭", use_container_width=True)
    with col2:
        st.image("foto2.png", caption="Yearbook SMA 📸", use_container_width=True)
    with col3:
        st.image("foto3.png", caption="Foto Studio 📷", use_container_width=True)
    
    # Baris 2
    col4, col5, col6 = st.columns(3, gap="medium")
    with col4:
        st.image("foto4.png", caption="Mam Steak 🥩", use_container_width=True)
    with col5:
        st.image("foto5.png", caption="Jalan jalan 🤩🛵", use_container_width=True)
    with col6:
        st.image("foto6.png", caption="Pantaiii 🌊", use_container_width=True)
    
    # Baris 3
    col7, col8, col9 = st.columns(3, gap="medium")
    with col7:
        st.image("foto7.png", caption="Maemm 🤩🍴", use_container_width=True)
    with col8:
        st.image("foto8.png", caption="My Birthday 🎂", use_container_width=True)
    with col9:
        st.image("foto9.png", caption="Fotoboth 📸", use_container_width=True)
    
    # Baris 4
    col10, col11, col12 = st.columns(3, gap="medium")
    with col10:
        st.image("foto10.png", caption="Ngapell 🤭😙", use_container_width=True)
    with col11:
        st.image("foto11.png", caption="Nontonn🍿", use_container_width=True)
    with col12:
        st.image("foto12.png", caption="Pantai lagii 🌊", use_container_width=True)
    
    # Baris 5
    col13, col14, col15 = st.columns(3, gap="medium")
    with col13:
        st.image("foto13.png", caption="Jogjaa 🛵", use_container_width=True)
    with col14:
        st.image("foto14.png", caption="Maem Steakk 🥩", use_container_width=True)
    with col15:
        st.image("foto15.png", caption="My Birthday 🎂", use_container_width=True)
    
    # Baris 6
    col16, col17, col18 = st.columns(3, gap="medium")
    with col16:
        st.image("foto16.png", caption="Jalan jalan 🤩🛵", use_container_width=True)
    with col17:
        st.image("foto17.png", caption="Lucuww 🤏😙", use_container_width=True)
    with col18:
        st.image("foto18.png", caption="Slebeww 😎", use_container_width=True)
    
    st.markdown("""
    <div class="message">
    Setiap momen ini menjadi bab berharga dalam kisah kita selama dua tahun ini. 
    Aku sangat bahagia bisa berbagi senyum dan tawa bersamamu di setiap momen, 
    dan aku tidak sabar untuk membuat lebih bnayak momen indah lainnya bersamamu! ✨
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Tombol return di tengah
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("↩️ Kembali", key="back_memories"):
            st.session_state.page = 'gift_menu'
            st.rerun()

# Routing berdasarkan session state
if st.session_state.page == 'main':
    main_page()
elif st.session_state.page == 'no_thanks':
    no_thanks_page()
elif st.session_state.page == 'gift_menu':
    gift_menu_page()
elif st.session_state.page == 'love_letter':
    love_letter_page()
elif st.session_state.page == 'special_message':
    special_message_page()
elif st.session_state.page == 'music':
    music_page()
elif st.session_state.page == 'memories':
    memories_page()

# Footer
st.markdown("---")
st.markdown('<div class="footer-text">Dibuat oleh Jidan, pacarmu yang lucu 😙 • November 30, 2025</div>', unsafe_allow_html=True)