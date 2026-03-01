import streamlit as st
import yt_dlp
import os

# تصميم الواجهة بشكل احترافي
st.set_page_config(page_title="Universal Downloader", page_icon="📥", layout="centered")

st.markdown("""
    <style>
    .stButton>button { width: 100%; border-radius: 20px; height: 3em; background-color: #FF4B4B; color: white; }
    .stTextInput>div>div>input { border-radius: 15px; }
    </style>
    """, unsafe_allow_html=True)

st.title("🌐 World Downloader Pro")
st.info("يدعم: YouTube, TikTok, Facebook, Instagram, Twitter")

url = st.text_input("", placeholder="الصق الرابط هنا...")

col1, col2 = st.columns(2)
with col1:
    quality = st.selectbox("الجودة", ["2160p (4K)", "1440p (2K)", "1080p", "720p", "480p"])
with col2:
    ext = st.selectbox("الصيغة", ["MP4", "MKV", "MP3 (صوت فقط)"])

if st.button("🚀 معالجة وتحميل"):
    if url:
        with st.spinner("جاري كسر التشفير وتحضير الرابط..."):
            try:
                # إعدادات المحرك (مأخوذة من أفضل مشاريع GitHub)
                q_map = {"2160p (4K)": "2160", "1440p (2K)": "1440", "1080p": "1080", "720p": "720", "480p": "480"}
                res = q_map[quality]
                
                ydl_opts = {
                    'format': f'bestvideo[height<={res}]+bestaudio/best' if ext != "MP3" else 'bestaudio/best',
                    'merge_output_format': 'mp4' if ext == "MP4" else 'mkv',
                    'outtmpl': 'downloads/%(title)s.%(ext)s',
                    'nocheckcertificate': True,
                    'source_address': '0.0.0.0',
                    'quiet': True
                }
                
                if ext == "MP3":
                    ydl_opts['postprocessors'] = [{
                        'key': 'FFmpegExtractAudio',
                        'preferredcodec': 'mp3',
                        'preferredquality': '192',
                    }]

                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    info = ydl.extract_info(url, download=True)
                    fn = ydl.prepare_filename(info)
                    
                    # تصحيح الامتداد في حالة الـ MP3
                    if ext == "MP3": fn = fn.rsplit('.', 1)[0] + '.mp3'
                    
                    with open(fn, "rb") as f:
                        st.download_button("📥 اضغط هنا لحفظ الملف", f, file_name=os.path.basename(fn))
                    st.success("جاهز للحفظ!")
                    
            except Exception as e:
                st.error(f"فشل التحميل: {e}")
    else:
        st.warning("أدخل رابطاً صالحاً أولاً")
