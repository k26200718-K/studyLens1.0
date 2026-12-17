import streamlit as st
import os

st.set_page_config(page_title="StudyLens", page_icon="🔍", layout="wide")

# ---------- CSS - NEW DESIGN ----------
st.markdown("""
<style>
.stApp { background: #F1F5F9; }
.hero { background: linear-gradient(135deg,#0F2340 0%,#1E3A8A 55%,#0EA5A0 100%); padding: 35px 30px; border-radius: 20px; color: white; }
.hero h1 { font-size: 44px; margin: 5px 0; }
.hero p { font-size: 17px; opacity: 0.9; }
.card { background: white; padding: 20px; border-radius: 16px; box-shadow: 0 4px 14px rgba(0,0,0,0.08); border-left: 6px solid #0EA5A0; margin-bottom: 14px; }
.card-blue { border-left-color: #2563EB; }
.card-yellow { border-left-color: #F2B705; }
.card-purple { border-left-color: #7C3AED; }
.stButton>button { background: #0EA5A0; color: white; border-radius: 12px; padding: 12px; font-size: 17px; font-weight: 700; border: none; width: 100%; }
.badge { background: #E0F2FE; color: #0F2340; padding: 5px 12px; border-radius: 20px; font-weight: 700; margin-right: 6px; font-size: 13px; }
a { color: #1E3A8A; font-weight: 600; }
</style>
""", unsafe_allow_html=True)

# ---------- HERO ----------
st.markdown("""
<div class="hero">
<div>🔍 STUDYLENS</div>
<h1>Learn Smarter, Not Harder.</h1>
<p>Your AI Smart Learning Companion — Understand • Learn • Watch • Practice • Quiz</p>
<span class="badge">✨ AI Powered</span><span class="badge">🎥 Videos</span><span class="badge">🧠 Quiz</span><span class="badge">🌍 Multi-Language</span>
</div>
""", unsafe_allow_html=True)
st.write("")

# ---------- API KEYS ----------
# Streamlit Cloud -> Settings -> Secrets me idu haki, local nalli .env
GEMINI_KEY = st.secrets.get("GEMINI_API_KEY", "") if hasattr(st, "secrets") else ""
SERP_KEY = st.secrets.get("SERPAPI_KEY", "") if hasattr(st, "secrets") else ""
if not GEMINI_KEY:
    GEMINI_KEY = os.getenv("GEMINI_API_KEY", "")
if not SERP_KEY:
    SERP_KEY = os.getenv("SERPAPI_KEY", "")

# ---------- INPUT ----------
c1, c2 = st.columns([3, 1])
with c1:
    topic = st.text_input("🔎 Enter a topic", placeholder="e.g. Photosynthesis, Python, Trigonometry...")
with c2:
    lang = st.selectbox("🌍 Language", ["English", "Kannada", "Hindi", "Tamil", "Telugu", "Telugu", "Malayalam"])
learn = st.button("🚀 Start Learning")

# ---------- GEMINI ----------
def ask_gemini(prompt):
    try:
        import google.generativeai as genai
        genai.configure(api_key=GEMINI_KEY)
        model = genai.GenerativeModel("gemini-1.5-flash")
        res = model.generate_content(prompt)
        return res.text
    except Exception as e:
        return f"⚠️ Gemini error: {e}\n\nPlease check GEMINI_API_KEY in Streamlit Secrets."

# ---------- SERPAPI ----------
def serp_search(query, tbm=None):
    try:
        from serpapi import GoogleSearch
        params = {"q": query, "api_key": SERP_KEY, "num": 5}
        if tbm:
            params["tbm"] = tbm
        s = GoogleSearch(params)
        return s.get_dict()
    except Exception as e:
        return {"error": str(e)}

if learn and topic:
    st.success(f"Learning: **{topic}** in **{lang}**")
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["📖 Understand", "📚 Learn", "🎥 Watch", "✍️ Practice", "🧠 Quiz"])

    with tab1:
        with st.spinner("AI is explaining..."):
            exp = ask_gemini(f"Explain '{topic}' in {lang} in simple beginner-friendly way. Use headings, bullet points, 1 example, and 1 real-life example. Keep it clear for college students.")
        st.markdown(f'<div class="card card-blue"><h3>📖 Understand - {topic}</h3><p>{exp.replace(chr(10), "<br>")}</p></div>', unsafe_allow_html=True)

    with tab2:
        st.markdown('<div class="card"><h3>📚 Learn - Best Resources</h3></div>', unsafe_allow_html=True)
        data = serp_search(f"{topic} tutorial learn")
        if "organic_results" in data:
            for r in data["organic_results"][:5]:
                st.markdown(f"**[{r.get('title','Link')}]({r.get('link','#')})**<br>{r.get('snippet','')}", unsafe_allow_html=True)
                st.write("---")
        else:
            st.info("No web results found. Check SERPAPI_KEY in Secrets.")

    with tab3:
        st.markdown('<div class="card card-yellow"><h3>🎥 Watch - Video Lessons</h3></div>', unsafe_allow_html=True)
        vdata = serp_search(f"{topic} tutorial", tbm="vid")
        if "video_results" in vdata:
            for v in vdata["video_results"][:5]:
                st.markdown(f"**[{v.get('title','Video')}]({v.get('link','#')})** - {v.get('channel','')}", unsafe_allow_html=True)
        else:
            # fallback: youtube search link
            st.markdown(f"[▶️ Search '{topic}' on YouTube](https://www.youtube.com/results?search_query={topic.replace(' ','+')}+tutorial)")

    with tab4:
        st.markdown('<div class="card card-purple"><h3>✍️ Practice</h3><p>✅ Step 1: Read the explanation again<br>✅ Step 2: Write concept in your own words<br>✅ Step 3: Try 1 example without seeing notes<br>✅ Step 4: Take the Quiz</p></div>', unsafe_allow_html=True)
        st.text_area("✍️ Write what you understood:", placeholder="Type here...")

    with tab5:
        st.markdown('<div class="card card-blue"><h3>🧠 Quiz</h3></div>', unsafe_allow_html=True)
        with st.spinner("Creating quiz..."):
            quiz_text = ask_gemini(f"Create 5 multiple choice questions on '{topic}' in {lang}. Format: Q1. Question? A) B) C) D) Answer: X. Keep simple.")
        st.write(quiz_text)

elif learn and not topic:
    st.warning("Please enter a topic first.")

st.markdown("---")
st.markdown("<center>StudyLens • Learn smarter. Explore further. Grow with confidence.</center>", unsafe_allow_html=True)
