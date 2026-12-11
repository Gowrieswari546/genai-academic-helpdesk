# 🤖 GenAI Academic Helpdesk

An AI-powered Academic Helpdesk chatbot that helps students get answers to college-related questions using information from uploaded PDF documents.

The system uses **Retrieval-Augmented Generation (RAG)** to retrieve relevant information from college documents and generate answers using a Hugging Face language model.

## 🌟 Project Overview

The GenAI Academic Helpdesk is designed to provide students with quick access to academic and campus-related information.

Instead of manually searching through multiple PDF documents, students can ask questions through a simple chatbot interface.

The chatbot retrieves relevant information from uploaded documents and generates responses based on the available content.

## ✨ Features

- AI-powered academic chatbot.
- Multiple PDF document support.
- PDF text extraction using PyPDFLoader.
- Text splitting and document chunking.
- Semantic search using Hugging Face embeddings.
- Vector storage and retrieval using ChromaDB.
- Retrieval-Augmented Generation (RAG).
- Context-based answer generation.
- College information and academic assistance.
- Source document information in responses.
- Interactive web-based chat interface.
- Flask backend integration.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| LangChain | RAG pipeline |
| Hugging Face | Language model |
| FLAN-T5 Base | Answer generation |
| Sentence Transformers | Text embeddings |
| ChromaDB | Vector database |
| PyPDFLoader | PDF document loading |
| HTML | Frontend structure |
| CSS | User interface styling |
| JavaScript | Chatbot interaction |

## 🧠 System Architecture

1. **PDF Loading:** Loads multiple college PDF documents using PyPDFLoader.
2. **Text Splitting:** Divides documents into smaller text chunks.
3. **Embedding Generation:** Converts text chunks into numerical embeddings using `all-MiniLM-L6-v2`.
4. **Vector Database:** Stores embeddings in ChromaDB.
5. **Retrieval:** Retrieves relevant document chunks based on the student's question.
6. **Answer Generation:** Uses FLAN-T5 Base through Hugging Face to generate answers.
7. **Frontend:** Displays questions and answers through a Flask-powered web interface.

## 📚 Sample Knowledge Base

The project can work with PDF documents containing:

- College information
- Academic circulars
- Hostel rules
- Placement information
- Semester syllabus
- Examination details
- Library information

## 📂 Project Structure

```text
genai-academic-helpdesk/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   └── index.html
│
├── uploads/
│   └── .gitkeep
│
└── screenshots/
    └── .gitkeep
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/genai-academic-helpdesk.git
```

### 2. Open the project folder

```bash
cd genai-academic-helpdesk
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Add PDF documents

Place your permitted college PDF documents inside the `uploads/` folder.

### 7. Run the application

```bash
python app.py
```

### 8. Open the chatbot

Visit:

```text
http://127.0.0.1:5000
```

## 💬 Example Questions

Students can ask questions such as:

- What are the library timings?
- What is the minimum attendance requirement?
- What is the placement eligibility criteria?
- What are the hostel rules?
- Which companies visit the college?
- What subjects are included in AIML Semester 5?
- When does the semester examination begin?

Answers depend on the information available in the uploaded PDF documents.

## 🔄 RAG Workflow

```text
College PDF Documents
         |
         v
    PDF Loader
         |
         v
    Text Splitter
         |
         v
  Embedding Model
         |
         v
     ChromaDB
         |
         v
  Relevant Retrieval
         |
         v
    FLAN-T5 Model
         |
         v
   Generated Answer
         |
         v
   Chatbot Interface
```

## 🚀 Future Enhancements

- Improve answer accuracy and retrieval quality.
- Add support for uploading PDFs through the web interface.
- Add conversation history.
- Support multiple languages.
- Add student authentication.
- Improve document source citations.
- Deploy the application online.

## 🎯 Learning Outcomes

Through this project, I gained practical knowledge of:

- Python web development using Flask.
- Generative AI and Natural Language Processing.
- Retrieval-Augmented Generation.
- Semantic search and vector databases.
- PDF processing and document retrieval.
- Integrating Hugging Face models with LangChain.
- Building interactive chatbot applications.
📸 Project Screenshots

1. Academic Helpdesk Homepage

<img width="705" height="622" alt="Screenshot (598)" src="https://github.com/user-attachments/assets/74d04daa-6e98-419d-aa2b-034c2245b18c" />



2. Placement Eligibility Response
<img width="1366" height="768" alt="Screenshot (599)" src="https://github.com/user-attachments/assets/0e894190-9da6-4e8d-b56c-7bab524b8109" />




3. AI Response Generation
<img width="689" height="606" alt="Screenshot (600)" src="https://github.com/user-attachments/assets/c09d3098-f306-4903-93bd-12a22bbd84ca" />



## 👩‍💻 Author

**Molaka Gowri Eswari**

B.Tech – Computer Science and Engineering

Interested in Python Development, Artificial Intelligence, Machine Learning and Generative AI.

## 📌 Note

This is an academic project developed for learning and demonstration purposes. The quality of generated answers depends on the uploaded documents, retrieval quality and language model.

The repository does not include the original PDF documents or pretrained model files. Users should provide their own permitted PDF documents in the `uploads/` folder.

---

⭐ If you find this project useful, consider giving the repository a star!
