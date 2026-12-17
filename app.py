import streamlit as st
import os
import requests
st.set_page_config(page_title="StudyLens", page_icon="🔍", layout="wide")
try:
    SERP_KEY = st.secrets.get("SERPAPI_KEY", "")
except:
    SERP_KEY = os.getenv("SERPAPI_KEY", "")
st.markdown("<style>.stApp{background:#EEF2FF;}.hero{background:linear-gradient(135deg,#0F2340,#1E3A8A 55%,#0EA5A0);padding:28px;border-radius:20px;color:white;}.block{background:white;padding:22px;border-radius:18px;box-shadow:0 6px 18px rgba(0,0,0,0.10);border-left:8px solid #0EA5A0;margin-bottom:16px;}.b-blue{border-left-color:#2563EB;}.b-yellow{border-left-color:#F2B705;}.b-purple{border-left-color:#7C3AED;}.b-pink{border-left-color:#EC4899;}.video{background:#FFFBEB;padding:14px;border-radius:14px;border:1px solid #FDE68A;margin-bottom:10px;}.quiz{background:white;padding:16px;border-radius:16px;border:1px solid #E0E7FF;margin-bottom:12px;}.stButton>button{background:#0EA5A0;color:white;border-radius:12px;padding:12px;font-size:17px;font-weight:700;border:none;width:100%;}.badge{background:#E0F2FE;color:#0F2340;padding:5px 12px;border-radius:20px;font-weight:700;margin-right:6px;}</style>", unsafe_allow_html=True)
st.markdown("<div class='hero'><div>🔍 STUDY LENS</div><h1>Learn in English - All in One</h1><p>Understand • Watch • Practice • Quiz</p><span class='badge'>🎥 Videos</span><span class='badge'>🧠 10 Question Quiz</span><span class='badge'>🇬🇧 English</span></div>", unsafe_allow_html=True)
st.write("")
topic = st.text_input("Type Python or C or Java above to start", placeholder="e.g. Python")
learn = st.button("Start Learning")
def get_points(t):
    low = t.lower().strip()
    if low == "sql": return ["SQL means Structured Query Language.", "SQL is used to talk to databases.", "Example: SELECT * FROM students;", "Used in MySQL, PostgreSQL.", "Start with SELECT, INSERT, UPDATE."]
    if low == "python": return ["Python is easy-to-learn language.", "Used for websites, apps, AI, data.", "Example: print('Hello') prints Hello.", "Simple syntax, big libraries.", "Used in Google, YouTube, Instagram."]
    if low == "c": return ["C is fast, powerful language.", "Called mother of languages.", "Example: printf('Hello'); prints Hello.", "Used for OS, games, embedded.", "Base for C++, Java, Python."]
    if low == "java": return ["Java is for Android apps.", "Write Once, Run Anywhere.", "Example: System.out.println('Hello');", "Secure, Object Oriented.", "Used in Android, Banking apps."]
    if low == "photosynthesis": return ["Photosynthesis is how plants make food.", "Plants use sunlight, water, CO2.", "Happens in leaves, in chlorophyll.", "Produces glucose + oxygen.", "Remember: Sunlight + Water + CO2 = Food."]
    if low in ["c++", "cpp"]: return ["C++ is extension of C.", "Used for games, software.", "Example: cout << 'Hello'; prints Hello.", "Fast, Object Oriented.", "Used in games, Adobe, Chrome."]
    if low == "html": return ["HTML makes web pages.", "Means HyperText Markup Language.", "Example: <h1>Hello</h1> shows heading.", "Base of every website.", "Used with CSS and JavaScript."]
    if low == "css": return ["CSS designs web pages.", "Means Cascading Style Sheets.", "Example: color: red; makes text red.", "Adds colour, layout, style.", "Used with HTML for design."]
    if low == "javascript": return ["JavaScript makes sites interactive.", "Runs in browser.", "Example: alert('Hello') shows popup.", "Used for buttons, animations.", "Used in every modern website."]
    return [t + " means its main definition.", t + " is used in real life and exams.", "Example: Try 1 example of " + t + ".", "Remember 1 key point of " + t + ".", "Revise " + t + " then take Quiz."]
def get_videos(t):
    try:
        from serpapi import GoogleSearch
        s = GoogleSearch({"q": t + " tutorial", "tbm": "vid", "api_key": SERP_KEY, "num": 5})
        return s.get_dict()
    except:
        return {}
if learn and topic:
    st.success("Learning: " + topic)
    t1, t2, t3, t4, t5, t6 = st.tabs(["Understand", "Watch", "Practice", "Quiz", "Explore", "Learn Path"])
    with t1:
        st.markdown("<div class='block b-blue'><h3>Understand - " + topic + "</h3></div>", unsafe_allow_html=True)
        pts = get_points(topic)
        st.markdown("<div class='block b-blue'><h3>1.</h3><p>" + pts[0] + "</p></div>", unsafe_allow_html=True)
        st.markdown("<div class='block b-blue'><h3>2.</h3><p>" + pts[1] + "</p></div>", unsafe_allow_html=True)
        st.markdown("<div class='block b-blue'><h3>3.</h3><p>" + pts[2] + "</p></div>", unsafe_allow_html=True)
        st.markdown("<div class='block b-blue'><h3>4.</h3><p>" + pts[3] + "</p></div>", unsafe_allow_html=True)
        st.markdown("<div class='block b-blue'><h3>5.</h3><p>" + pts[4] + "</p></div>", unsafe_allow_html=True)
    with t2:
        st.markdown("<div class='block b-yellow'><h3>Watch - Videos</h3><p>Watch 1 video</p></div>", unsafe_allow_html=True)
        v = get_videos(topic)
        if "video_results" in v and v["video_results"]:
            for x in v["video_results"][:5]:
                st.markdown("<div class='video'>" + x.get("title", "Video") + "</div>", unsafe_allow_html=True)
                st.video(x.get("link", ""))
        else:
            st.markdown("[Watch on YouTube](https://www.youtube.com/results?search_query=" + topic + "+tutorial)")
    with t3:
        st.markdown("<div class='block b-purple'><h3>Practice - In Blocks</h3><p>1. Read<br>2. Write<br>3. Example<br>4. Quiz</p></div>", unsafe_allow_html=True)
        st.markdown("<div class='block b-pink'><h3>Your Answer Block</h3></div>", unsafe_allow_html=True)
        st.text_area("Write what you understood:", placeholder="Type here...")
    with t4:
        st.markdown("<div class='block b-blue'><h3>Quiz - 10 Questions</h3><p>Each in its own block</p></div>", unsafe_allow_html=True)
        qs = ["What is " + topic + " mainly about?", "Why is " + topic + " important?", "Best first step to learn " + topic + "?", "Best way to remember " + topic + "?", "After reading, what to do?", "Good way to learn " + topic + "?", "If you forget " + topic + "?", "Which is true about " + topic + "?", "How to test " + topic + "?", "Best revision for " + topic + "?"]
        opts = ["Its main definition", "Unrelated idea", "Random story", "None"]
        score = 0
        for i, q in enumerate(qs, 1):
            st.markdown("<div class='quiz'><b>Q" + str(i) + ". " + q + "</b></div>", unsafe_allow_html=True)
            ch = st.radio("Choose", opts, key=f"q{i}", label_visibility="collapsed")
            if ch == opts[0]: score = score + 1
        if st.button("Submit Quiz"):
            st.markdown("<div class='block b-blue'><h3>Score: " + str(score) + " / 10</h3></div>", unsafe_allow_html=True)
            if score >= 8:
                st.balloons()
                st.write("Excellent!")
            elif score >= 5: st.write("Good! Revise once more.")
            else: st.write("Keep going! Read again.")
    with t5:
        st.markdown("<div class='block b-yellow'><h3>Explore - More Topics</h3><p>Explore more, learn more</p></div>", unsafe_allow_html=True)
        e1, e2, e3 = st.columns(3)
        with e1: st.markdown("<div class='block b-blue'><h3>Python</h3><p>Web + AI + Data</p></div>", unsafe_allow_html=True)
        with e2: st.markdown("<div class='block b-yellow'><h3>C / C++</h3><p>Games + OS + Fast</p></div>", unsafe_allow_html=True)
        with e3: st.markdown("<div class='block b-purple'><h3>Java</h3><p>Android + Apps</p></div>", unsafe_allow_html=True)
        st.markdown("<div class='block'><h3>Try Exploring</h3><p>Type new topic above: Photosynthesis, Java, Python</p></div>", unsafe_allow_html=True)
    with t6:
        st.markdown("<div class='block b-purple'><h3>Learn Path - " + topic + "</h3><p>Your path for " + topic + "</p></div>", unsafe_allow_html=True)
        st.markdown("<div class='block b-blue'><h3>Step 1: Understand " + topic + "</h3><p>Read definition of " + topic + " in Understand tab</p></div>", unsafe_allow_html=True)
        st.markdown("<div class='block b-yellow'><h3>Step 2: Watch " + topic + "</h3><p>Watch 1 video of " + topic + " in Watch tab</p></div>", unsafe_allow_html=True)
        st.markdown("<div class='block b-purple'><h3>Step 3: Practice " + topic + "</h3><p>Write " + topic + " in your own words</p></div>", unsafe_allow_html=True)
        st.markdown("<div class='block b-pink'><h3>Step 4: Quiz " + topic + "</h3><p>Take 10 questions quiz on " + topic + "</p></div>", unsafe_allow_html=True)
        st.markdown("<div class='block'><h3>Step 5: Explore " + topic + "</h3><p>Explore next topic after " + topic + "</p></div>", unsafe_allow_html=True)
elif learn and not topic:
    st.warning("Please enter a topic first.")
st.markdown("---")
st.markdown("<center>StudyLens • Learn smarter.</center>", unsafe_allow_html=True)
