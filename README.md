\
\# 🚀 StudyMate AI – AI-Powered Study Assistant\
\
An AI-powered study companion built using Python and Streamlit. Transform your PDFs into summaries, smart notes, interactive quizzes, flashcards, and AI-powered conversations.\
\
\<p align="center">\
&#x20; \<a href="https\://studymate-ai-3j3hykz7txfq34j4bqfpgq.streamlit.app/">\
&#x20;   \<strong>🌐 Live Demo – Try StudyMate AI\</strong>\
&#x20; \</a>\
\</p>\
\
\## 📸 Screenshots\
\
\### 1. Home – PDF Upload\
![StudyMate AI Home]\(screenshots/01-home.webp)\
\
\### 2. Study Dashboard\
![Study Features]\(screenshots/02-study-options.webp)\
\
\### 3. Interactive Flashcards\
![Flashcards]\(screenshots/03-flashcards.webp)\
\
\### 4. RAG-Powered PDF Chat\
![RAG Chat]\(screenshots/04-rag-chat.webp)\
\
\## ✨ Features\
\
\- 📄 \*\*PDF Upload:\*\* Upload up to 5 PDF files.\
\- 📝 \*\*AI Summaries:\*\* Generate easy-to-understand summaries.\
\- 📚 \*\*Smart Notes:\*\* Convert study materials into useful notes.\
\- 🧠 \*\*Interactive Quiz:\*\* Test your understanding with quizzes.\
\- 🎴 \*\*Flashcards:\*\* Create flashcards for quick revision.\
\- 💬 \*\*AI PDF Chat:\*\* Ask questions about uploaded documents.\
\- 🔍 \*\*RAG Pipeline:\*\* Retrieve relevant PDF context using TF-IDF and cosine similarity.\
\- 📥 \*\*Multiple Downloads:\*\* Export content in PDF, TXT, and DOCX formats.\
\- 🔄 \*\*PDF Reset:\*\* Clear uploaded documents and reset the study session.\
\
\## 🛠️ Tech Stack\
\
\| Technology | Purpose |\
\|---|---|\
\| Python | Core Programming |\
\| Streamlit | Web Application |\
\| Groq API | AI-powered responses |\
\| Scikit-learn | TF-IDF and similarity |\
\| TF-IDF | Document vectorization |\
\| Cosine Similarity | Relevant context retrieval |\
\
\## 🧠 How RAG Works\
\
StudyMate AI uses Retrieval-Augmented Generation (RAG) to answer questions based on uploaded PDFs.\
\
1\. Extract text from uploaded PDF files.\
2\. Split extracted text into smaller chunks.\
3\. Convert chunks into TF-IDF vectors.\
4\. Retrieve relevant chunks using cosine similarity.\
5\. Generate answers using the retrieved document context.\
\
\## ⚙️ Installation\
\
\*\*1. Clone the repository\*\*\
\
\`\`\`bash\
git clone https\://github.com/adityathakur21221816-svg/StudyMate-AI.git\
\`\`\`\
\
\*\*2. Open the project folder\*\*\
\
\`\`\`bash\
cd StudyMate-AI\
\`\`\`\
\
\*\*3. Install dependencies\*\*\
\
\`\`\`bash\
pip install -r requirements.txt\
\`\`\`\
\
\*\*4. Configure your Groq API key\*\*\
\
Create a \`.env\` file:\
\
\`\`\`env\
GROQ_API_KEY=your_groq_api_key\
\`\`\`\
\
\*\*5. Run the application\*\*\
\
\`\`\`bash\
streamlit run app.py\
\`\`\`\
\
\## 📁 Project Structure\
\
\`\`\`text\
StudyMate-AI/\
│\
├── app.py\
├── ai_service.py\
├── file_service.py\
├── rag_service.py\
├── ui.py\
├── requirements.txt\
├── .gitignore\
├── README.md\
│\
└── screenshots/\
&#x20;   ├── 01-home.webp\
&#x20;   ├── 02-study-options.webp\
&#x20;   ├── 03-flashcards.webp\
&#x20;   └── 04-rag-chat.webp\
\`\`\`\
\
\## 🔐 Security\
\
\- API keys are stored using environment variables or Streamlit Secrets.\
\- \`.env\` files are excluded using \`.gitignore\`.\
\- Never upload API keys or credentials to GitHub.\
\
\## 🎯 Project Objective\
\
The objective of StudyMate AI is to make learning easier, smarter, and more interactive by combining AI assistance, document-based question answering, quizzes, and flashcards in one platform.\
\
\## 👨‍💻 Developer\
\
\*\*Aditya Thakur\*\*\
\
B.Tech – Computer Science and Engineering (AI & ML)\
\
\---\
\
⭐ If you find this project useful, consider giving it a star!\