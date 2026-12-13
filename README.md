# 🚀 StudyMate AI – AI-Powered Study Assistant

An AI-powered study companion built using Python and Streamlit. Transform your PDFs into summaries, smart notes, interactive quizzes, flashcards, and AI-powered conversations.

<p align="center">
  <a href="https://studymate-ai-3j3hykz7txfq34j4bqfpgq.streamlit.app/">
    <strong>🌐 Live Demo – Try StudyMate AI</strong>
  </a>
</p>

## 📸 Screenshots

### 1. Home – PDF Upload
![StudyMate AI Home](screenshots/01-home.png)

### 2. Study Dashboard
![Study Features](screenshots/02-study-options.png)

### 3. Interactive Flashcards
![Flashcards](screenshots/03-flashcards.png)

### 4. RAG-Powered PDF Chat
![RAG Chat](screenshots/04-rag-chat.png)

## ✨ Features

- 📄 **PDF Upload:** Upload up to 5 PDF files.
- 📝 **AI Summaries:** Generate easy-to-understand summaries.
- 📚 **Smart Notes:** Convert study materials into useful notes.
- 🧠 **Interactive Quiz:** Test your understanding with quizzes.
- 🎴 **Flashcards:** Create flashcards for quick revision.
- 💬 **AI PDF Chat:** Ask questions about uploaded documents.
- 🔍 **RAG Pipeline:** Retrieve relevant PDF context using TF-IDF and cosine similarity.
- 📥 **Multiple Downloads:** Export content in PDF, TXT, and DOCX formats.
- 🔄 **PDF Reset:** Clear uploaded documents and reset the study session.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core Programming |
| Streamlit | Web Application |
| Groq API | AI-powered responses |
| Scikit-learn | TF-IDF and similarity |
| TF-IDF | Document vectorization |
| Cosine Similarity | Relevant context retrieval |

## 🧠 How RAG Works

StudyMate AI uses Retrieval-Augmented Generation (RAG) to answer questions based on uploaded PDFs.

1. Extract text from uploaded PDF files.
2. Split extracted text into smaller chunks.
3. Convert chunks into TF-IDF vectors.
4. Retrieve relevant chunks using cosine similarity.
5. Generate answers using the retrieved document context.

## ⚙️ Installation

**1. Clone the V2 branch**

```bash
git clone -b v2-rag https://github.com/adityathakur21221816-svg/StudyMate-AI.git
```

**2. Open the project folder**

```bash
cd StudyMate-AI
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**