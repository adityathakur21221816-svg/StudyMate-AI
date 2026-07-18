import streamlit as st
from pypdf import PdfReader
from ai_service import AIService
from dotenv import load_dotenv
import os
from file_service import FileService

# Session State

if "pdf_text" not in st.session_state:
    st.session_state.pdf_text = ""

if "pdf_uploaded" not in st.session_state:
    st.session_state.pdf_uploaded = False

if "summary" not in st.session_state:
    st.session_state.summary = ""

if "notes" not in st.session_state:
    st.session_state.notes = ""

if "quiz" not in st.session_state:
    st.session_state.quiz = ""

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

load_dotenv()

# Page Settings

st.set_page_config(
    page_title="StudyMate AI",
    page_icon="📚",
    layout="wide"
)

# AI Service

ai = AIService(
    api_key=os.getenv("GROQ_API_KEY")
)

file_service = FileService()

# Sidebar

st.sidebar.title("📚 StudyMate AI")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "📚 Summary",
        "📝 Notes",
        "❓ Quiz",
        "💬 AI Chat"
    ]
)

# Home Page

if page == "🏠 Home":

    st.title("📚 StudyMate AI")

    st.markdown("### Your AI Powered Study Assistant")

    st.caption("Learn Smarter • Faster • Better")
    
    st.divider()

    st.subheader("📄 Upload PDF")

    uploaded_file = st.file_uploader(
        "Choose your PDF",
        type="pdf"
    )

    if uploaded_file is not None:

        reader = PdfReader(uploaded_file)

        st.session_state.pdf_text = ""

        for pdf_page in reader.pages:

            page_text = pdf_page.extract_text()

            if page_text:
                st.session_state.pdf_text += page_text + "\n"

        st.session_state.pdf_uploaded = True

        st.success("✅ PDF Uploaded Successfully")

        st.subheader("📄 PDF Information")

        col1, col2 = st.columns(2)

        with col1:
            st.write("**File Name**")
            st.info(uploaded_file.name)

        with col2:
            st.write("**Total Pages**")
            st.info(len(reader.pages))

        with st.expander("📄 View PDF Content"):

            st.text_area(
                "Extracted Text",
                st.session_state.pdf_text,
                height=250
            )

    st.divider()

    st.subheader("✨ Features")

    col1, col2 = st.columns(2)

    with col1:
        st.success("📚 AI Summary")
        st.success("📝 Smart Notes")

    with col2:
        st.success("❓ Quiz Generator")
        st.success("💬 AI Chat")

    st.divider()

    st.subheader("🚀 How To Use")

    st.markdown("""
### Steps

1. 📄 Upload your PDF

2. 📚 Generate Summary

3. 📝 Generate Notes

4. ❓ Generate Quiz

5. 💬 Chat with your PDF
""")

    st.divider()

    st.subheader("📌 Project Status")

    if st.session_state.pdf_uploaded:

        st.success("✅ PDF Uploaded")

    else:

        st.warning("⚠️ No PDF Uploaded")

    st.info("📚 Summary")

    st.info("📝 Notes")

    st.info("❓ Quiz")

    st.info("💬 AI Chat")

# AI Chat

elif page == "💬 AI Chat":

    st.header("💬 Chat With Your PDF")

    if not st.session_state.pdf_uploaded:

        st.warning("⚠️ Please upload a PDF from Home first.")

    else:

        st.success("✅ PDF Loaded Successfully")

        for message in st.session_state.chat_history:

            with st.chat_message(message["role"]):

                st.write(message["content"])

        question = st.chat_input("Ask anything from your PDF...")

        if question:

            st.session_state.chat_history.append(
                {
                    "role": "user",
                    "content": question
                }
            )

            with st.chat_message("user"):

                st.write(question)

            with st.spinner("Thinking..."):

                try:

                    answer = ai.chat_with_pdf(
                        st.session_state.pdf_text,
                        question
                    )

                    st.session_state.chat_history.append(
                        {
                            "role": "assistant",
                            "content": answer
                        }
                    )

                    with st.chat_message("assistant"):

                        st.write(answer)

                except Exception as e:

                    st.error(f"Error : {e}")

        if st.button("🗑️ Clear Chat"):

            st.session_state.chat_history = []

            st.rerun()

# Notes

elif page == "📝 Notes":

    st.header("📝 AI Notes")

    if not st.session_state.pdf_uploaded:

        st.warning("⚠️ Please upload a PDF from Home first.")

    else:

        st.success("✅ PDF Loaded Successfully")

        if st.button("Generate Notes"):

            with st.spinner("Generating Notes..."):

                try:

                    st.session_state.notes = ai.generate_notes(
                        st.session_state.pdf_text
                    )

                    st.success("✅ Notes Generated Successfully")

                except Exception as e:

                    st.error(f"Error: {e}")

        if st.session_state.notes:

            st.divider()

            st.subheader("📝 Generated Notes")

            st.write(st.session_state.notes)

            col1, col2, col3 = st.columns(3)

            with col1:

                st.download_button(
                    "📄 TXT",
                    data=file_service.download_txt(
                        st.session_state.notes
                    ),
                    file_name="notes.txt",
                    mime="text/plain"
                )

            with col2:

                st.download_button(
                    "📘 PDF",
                    data=file_service.download_pdf(
                        st.session_state.notes
                    ),
                    file_name="notes.pdf",
                    mime="application/pdf"
                )

            with col3:

                st.download_button(
                    "📝 DOCX",
                    data=file_service.download_docx(
                        st.session_state.notes
                    ),
                    file_name="notes.docx",
                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                )

# Summary

elif page == "📚 Summary":

    st.header("📚 AI Summary")

    if not st.session_state.pdf_uploaded:

        st.warning("⚠️ Please upload a PDF from Home first.")

    else:

        st.success("✅ PDF Loaded Successfully")

        if st.button("Generate Summary"):

            with st.spinner("Generating Summary..."):

                try:

                    st.session_state.summary = ai.generate_summary(
                        st.session_state.pdf_text
                    )

                    st.success("✅ Summary Generated Successfully")

                except Exception as e:

                    st.error(f"Error: {e}")

        if st.session_state.summary:

            st.divider()

            st.subheader("📚 Generated Summary")

            st.write(st.session_state.summary)

            col1, col2, col3 = st.columns(3)

            with col1:

                st.download_button(
                    "📄 TXT",
                    data=file_service.download_txt(
                        st.session_state.summary
                    ),
                    file_name="summary.txt",
                    mime="text/plain"
                )

            with col2:

                st.download_button(
                    "📘 PDF",
                    data=file_service.download_pdf(
                        st.session_state.summary
                    ),
                    file_name="summary.pdf",
                    mime="application/pdf"
                )

            with col3:

                st.download_button(
                    "📝 DOCX",
                    data=file_service.download_docx(
                        st.session_state.summary
                    ),
                    file_name="summary.docx",
                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                )

# Quiz

elif page == "❓ Quiz":

    st.header("❓ AI Quiz")

    if not st.session_state.pdf_uploaded:

        st.warning("⚠️ Please upload a PDF from Home first.")

    else:

        st.success("✅ PDF Loaded Successfully")

        if st.button("Generate Quiz"):

            with st.spinner("Generating Quiz..."):

                try:

                    st.session_state.quiz = ai.generate_quiz(
                        st.session_state.pdf_text
                    )

                    st.success("✅ Quiz Generated Successfully")

                except Exception as e:

                    st.error(f"Error: {e}")

        if st.session_state.quiz:

            st.divider()

            st.subheader("❓ Generated Quiz")

            st.text(st.session_state.quiz)
            
            col1, col2, col3 = st.columns(3)

            with col1:

                st.download_button(
                    "📄 TXT",
                    data=file_service.download_txt(
                        st.session_state.quiz
                    ),
                    file_name="quiz.txt",
                    mime="text/plain"
                )

            with col2:

                st.download_button(
                    "📘 PDF",
                    data=file_service.download_pdf(
                        st.session_state.quiz
                    ),
                    file_name="quiz.pdf",
                    mime="application/pdf"
                )

            with col3:

                st.download_button(
                    "📝 DOCX",
                    data=file_service.download_docx(
                        st.session_state.quiz
                    ),
                    file_name="quiz.docx",
                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                )