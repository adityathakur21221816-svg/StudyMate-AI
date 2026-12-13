
import streamlit as st

# Global UI styles

def load_ui():
    st.html("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    :root {
        --bg: #07070d;
        --card: rgba(255,255,255,0.055);
        --border: rgba(255,255,255,0.10);
        --text: #f5f5f7;
        --muted: #a7a7b5;
        --purple: #8b5cf6;
        --blue: #3b82f6;
        --pink: #ec4899;
    }

    .stApp {
        background:
            radial-gradient(circle at 10% 15%, rgba(139,92,246,0.18), transparent 30%),
            radial-gradient(circle at 90% 20%, rgba(59,130,246,0.15), transparent 30%),
            radial-gradient(circle at 50% 100%, rgba(236,72,153,0.10), transparent 35%),
            var(--bg);
        color: var(--text);
        font-family: 'Inter', sans-serif;
    }

    .block-container {
        max-width: 1200px;
        padding-top: 2.5rem;
        padding-bottom: 4rem;
    }

    [data-testid="stSidebar"] {
        display: none;
    }

    h1, h2, h3 {
        color: #f5f5f7 !important;
        font-family: 'Inter', sans-serif !important;
        font-weight: 750 !important;
        letter-spacing: -0.7px;
    }

    h1 {
        font-size: 38px !important;
    }

    h2 {
        font-size: 28px !important;
    }

    h3 {
        font-size: 21px !important;
    }

    p, label, li {
        color: #d0d0dc;
        font-family: 'Inter', sans-serif;
    }

    [data-testid="stMarkdownContainer"] {
        color: #d0d0dc;
    }

    [data-testid="stSidebar"] {
        display: none;
    }

    .sm-orb {
        position: fixed;
        width: 320px;
        height: 320px;
        border-radius: 50%;
        filter: blur(90px);
        opacity: 0.18;
        pointer-events: none;
        z-index: 0;
    }

    .sm-orb-one {
        background: #8b5cf6;
        top: -120px;
        left: -100px;
        animation: smFloatOne 9s ease-in-out infinite;
    }

    .sm-orb-two {
        background: #3b82f6;
        top: 35%;
        right: -130px;
        animation: smFloatTwo 11s ease-in-out infinite;
    }

    .sm-orb-three {
        background: #ec4899;
        bottom: -140px;
        left: 40%;
        animation: smFloatThree 13s ease-in-out infinite;
    }

    @keyframes smFloatOne {
        0%, 100% { transform: translate(0, 0); }
        50% { transform: translate(70px, 50px); }
    }

    @keyframes smFloatTwo {
        0%, 100% { transform: translate(0, 0); }
        50% { transform: translate(-60px, 40px); }
    }

    @keyframes smFloatThree {
        0%, 100% { transform: translate(0, 0); }
        50% { transform: translate(50px, -50px); }
    }

    .sm-hero {
        text-align: center;
        padding: 40px 20px 35px;
        position: relative;
        z-index: 1;
    }

    .sm-badge {
        display: inline-block;
        padding: 8px 14px;
        border-radius: 999px;
        background: rgba(139,92,246,0.12);
        border: 1px solid rgba(139,92,246,0.25);
        color: #c4b5fd;
        font-size: 13px;
        font-weight: 600;
        margin-bottom: 18px;
        backdrop-filter: blur(10px);
    }

    .sm-title {
        font-size: clamp(42px, 7vw, 76px);
        font-weight: 800;
        line-height: 1.05;
        letter-spacing: -3px;
        background: linear-gradient(90deg, #fff, #c4b5fd, #93c5fd, #f9a8d4);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
    }

    .sm-subtitle {
        max-width: 680px;
        margin: 18px auto 0;
        color: var(--muted);
        font-size: 17px;
        line-height: 1.7;
    }

    .sm-glass {
        background: var(--card);
        border: 1px solid var(--border);
        border-radius: 22px;
        padding: 24px;
        backdrop-filter: blur(18px);
        box-shadow: 0 20px 60px rgba(0,0,0,0.25);
        position: relative;
        z-index: 1;
    }

    .sm-section-title {
        font-size: 24px;
        font-weight: 700;
        margin-bottom: 18px;
        color: var(--text);
    }

    .sm-nav-card {
        position: relative;
        padding: 22px 16px;
        border-radius: 20px;
        background: rgba(255,255,255,0.045);
        border: 1px solid var(--border);
        text-align: center;
        overflow: hidden;
        transition: all 0.25s ease;
    }

    .sm-nav-card:hover {
        transform: translateY(-6px);
        background: rgba(255,255,255,0.075);
        border-color: rgba(139,92,246,0.45);
        box-shadow: 0 18px 45px rgba(139,92,246,0.16);
    }

    .sm-nav-icon {
        font-size: 30px;
        margin-bottom: 10px;
    }

    .sm-nav-title {
        color: #f5f5f7;
        font-size: 16px;
        font-weight: 700;
    }

    .sm-nav-description {
        color: #8f8f9f;
        font-size: 12px;
        margin-top: 5px;
    }

    .sm-upload-box {
        margin: 10px 0 12px;
        padding: 34px 20px;
        text-align: center;
        border: 1px dashed rgba(139,92,246,0.45);
        border-radius: 22px;
        background: linear-gradient(135deg, rgba(139,92,246,0.08), rgba(59,130,246,0.05));
        transition: all 0.25s ease;
    }

    .sm-upload-box:hover {
        border-color: rgba(139,92,246,0.75);
        transform: translateY(-2px);
    }

    .sm-upload-icon {
        width: 52px;
        height: 52px;
        margin: 0 auto 14px;
        display: flex;
        align-items: center;
        justify-content: center;
        border-radius: 16px;
        background: rgba(139,92,246,0.15);
        border: 1px solid rgba(139,92,246,0.25);
        color: #c4b5fd;
        font-size: 28px;
        font-weight: 700;
    }

    .sm-upload-title {
        color: #f5f5f7;
        font-size: 19px;
        font-weight: 700;
    }

    .sm-upload-text {
        margin-top: 7px;
        color: #a7a7b5;
        font-size: 14px;
    }

    .sm-upload-format {
        margin-top: 10px;
        color: #77778a;
        font-size: 12px;
    }

    .sm-upload-status {
        display: flex;
        align-items: center;
        gap: 14px;
        margin: 14px 0;
        padding: 16px 18px;
        border-radius: 16px;
        background: rgba(34,197,94,0.08);
        border: 1px solid rgba(34,197,94,0.22);
    }

    .sm-status-icon {
        width: 36px;
        height: 36px;
        display: flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
        border-radius: 50%;
        background: rgba(34,197,94,0.14);
        color: #86efac;
        font-size: 18px;
        font-weight: 700;
    }

    .sm-status-title {
        color: #f5f5f7;
        font-size: 14px;
        font-weight: 700;
    }

    .sm-status-text {
        margin-top: 3px;
        color: #8f8f9f;
        font-size: 12px;
    }

    .sm-warning {
        display: flex;
        align-items: center;
        gap: 14px;
        margin: 18px 0;
        padding: 20px;
        border-radius: 18px;
        background: rgba(245,158,11,0.08);
        border: 1px solid rgba(245,158,11,0.22);
    }

    .sm-warning-icon {
        width: 42px;
        height: 42px;
        display: flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
        border-radius: 14px;
        background: rgba(245,158,11,0.14);
        color: #fcd34d;
        font-size: 20px;
    }

    .sm-warning-title {
        color: #f5f5f7;
        font-size: 15px;
        font-weight: 700;
    }

    .sm-warning-text {
        margin-top: 4px;
        color: #a7a7b5;
        font-size: 13px;
    }

    .sm-loading {
        text-align: center;
        padding: 35px 20px;
        margin: 20px 0;
    }

    .sm-loader {
        width: 42px;
        height: 42px;
        margin: 0 auto 16px;
        border: 3px solid rgba(255,255,255,0.10);
        border-top-color: #8b5cf6;
        border-right-color: #3b82f6;
        border-radius: 50%;
        animation: smSpin 0.8s linear infinite;
    }

    .sm-loading-text {
        color: #f5f5f7;
        font-size: 16px;
        font-weight: 600;
    }

    .sm-loading-subtext {
        color: #8f8f9f;
        font-size: 13px;
        margin-top: 6px;
    }

    @keyframes smSpin {
        to { transform: rotate(360deg); }
    }

    /* Feature page buttons */

    .stButton > button,
    .stDownloadButton > button {
        border: 1px solid rgba(139,92,246,0.35);
        border-radius: 12px;
        background: linear-gradient(110deg, #6d42d8, #3b65c9);
        color: white;
        font-weight: 600;
        padding: 9px 18px;
        transition: all 0.2s ease;
    }

    .stButton > button:hover,
    .stDownloadButton > button:hover {
        border-color: #a78bfa;
        color: white;
        transform: translateY(-2px);
        box-shadow: 0 8px 24px rgba(139,92,246,0.22);
    }

    .stButton > button:focus,
    .stDownloadButton > button:focus {
        color: white;
        border-color: #a78bfa;
    }

    /* Feature page output and chat */

    [data-testid="stChatMessage"] {
        background: rgba(255,255,255,0.045);
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 16px;
        padding: 14px;
        margin-bottom: 12px;
    }

    [data-testid="stChatInput"] {
        background: rgba(255,255,255,0.05);
        border: 1px solid rgba(139,92,246,0.25);
        border-radius: 14px;
    }

    [data-testid="stAlert"] {
        border-radius: 14px;
        border: 1px solid rgba(255,255,255,0.10);
    }

    [data-testid="stFileUploader"] {
        background: rgba(255,255,255,0.035);
        border: 1px solid rgba(139,92,246,0.18);
        border-radius: 16px;
        padding: 12px;
    }

    [data-testid="stDownloadButton"] {
        margin-top: 8px;
    }

    hr {
        border-color: rgba(255,255,255,0.10);
    }

    @media (max-width: 768px) {
        .block-container {
            padding-left: 1rem;
            padding-right: 1rem;
        }

        .sm-title {
            font-size: 44px;
            letter-spacing: -2px;
        }

        .sm-subtitle {
            font-size: 15px;
        }

        .sm-glass {
            padding: 18px;
            border-radius: 18px;
        }

        h1 {
            font-size: 30px !important;
        }

        h2 {
            font-size: 24px !important;
        }
    }
    </style>
    """)

    st.html("""
    <div class="sm-orb sm-orb-one"></div>
    <div class="sm-orb sm-orb-two"></div>
    <div class="sm-orb sm-orb-three"></div>
    """)


# Hero section

def hero():
    st.html("""
    <div class="sm-hero">
        <div class="sm-badge">✦ AI Powered Study Assistant</div>
        <h1 class="sm-title">StudyMate AI</h1>
        <p class="sm-subtitle">
            Turn your PDFs into summaries, smart notes, quizzes,
            and an AI-powered study experience.
        </p>
    </div>
    """)


# Navigation cards

def navigation_cards():
    st.html("""
    <div class="sm-section-title">
        What do you want to study?
    </div>
    """)

    col1, col2 = st.columns(2)
    col3, col4 = st.columns(2)

    with col1:
        st.html("""
        <div class="sm-nav-card">
            <div class="sm-nav-icon">📖</div>
            <div class="sm-nav-title">Summary</div>
            <div class="sm-nav-description">Get the key ideas quickly</div>
        </div>
        """)
        summary = st.button("Open Summary", key="nav_summary", use_container_width=True)

    with col2:
        st.html("""
        <div class="sm-nav-card">
            <div class="sm-nav-icon">📝</div>
            <div class="sm-nav-title">Smart Notes</div>
            <div class="sm-nav-description">Turn PDFs into useful notes</div>
        </div>
        """)
        notes = st.button("Open Notes", key="nav_notes", use_container_width=True)

    with col3:
        st.html("""
        <div class="sm-nav-card">
            <div class="sm-nav-icon">🧠</div>
            <div class="sm-nav-title">Quiz</div>
            <div class="sm-nav-description">Test your understanding</div>
        </div>
        """)
        quiz = st.button("Start Quiz", key="nav_quiz", use_container_width=True)

    with col4:
        st.html("""
        <div class="sm-nav-card">
            <div class="sm-nav-icon">💬</div>
            <div class="sm-nav-title">AI Chat</div>
            <div class="sm-nav-description">Ask questions from your PDF</div>
        </div>
        """)
        chat = st.button("Chat with PDF", key="nav_chat", use_container_width=True)

    if summary:
        return "📚 Summary"

    if notes:
        return "📝 Notes"

    if quiz:
        return "❓ Quiz"

    if chat:
        return "💬 AI Chat"

    return None


# PDF upload

def pdf_uploader():
    st.html("""
    <div class="sm-section-title">
        Upload your study material
    </div>

    <div class="sm-upload-box">
        <div class="sm-upload-icon">↑</div>
        <div class="sm-upload-title">Drop your PDFs here</div>
        <div class="sm-upload-text">
            Upload up to 5 PDF files to study smarter
        </div>
        <div class="sm-upload-format">
            PDF files • Maximum 200 MB
        </div>
    </div>
    """)

    uploaded_files = st.file_uploader(
        "Choose PDF files",
        type=["pdf"],
        accept_multiple_files=True,
        max_upload_size=200,
        label_visibility="collapsed",
        help="You can upload up to 5 PDF files."
    )

    return uploaded_files


# Upload status

def upload_status(uploaded_files):
    if uploaded_files:
        st.html(f"""
        <div class="sm-upload-status">
            <div class="sm-status-icon">✓</div>
            <div>
                <div class="sm-status-title">
                    {len(uploaded_files)} PDF file(s) ready
                </div>
                <div class="sm-status-text">
                    Your study material is ready to process.
                </div>
            </div>
        </div>
        """)


# PDF required message

def pdf_required():
    st.html("""
    <div class="sm-warning">
        <div class="sm-warning-icon">📄</div>
        <div>
            <div class="sm-warning-title">No PDF loaded yet</div>
            <div class="sm-warning-text">
                Go back to Home and upload your study material first.
            </div>
        </div>
    </div>
    """)


# Loading state

def loading(message="Working on it..."):
    st.html(f"""
    <div class="sm-loading">
        <div class="sm-loader"></div>
        <div class="sm-loading-text">{message}</div>
        <div class="sm-loading-subtext">Please wait a moment</div>
    </div>
    """)


# Back to home

def back_to_home():
    return st.button(
        "← Back to Home",
        key="back_to_home",
        use_container_width=False
    )
