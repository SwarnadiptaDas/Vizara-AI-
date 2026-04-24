# 🎥 VideoMind AI — Transform Videos & Meetings into Knowledge

VideoMind AI is an AI-powered application that converts videos, lectures, and meeting recordings into structured, searchable knowledge. It combines speech recognition, large language models, and retrieval-augmented generation (RAG) to help users learn faster and retain information efficiently.

---

## 🚀 Features

### 📺 Video Intelligence

* Extract transcripts from YouTube videos
* Generate structured notes automatically
* Understand lecture content with AI

### 🧠 Knowledge Graph

* Extract key concepts
* Visualize relationships between topics
* Interactive graph representation

### 🏢 Meeting Intelligence

* Generate meeting summaries
* Extract key decisions
* Identify action items, risks, and deadlines
* Save meeting history

### 💬 Chat with Video (RAG)

* Ask questions about video content
* Get context-aware answers
* Powered by vector search + LLM

### 📚 AI Knowledge Memory

* Store all transcripts in vector database
* Ask questions across all videos and meetings
* Build a personal AI learning brain

---

## 🛠️ Tech Stack

* **Frontend**: Streamlit
* **Backend**: Python
* **Speech-to-Text**: Whisper
* **LLM**: Groq (LLaMA 3)
* **RAG & Vector DB**: LangChain + ChromaDB
* **Embeddings**: Sentence Transformers
* **Graph Visualization**: NetworkX + PyVis

---

## ⚙️ Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/videomind-ai.git
cd videomind-ai
```

### 2️⃣ Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Set environment variables

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

---

## ▶️ Run the App

```bash
streamlit run app.py
```

App will open at:

```
http://localhost:8501
```

---

## 🧠 How It Works

```
Video / Audio Input
        ↓
Whisper (Speech-to-Text)
        ↓
Transcript
        ↓
AI Processing
   ├ Notes Generation
   ├ Knowledge Graph
   ├ Meeting Intelligence
        ↓
Vector Database (ChromaDB)
        ↓
RAG-based Question Answering
        ↓
AI Knowledge Memory
```

---

## 📌 Example Use Cases

* Convert lectures into structured notes
* Analyze meetings for decisions and tasks
* Visualize relationships between concepts
* Build a personal AI-powered knowledge base

---

## 🔥 Future Enhancements

* ⏱️ Video timestamp-based answers
* 📊 Multi-video knowledge graphs
* 📚 AI quiz & flashcards generation
* 🌐 Cloud deployment with user accounts

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork this repository and submit pull requests.

---

## 📜 License

This project is for educational and research purposes.

---

## 👩‍💻 Author

**Swarnadipta Das**
B.Tech CSE | AI & ML 

---

⭐ If you like this project, give it a star!!
