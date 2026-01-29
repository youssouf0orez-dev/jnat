import streamlit as st
import base64
import os

# 1. إعدادات الصفحة
st.set_page_config(page_title="Hogwarts Birthday Adventure", page_icon="🪄", layout="centered")

# --- دالة تحويل الموسيقى لكود مخفي ---
def get_audio_html(file_path):
    if os.path.exists(file_path):
        with open(file_path, "rb") as f:
            data = f.read()
            b64 = base64.b64encode(data).decode()
            return f"""
                <audio id="bg-audio" loop autoplay>
                    <source src="data:audio/mpeg;base64,{b64}" type="audio/mpeg">
                </audio>
                <script>
                    var audio = document.getElementById("bg-audio");
                    audio.volume = 0.4;
                    // فك قفل الصوت عند الضغط في أي مكان
                    window.addEventListener('click', function() {{
                        audio.play();
                    }}, {{ once: true }});
                </script>
            """
    return ""

# 2. التصميم السحري
style_code = """
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@400;700&family=Amiri&display=swap" rel="stylesheet">
<style>
    .stApp {
        background: linear-gradient(rgba(0,0,0,0.8), rgba(0,0,0,0.9)), 
                    url('https://www.transparenttextures.com/patterns/dark-matter.png');
        background-color: #050505; color: #d4af37; font-family: 'Amiri', serif;
    }
    h1, h2, h3 { font-family: 'Cinzel', serif !important; color: #d4af37 !important; text-align: center; }
    .stButton>button {
        background: linear-gradient(135deg, #740001 0%, #4a0000 100%) !important;
        color: #d4af37 !important; border: 2px solid #d4af37 !important;
        border-radius: 30px !important; font-family: 'Cinzel', serif;
        width: 100%; height: 3.5em;
    }
    audio { display: none; }
</style>
"""
st.markdown(style_code, unsafe_allow_html=True)

# إدارة حالة اللعبة
if 'started' not in st.session_state:
    st.session_state.started = False
if 'gate' not in st.session_state:
    st.session_state.gate = 1

# --- تشغيل الموسيقى بعد البدء ---
if st.session_state.started:
    audio_markup = get_audio_html("hogwarts_music.mp3")
    st.markdown(audio_markup, unsafe_allow_html=True)

# --- واجهة الترحيب ---
if not st.session_state.started:
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.title("🪄 مدرسة هوجورتس للسحر")
    st.markdown("""
        <div style='text-align: center; border: 2px solid #d4af37; padding: 30px; border-radius: 20px; background: rgba(30,30,30,0.4);'>
            <h2>دعوة رسمية</h2>
            <p style='font-size: 1.3rem;'>
                بمناسبة عيد ميلادكِ، البوابات الست تنتظركِ.<br>
                <b>اضغطي على الزر أدناه لتفعيل السحر وتشغيل الموسيقى.</b>
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    if st.button("✨ ابدأي المغامرة السحرية"):
        st.session_state.started = True
        st.rerun()

# --- نظام البوابات الست المعدل ---
elif st.session_state.gate <= 6:
    puzzles = {
        1: {
            "title": "البوابة الأولى: حادثة الماسحة", 
            "q": "في أي سنة وقعت حادثة الماسحة؟ عندما ضربتكِ فريدة بالماسحة؟", 
            "options": ["2018", "2017", "2020"], 
            "correct": "2017"
        },
        2: {
            "title": "البوابة الثانية: عقوبة الحمامات", 
            "q": "من ضحك بالفعل عندما حذرت المعلمة أن من يضحك بالدرس سيعاقب بتنظيف حمامات المدرسة؟", 
            "options": ["فريدة", "مينا", "فاطمة"], 
            "correct": "فريدة"
        },
        3: {
            "title": "البوابة الثالثة: رعب الاختراق", 
            "q": "موقف الخوف عند تنصيب البرنامج، في أي سنة حدث؟", 
            "options": ["2024", "2025", "2026"], 
            "correct": "2026"
        },
        4: {
            "title": "البوابة الرابعة: مغامرة القهوة", 
            "q": "ماذا حدث عندما جربتم القهوة أنتِ وفريدة لأول مرة؟", 
            "options": ["انكسر الفنجان", "وقعت القهوة بالخطأ", "هربتم ولم تدفعوا الحساب"], 
            "correct": "انكسر الفنجان"
        },
        5: {
            "title": "البوابة الخامسة: عودة فريدة", 
            "q": "أول شيء تقوم به فريدة عند رجوعها للبيت:", 
            "options": ["تذهب للنوم", "ارسال رسالة للاخر", "البحث عن مشاكل"], 
            "correct": "ارسال رسالة للاخر"
        },
        6: {
            "title": "البوابة السادسة: الختم الأخير", 
            "q": "بوابة عيد الميلاد.. هل أنتِ جاهزة لرؤية الهدايا؟", 
            "options": ["نعم!", "مستعدة جداً", "أريد الهدية!"], 
            "correct": "مستعدة جداً"
        }
    }

    p = puzzles[st.session_state.gate]
    st.markdown(f"<h3>{p['title']}</h3>", unsafe_allow_html=True)
    st.markdown(f"<p style='text-align:center;'>{p['q']}</p>", unsafe_allow_html=True)
    
    choice = st.radio("اختاري الإجابة:", p['options'], key=f"g{st.session_state.gate}")
    
    if st.button("نطق التعويذة ✨"):
        if choice == p['correct'] or st.session_state.gate == 6:
            st.balloons()
            st.session_state.gate += 1
            st.rerun()
        else:
            st.error("التعويذة فشلت.. حاولي تذكر الموقف!")

# --- شاشة الهدايا ---
else:
    st.markdown("<h1>🎊 عيد ميلاد سعيد! 🎊</h1>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        with st.expander("🎞️ هدية الذكريات"):
            st.video("https://youtu.be/rIBk9CKph_g?si=uQ26CEDskDTvKJS")
    with col2:
        with st.expander("🎵 الهدية الثانية"):
            st.link_button("الأغنية المفضلة 🎶", "https://youtu.be/hNltnEU8tow?si=eYvEt0k85-ZdOnyH")

    if st.button("🔄 إعادة المغامرة"):
        st.session_state.started = False
        st.session_state.gate = 1
        st.rerun()