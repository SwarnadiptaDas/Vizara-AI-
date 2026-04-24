import streamlit as st
import os

from utils.youtube import download_video
from utils.transcriber import transcribe
from utils.summarizer import summarize
from utils.rag import store_transcript, search_transcript
from utils.knowledge_graph import generate_graph, create_graph_visual
from utils.meeting_intelligence import analyze_meeting, save_meeting
from utils.memory import ask_memory


# =========================
# CUSTOM UI STYLE
# =========================

st.set_page_config(
    page_title="VideoMind AI",
    page_icon="🎥",
    layout="wide"
)

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg,#0f2027,#203a43,#2c5364);
    color:white;
}

h1,h2,h3 {
    color:white;
}

.stButton>button {
    background: linear-gradient(90deg,#00c6ff,#0072ff);
    color:white;
    border-radius:10px;
    height:45px;
    font-weight:bold;
}

.stButton>button:hover {
    background: linear-gradient(90deg,#0072ff,#00c6ff);
}

.card {
    background: rgba(255,255,255,0.08);
    padding:25px;
    border-radius:15px;
    margin-bottom:20px;
}

</style>
""", unsafe_allow_html=True)


# =========================
# SIDEBAR
# =========================

st.sidebar.title("🎥 VideoMind AI")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Analyze YouTube Video",
        "Analyze Meeting / Lecture",
        "Chat With Current Video",
        "AI Knowledge Memory"
    ]
)


# =========================
# HOME PAGE
# =========================

if page == "Home":

    st.title("🎥 VideoMind AI")
    st.write("Turn Videos, Meetings & Lectures into Searchable Knowledge")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="card">
        <h3>📺 Video Intelligence</h3>
        <p>Analyze YouTube videos and convert them into structured notes and knowledge graphs.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
        <h3>🧠 Meeting Intelligence</h3>
        <p>Extract decisions, action items, risks and deadlines from meetings automatically.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="card">
        <h3>📚 AI Knowledge Memory</h3>
        <p>Search across everything you have watched and learned using AI memory.</p>
        </div>
        """, unsafe_allow_html=True)


# =========================
# YOUTUBE VIDEO ANALYSIS
# =========================

elif page == "Analyze YouTube Video":

    st.header("📺 Analyze YouTube Video")

    youtube_url = st.text_input("Enter YouTube URL")

    if st.button("Generate Notes"):

        if youtube_url:

            st.info("Downloading video...")
            audio_path = download_video(youtube_url)

            st.info("Transcribing audio...")
            transcript = transcribe(audio_path)

            st.info("Generating notes...")
            notes = summarize(transcript)

            store_transcript(transcript)

            graph_data = generate_graph(transcript)
            graph_path = create_graph_visual(graph_data)

            st.subheader("🧠 Knowledge Graph")

            with open(graph_path, "r", encoding="utf-8") as f:
                html = f.read()

            st.components.v1.html(html, height=650)

            st.subheader("📒 Notes")
            st.write(notes)


# =========================
# MEETING / LECTURE ANALYSIS
# =========================

elif page == "Analyze Meeting / Lecture":

    st.header("📁 Upload Meeting / Lecture Recording")

    uploaded_file = st.file_uploader(
        "Upload audio or video",
        type=["mp3", "mp4", "wav", "m4a"]
    )

    if uploaded_file:

        file_path = os.path.join("data/audio", uploaded_file.name)

        with open(file_path, "wb") as f:
            f.write(uploaded_file.read())

        st.success("File uploaded successfully")

        st.info("Transcribing...")
        transcript = transcribe(file_path)

        st.info("Generating notes...")
        notes = summarize(transcript)

        store_transcript(transcript)

        meeting_data = analyze_meeting(transcript)
        save_meeting(meeting_data)

        st.subheader("🧠 Meeting Intelligence")

        st.write("### Summary")
        st.write(meeting_data.get("summary", ""))

        st.write("### Key Decisions")
        for d in meeting_data.get("decisions", []):
            st.write("•", d)

        st.write("### Action Items")
        for a in meeting_data.get("action_items", []):
            st.write("•", a)

        st.write("### Risks")
        for r in meeting_data.get("risks", []):
            st.write("•", r)

        st.write("### Deadlines")
        for d in meeting_data.get("deadlines", []):
            st.write("•", d)

        graph_data = generate_graph(transcript)
        graph_path = create_graph_visual(graph_data)

        st.subheader("🧠 Knowledge Graph")

        with open(graph_path, "r", encoding="utf-8") as f:
            html = f.read()

        st.components.v1.html(html, height=650)

        st.subheader("📒 Notes")
        st.write(notes)


# =========================
# CHAT WITH VIDEO
# =========================

elif page == "Chat With Current Video":

    st.header("💬 Ask Questions From Current Video")

    question = st.text_input("Enter your question")

    if st.button("Ask"):

        answer = search_transcript(question)

        st.subheader("Answer")
        st.write(answer)


# =========================
# AI MEMORY SEARCH
# =========================

elif page == "AI Knowledge Memory":

    st.header("🧠 Ask From Everything You Learned")

    memory_question = st.text_input("Ask your learning memory")

    if st.button("Search Memory"):

        memory_answer = ask_memory(memory_question)

        st.subheader("Memory Answer")
        st.write(memory_answer)