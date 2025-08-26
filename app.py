
import streamlit as st
import pandas as pd
from datetime import date, timedelta
import os

# ---------------------------
# Basic setup
# ---------------------------
st.set_page_config(page_title="Kos Pak Sudarto", page_icon="🏡", layout="wide")

# Ensure data folder exists
DATA_DIR = "data"
REVIEWS_CSV = os.path.join(DATA_DIR, "reviews.csv")
BOOKINGS_CSV = os.path.join(DATA_DIR, "bookings.csv")
for path in [REVIEWS_CSV, BOOKINGS_CSV]:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if not os.path.exists(path):
        pd.DataFrame().to_csv(path, index=False)

# Load persisted data safely
def safe_read_csv(path):
    try:
        df = pd.read_csv(path)
        return df
    except Exception:
        return pd.DataFrame()

reviews_df = safe_read_csv(REVIEWS_CSV)
bookings_df = safe_read_csv(BOOKINGS_CSV)

# ---------------------------
# Theme-ish CSS
# ---------------------------
st.markdown("""
    <style>
    .title-hero {
        font-size: 2.2rem;
        font-weight: 800;
        letter-spacing: .3px;
        margin-bottom: .2rem;
    }
    .subtitle-hero {
        font-size: 1rem;
        opacity: .85;
        margin-bottom: 1.2rem;
    }
    .room-card {
        padding: 1rem;
        border-radius: 1.2rem;
        border: 1px solid rgba(0,0,0,0.06);
        box-shadow: 0 10px 30px rgba(0,0,0,0.06);
        background: linear-gradient(180deg, rgba(255,255,255,.9), rgba(255,255,255,.98));
    }
    .pill {
        display: inline-block;
        padding: .2rem .6rem;
        border-radius: 999px;
        font-size: .75rem;
        border: 1px solid rgba(0,0,0,0.08);
        margin-right: .3rem;
        margin-bottom: .3rem;
    }
    .star {
        font-size: 1.1rem;
        margin-right: .15rem;
    }
    .review {
        padding: .8rem 1rem;
        background: rgba(0,0,0,0.03);
        border-radius: .8rem;
        margin-bottom: .7rem;
    }
    </style>
""", unsafe_allow_html=True)

# ---------------------------
# Helper(s)
# ---------------------------
def render_stars(rating: float) -> str:
    # rating in [0..5], can be float (e.g., 4.2)
    full = int(rating)
    half = 1 if (rating - full) >= 0.5 and full < 5 else 0
    empty = 5 - full - half
    return "⭐" * full + ("✨" if half else "") + "☆" * empty

def avg_rating(df: pd.DataFrame) -> float:
    if df is None or df.empty or "rating" not in df.columns:
        return 0.0
    return round(df["rating"].astype(float).clip(0,5).mean(), 2)

def persist_df(df: pd.DataFrame, path: str):
    try:
        df.to_csv(path, index=False)
    except Exception:
        pass

# ---------------------------
# Sidebar (Navigation)
# ---------------------------
st.sidebar.title("🏡 Kos Pak Sudarto")
page = st.sidebar.radio("Menu", ["Beranda", "Kamar & Fasilitas", "Ulasan & Rating", "Booking Sekarang"])
st.sidebar.markdown("---")
st.sidebar.caption("Tip: Klik ⭐ di menu ulasan untuk kasih bintang.\n\nApp by Streamlit + Python")

# ---------------------------
# Header
# ---------------------------
st.markdown('<div class="title-hero">Kos Pak Sudarto: nyaman, hemat, dan kos anti ribet, cocok buat anak mager ✨</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle-hero">#CepaTanggap #Bersih #Aman #BebasNgekos #DompetAman</div>', unsafe_allow_html=True)

colA, colB = st.columns([1.2, 1])
with colA:
    st.write(
        "Di sini, tidur nyenyak itu standar, wifi kencang itu wajib, dan tetangga asik itu bonus.\n"
        "Kos nyaman buat pulang setelah lembur panjang karena tidur nyenyak itu hak setiap pekerja. Gaskeun!"
    )
with colB:
    st.metric("Rating Rata-rata", f"{avg_rating(reviews_df)} / 5", render_stars(avg_rating(reviews_df)))

st.markdown("---")

# ---------------------------
# Content: Pages
# ---------------------------

if page == "Beranda":
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<div class="room-card">', unsafe_allow_html=True)
        st.subheader("Lokasi 🔍")
        st.write("Dekat masjid, minimarket, dan warteg legendaris. Jalan kaki = cardio gratis.")
        st.markdown('</div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="room-card">', unsafe_allow_html=True)
        st.subheader("Keamanan 🔐")
        st.write("Akses pintu gerbang dan kamar. Kalau sendal ilang, itu karena sendalnya kece.")
        st.markdown('</div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="room-card">', unsafe_allow_html=True)
        st.subheader("Bebas Ribet 🧼")
        st.write("Laundry partner, tukang galon, dan abang nasi goreng langganan siap membantu.")
        st.markdown('</div>', unsafe_allow_html=True)

elif page == "Kamar & Fasilitas":
    rooms = [
        {
            "name": "Single Cozy",
            "price": 900000,
            "desc": "Cocok untuk pejuang skripsi & me-time enthusiast.",
            "tags": ["Kasur empuk", "Meja belajar", "Kamar mandi luar", "Wifi"]
        },
        {
            "name": "Single Plus",
            "price": 1200000,
            "desc": "Lebih lega, lebih bahagia. Cocok untuk duo monitor.",
            "tags": ["Kamar mandi dalam", "AC", "Meja kerja", "Wifi ngebut"]
        },
        {
            "name": "Deluxe Sanctum",
            "price": 1600000,
            "desc": "Estetika kamar untuk konten #RoomTour tiap hari.",
            "tags": ["Queen bed", "Jendela besar", "AC", "Meja kerja premium", "Kamar mandi dalam"]
        },
    ]

    c = st.container()
    for r in rooms:
        st.markdown('<div class="room-card">', unsafe_allow_html=True)
        r1, r2 = st.columns([2,1])
        with r1:
            st.subheader(f"{r['name']} — Rp{r['price']:,}/bulan")
            st.caption(r["desc"])
            st.write(" ".join([f"<span class='pill'>{t}</span>" for t in r["tags"]]), unsafe_allow_html=True)
        with r2:
            st.write(" ")
            st.write(" ")
            if st.button(f"Booking {r['name']}"):
                st.session_state["pref_room"] = r["name"]
                st.success(f"Prefilled: {r['name']}. Buka tab 'Booking Sekarang' di sidebar ✨")
        st.markdown('</div>', unsafe_allow_html=True)
        st.write("")

elif page == "Ulasan & Rating":
    st.subheader("Kasih Bintang ⭐")
    # Use a slider to choose star rating
    rating = st.slider("Seberapa puas kamu dengan kos ini?", min_value=1, max_value=5, value=5)
    nama = st.text_input("Nama panggilan (biar akrab):", value="Anon Kreatif")
    komen = st.text_area("Tulis ulasan kamu (bebas tapi sopan ya):", height=120, placeholder="Wifi ngebut, Cepat tanggap, pemilik kos ramah banget!")
    if st.button("Kirim Ulasan"):
        new_row = pd.DataFrame([{"nama": nama, "rating": rating, "komentar": komen}])
        if reviews_df is None or reviews_df.empty:
            reviews_df = new_row
        else:
            reviews_df = pd.concat([reviews_df, new_row], ignore_index=True)
        persist_df(reviews_df, REVIEWS_CSV)
        st.success("Makasih! Ulasanmu jadi bahan semangat dan evaluasi kami 🫶")
    st.markdown("---")

    st.subheader(f"Semua Ulasan ({len(reviews_df) if reviews_df is not None else 0})")
    if reviews_df is not None and not reviews_df.empty:
        # Show newest first
        for _, row in reviews_df.iloc[::-1].iterrows():
            st.markdown(f"<div class='review'><b>{row.get('nama','Tamu')}</b> — <span class='star'>{render_stars(float(row.get('rating',0)))}</span><br>{row.get('komentar','')}</div>", unsafe_allow_html=True)
    else:
        st.info("Belum ada ulasan. Jadilah yang pertama dan tinggalkan jejak kebaikan 😎")

elif page == "Booking Sekarang":
    st.subheader("Form Booking Kos 🗓️")
    with st.form("booking_form", clear_on_submit=False):
        col1, col2 = st.columns(2)
        with col1:
            kamar = st.selectbox(
                "Pilih tipe kamar",
                ["Single Cozy", "Single Plus", "Deluxe Sanctum"],
                index=["Single Cozy","Single Plus","Deluxe Sanctum"].index(st.session_state.get("pref_room","Single Cozy"))
            )
            nama = st.text_input("Nama lengkap")
            phone = st.text_input("Nomor WA/HP")
        with col2:
            tanggal_masuk = st.date_input("Tanggal masuk", value=date.today()+timedelta(days=3))
            durasi = st.number_input("Durasi sewa (bulan)", min_value=1, max_value=24, value=6)
            metode = st.selectbox("Metode pembayaran", ["Transfer", "Cash", "E-Wallet"])

        catatan = st.text_area("Catatan tambahan (opsional)", placeholder="Minta kamar dekat jendela, lantai atas, dll.")

        submitted = st.form_submit_button("Kunci Kamar Sekarang 🔒")
        if submitted:
            new_booking = pd.DataFrame([{
                "kamar": kamar,
                "nama": nama,
                "phone": phone,
                "tanggal_masuk": str(tanggal_masuk),
                "durasi_bulan": int(durasi),
                "metode": metode,
                "catatan": catatan
            }])
            if bookings_df is None or bookings_df.empty:
                bookings_df = new_booking
            else:
                bookings_df = pd.concat([bookings_df, new_booking], ignore_index=True)
            persist_df(bookings_df, BOOKINGS_CSV)
            st.success("Mantap! Booking kamu tercatat. Admin akan menghubungi via WA/HP.")

    st.markdown("---")
    with st.expander("📋 Lihat daftar booking (admin)"):
        if bookings_df is not None and not bookings_df.empty:
            st.dataframe(bookings_df)
        else:
            st.info("Belum ada booking yang masuk.")

# Footer
st.markdown("---")
st.caption("Jangan cuma baca, coba rasakan sendiri kenyamanannya. Booking sekarang,sebelum kehabisan kamar! dibuat dengan ❤️")
