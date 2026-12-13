
import streamlit as st

# Page configuration must be first
st.set_page_config(
    page_title="StudyMate AI",
    page_icon="📚",
    layout="wide"
)

import os
import hashlib
import re
from io import BytesIO

from pypdf import PdfReader
from dotenv import load_dotenv

from ai_service import AIService
from file_service import FileService
from rag_service import RAGService

import ui


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

DEFAULTS = {
    "pdf_text": "",
    "pdf_uploaded": False,
    "pdf_signature": "",
    "summary": "",
    "notes": "",
    "quiz": [],
    "quiz_submitted": False,
    "quiz_answers": {},
    "flashcards": [],
    "flashcard_index": 0,
    "flashcard_revealed": False,
    "chat_history": [],
    "page": "🏠 Home",
    "rag_service": None,
    "rag_error": ""
}

for key, value in DEFAULTS.items():
    if key not in st.session_state:
        st.session_state[key] = value


load_dotenv()


# --------------------------------------------------
# SERVICES
# --------------------------------------------------

api_key = os.getenv("GROQ_API_KEY")

try:
    ai = AIService(api_key=api_key)
except Exception as error:
    st.error(f"AI Service Error: {error}")
    st.stop()

file_service = FileService()

if st.session_state.rag_service is None:
    st.session_state.rag_service = RAGService()


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def reset_ai_results():

    st.session_state.summary = ""
    st.session_state.notes = ""

    st.session_state.quiz = []
    st.session_state.quiz_submitted = False
    st.session_state.quiz_answers = {}

    st.session_state.flashcards = []
    st.session_state.flashcard_index = 0
    st.session_state.flashcard_revealed = False

    st.session_state.chat_history = []


def reset_application():

    st.session_state.clear()
    st.rerun()


def render_downloads(content, filename):

    col1, col2, col3 = st.columns(3)

    with col1:
        st.download_button(
            "📄 TXT",
            data=file_service.download_txt(content),
            file_name=f"{filename}.txt",
            mime="text/plain",
            key=f"{filename}_txt"
        )

    with col2:
        st.download_button(
            "📘 PDF",
            data=file_service.download_pdf(content),
            file_name=f"{filename}.pdf",
            mime="application/pdf",
            key=f"{filename}_pdf"
        )

    with col3:
        st.download_button(
            "📝 DOCX",
            data=file_service.download_docx(content),
            file_name=f"{filename}.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            key=f"{filename}_docx"
        )


def get_correct_option(question):

    answer = str(question["answer"]).strip().upper()

    for option in question["options"]:

        if re.match(rf"^{answer}[\)\.\:\s]", option.strip(), re.IGNORECASE):
            return option

    return answer


# --------------------------------------------------
# UI
# --------------------------------------------------

ui.load_ui()

page = st.session_state.page


# ==================================================
# HOME PAGE
# ==================================================

if page == "🏠 Home":

    ui.hero()

    uploaded_files = ui.pdf_uploader() or []

    if len(uploaded_files) > 5:

        st.error("⚠️ You can upload a maximum of 5 PDFs.")
        st.stop()

    # Process PDFs

    if uploaded_files:

        current_signature = hashlib.sha256(
            b"".join(
                file.name.encode("utf-8") + file.getvalue()
                for file in uploaded_files
            )
        ).hexdigest()

        if current_signature != st.session_state.pdf_signature:

            combined_text = ""
            failed_files = []

            with st.spinner("📄 Processing your PDFs..."):

                for pdf_file in uploaded_files:

                    try:

                        reader = PdfReader(
                            BytesIO(pdf_file.getvalue())
                        )

                        pdf_content = "\n".join(
                            page.extract_text() or ""
                            for page in reader.pages
                        )

                        if pdf_content.strip():

                            combined_text += (
                                f"\n\n--- {pdf_file.name} ---\n\n"
                                + pdf_content
                            )

                        else:

                            failed_files.append(
                                f"{pdf_file.name} (No readable text)"
                            )

                    except Exception:

                        failed_files.append(pdf_file.name)

            st.session_state.pdf_text = combined_text

            st.session_state.pdf_uploaded = bool(
                combined_text.strip()
            )

            st.session_state.pdf_signature = current_signature

            reset_ai_results()

            # Build RAG index

            st.session_state.rag_service.clear()
            st.session_state.rag_error = ""

            if st.session_state.pdf_uploaded:

                try:

                    chunk_count = (
                        st.session_state.rag_service.build_index(
                            combined_text
                        )
                    )

                    st.success(
                        f"✅ PDF processed. {chunk_count} searchable sections created."
                    )

                except Exception as error:

                    st.session_state.rag_error = str(error)

                    st.warning(
                        "PDF loaded, but searchable indexing could not be created. "
                        "Chat will use the available PDF text instead."
                    )

            if failed_files:

                st.warning(
                    "Some PDFs could not be processed: "
                    + ", ".join(failed_files)
                )

            if not st.session_state.pdf_uploaded:

                st.error(
                    "No readable text found in uploaded PDFs."
                )

    ui.upload_status(uploaded_files)

    if st.session_state.pdf_uploaded:

        st.success("✅ Your PDFs are ready!")

        if st.session_state.rag_service.is_ready:

            st.caption(
                f"RAG search is ready: "
                f"{len(st.session_state.rag_service.chunks)} sections indexed."
            )

        elif st.session_state.rag_error:

            st.caption(
                f"Search indexing issue: {st.session_state.rag_error}"
            )

    st.divider()

    # Reset PDF

    if st.button(
        "🗑️ Reset PDF & Start New",
        use_container_width=True
    ):

        reset_application()

    # Existing navigation

    selected_page = ui.navigation_cards()

    if selected_page:

        st.session_state.page = selected_page
        st.rerun()

    # Flashcards navigation

    if st.button(
        "🗂️ Open Flashcards",
        use_container_width=True
    ):

        st.session_state.page = "🗂️ Flashcards"
        st.rerun()


# ==================================================
# AI CHAT WITH RAG
# ==================================================

elif page == "💬 AI Chat":

    if ui.back_to_home():

        st.session_state.page = "🏠 Home"
        st.rerun()

    st.header("💬 Chat With Your PDF")

    if not st.session_state.pdf_uploaded:

        ui.pdf_required()

    else:

        st.success("✅ PDF Loaded Successfully")

        if st.session_state.rag_service.is_ready:

            st.caption("🔎 RAG search is active.")

        else:

            st.caption(
                "Using PDF text directly because RAG search is unavailable."
            )

        # Display previous messages

        for message in st.session_state.chat_history:

            with st.chat_message(message["role"]):

                st.write(message["content"])

        question = st.chat_input(
            "Ask anything from your PDF..."
        )

        if question:

            st.session_state.chat_history.append(
                {
                    "role": "user",
                    "content": question
                }
            )

            with st.chat_message("user"):

                st.write(question)

            with st.chat_message("assistant"):

                with st.spinner("Searching your PDF..."):

                    try:

                        answer = ai.chat_with_pdf(
                            st.session_state.pdf_text,
                            question,
                            st.session_state.rag_service
                        )

                        st.write(answer)

                        st.session_state.chat_history.append(
                            {
                                "role": "assistant",
                                "content": answer
                            }
                        )

                    except Exception as error:

                        st.error(f"Error: {error}")

        if st.button("🗑️ Clear Chat"):

            st.session_state.chat_history = []
            st.rerun()


# ==================================================
# NOTES
# ==================================================

elif page == "📝 Notes":

    if ui.back_to_home():

        st.session_state.page = "🏠 Home"
        st.rerun()

    st.header("📝 AI Notes")

    if not st.session_state.pdf_uploaded:

        ui.pdf_required()

    else:

        st.success("✅ PDF Loaded Successfully")

        if st.button("Generate Notes"):

            with st.spinner("Generating Notes..."):

                try:

                    st.session_state.notes = ai.generate_notes(
                        st.session_state.pdf_text
                    )

                    st.success(
                        "✅ Notes Generated Successfully"
                    )

                except Exception as error:

                    st.error(f"Error: {error}")

        if st.session_state.notes:

            st.divider()

            st.subheader("📝 Generated Notes")

            st.markdown(st.session_state.notes)

            render_downloads(
                st.session_state.notes,
                "notes"
            )


# ==================================================
# SUMMARY
# ==================================================

elif page == "📚 Summary":

    if ui.back_to_home():

        st.session_state.page = "🏠 Home"
        st.rerun()

    st.header("📚 AI Summary")

    if not st.session_state.pdf_uploaded:

        ui.pdf_required()

    else:

        st.success("✅ PDF Loaded Successfully")

        if st.button("Generate Summary"):

            with st.spinner("Generating Summary..."):

                try:

                    st.session_state.summary = ai.generate_summary(
                        st.session_state.pdf_text
                    )

                    st.success(
                        "✅ Summary Generated Successfully"
                    )

                except Exception as error:

                    st.error(f"Error: {error}")

        if st.session_state.summary:

            st.divider()

            st.subheader("📚 Generated Summary")

            st.markdown(st.session_state.summary)

            render_downloads(
                st.session_state.summary,
                "summary"
            )


# ==================================================
# INTERACTIVE QUIZ
# ==================================================

elif page == "❓ Quiz":

    if ui.back_to_home():

        st.session_state.page = "🏠 Home"
        st.rerun()

    st.header("❓ AI Quiz")

    if not st.session_state.pdf_uploaded:

        ui.pdf_required()

    else:

        st.success("✅ PDF Loaded Successfully")

        if st.button("Generate Quiz"):

            with st.spinner("Generating Quiz..."):

                try:

                    st.session_state.quiz = ai.generate_quiz(
                        st.session_state.pdf_text
                    )

                    st.session_state.quiz_submitted = False
                    st.session_state.quiz_answers = {}

                    st.success(
                        "✅ Quiz Generated Successfully"
                    )

                except Exception as error:

                    st.session_state.quiz = []

                    st.error(f"Error: {error}")

        if st.session_state.quiz:

            st.divider()

            st.subheader("🧠 Test Your Knowledge")

            st.caption(
                "Select one answer for each question and submit."
            )

            answers = {}

            with st.form("interactive_quiz_form"):

                for i, question in enumerate(
                    st.session_state.quiz
                ):

                    st.markdown(
                        f"**Q{i + 1}. {question['question']}**"
                    )

                    selected_option = st.radio(
                        "Choose your answer:",
                        options=question["options"],
                        index=None,
                        key=f"quiz_question_{i}"
                    )

                    if selected_option:

                        answers[i] = selected_option[0].upper()

                    st.divider()

                submitted = st.form_submit_button(
                    "Submit Quiz",
                    use_container_width=True
                )

            if submitted:

                st.session_state.quiz_answers = answers
                st.session_state.quiz_submitted = True

            # Results

            if st.session_state.quiz_submitted:

                score = 0

                for i, question in enumerate(
                    st.session_state.quiz
                ):

                    if (
                        st.session_state.quiz_answers.get(i)
                        == question["answer"]
                    ):

                        score += 1

                total = len(st.session_state.quiz)

                st.divider()

                st.subheader("📊 Your Quiz Result")

                st.metric(
                    "Your Score",
                    f"{score} / {total}"
                )

                st.progress(score / total)

                if score >= 8:

                    st.success("Excellent work! 🎉")

                elif score >= 5:

                    st.info(
                        "Good effort! Keep practising."
                    )

                else:

                    st.warning(
                        "Keep learning. You can improve!"
                    )

                st.subheader("📝 Answer Review")

                for i, question in enumerate(
                    st.session_state.quiz
                ):

                    correct_answer = question["answer"]

                    user_answer = (
                        st.session_state.quiz_answers.get(i)
                    )

                    correct_option = get_correct_option(
                        question
                    )

                    st.markdown(
                        f"**Q{i + 1}. {question['question']}**"
                    )

                    if user_answer == correct_answer:

                        st.success(
                            f"Correct! Your answer: {user_answer}"
                        )

                    else:

                        st.error(
                            f"Your answer: {user_answer or 'Not attempted'}"
                        )

                        st.info(
                            f"Correct answer: {correct_option}"
                        )

                if st.button("🔄 Retake Quiz"):

                    st.session_state.quiz_submitted = False
                    st.session_state.quiz_answers = {}

                    st.rerun()

            # Quiz download

            quiz_text = ""

            for i, question in enumerate(
                st.session_state.quiz
            ):

                quiz_text += (
                    f"## Q{i + 1}. {question['question']}\n\n"
                )

                for option in question["options"]:

                    quiz_text += f"- {option}\n"

                quiz_text += (
                    f"\nCorrect Answer: "
                    f"{get_correct_option(question)}\n\n"
                )

            render_downloads(
                quiz_text,
                "quiz"
            )


# ==================================================
# FLASHCARDS
# ==================================================

elif page == "🗂️ Flashcards":

    if ui.back_to_home():

        st.session_state.page = "🏠 Home"
        st.rerun()

    st.header("🗂️ AI Flashcards")

    st.caption(
        "Learn important concepts using question-and-answer cards."
    )

    if not st.session_state.pdf_uploaded:

        ui.pdf_required()

    else:

        st.success("✅ PDF Loaded Successfully")

        if st.button(
            "✨ Generate Flashcards",
            use_container_width=True
        ):

            with st.spinner("Creating your flashcards..."):

                try:

                    st.session_state.flashcards = (
                        ai.generate_flashcards(
                            st.session_state.pdf_text
                        )
                    )

                    st.session_state.flashcard_index = 0
                    st.session_state.flashcard_revealed = False

                    st.success(
                        "✅ Flashcards Generated Successfully"
                    )

                except Exception as error:

                    st.session_state.flashcards = []

                    st.error(f"Error: {error}")

        cards = st.session_state.flashcards

        if cards:

            st.divider()

            total = len(cards)

            index = st.session_state.flashcard_index

            card = cards[index]

            st.progress((index + 1) / total)

            st.caption(
                f"Card {index + 1} of {total}"
            )

            # Flashcard display

            st.markdown(
                f"""
                <div style="
                    background: linear-gradient(135deg, #28205a, #17365e);
                    padding: 35px 25px;
                    border-radius: 18px;
                    min-height: 190px;
                    text-align: center;
                    border: 1px solid rgba(255,255,255,0.15);
                ">
                    <h3 style="color: white;">
                        {"Answer" if st.session_state.flashcard_revealed else "Question"}
                    </h3>
                    <p style="
                        color: white;
                        font-size: 21px;
                        font-weight: 600;
                    ">
                        {
                            card["back"]
                            if st.session_state.flashcard_revealed
                            else card["front"]
                        }
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )

            st.write("")

            if st.button(
                "👁️ Show Answer" if not st.session_state.flashcard_revealed else "🙈 Hide Answer",
                use_container_width=True
            ):

                st.session_state.flashcard_revealed = (
                    not st.session_state.flashcard_revealed
                )

                st.rerun()

            # Previous and Next

            col1, col2 = st.columns(2)

            with col1:

                if st.button(
                    "⬅️ Previous",
                    disabled=(index == 0),
                    use_container_width=True
                ):

                    st.session_state.flashcard_index -= 1
                    st.session_state.flashcard_revealed = False

                    st.rerun()

            with col2:

                if st.button(
                    "Next ➡️",
                    disabled=(index == total - 1),
                    use_container_width=True
                ):

                    st.session_state.flashcard_index += 1
                    st.session_state.flashcard_revealed = False

                    st.rerun()

            st.divider()

            # Download flashcards

            flashcard_text = ""

            for i, flashcard in enumerate(cards):

                flashcard_text += (
                    f"## Flashcard {i + 1}\n\n"
                    f"**Question:** {flashcard['front']}\n\n"
                    f"**Answer:** {flashcard['back']}\n\n"
                )

            render_downloads(
                flashcard_text,
                "flashcards"
            )
