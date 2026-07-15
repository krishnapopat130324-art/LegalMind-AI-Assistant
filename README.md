# ⚖️ LegalMind – AI Legal Assistant

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.58.0-red.svg)](https://streamlit.io/)
[![LangChain](https://img.shields.io/badge/LangChain-0.2.16-green.svg)](https://www.langchain.com/)
[![LangGraph](https://img.shields.io/badge/LangGraph-Multi--Agent-orange.svg)](https://langchain-ai.github.io/langgraph/)
[![Ollama](https://img.shields.io/badge/Ollama-Local-black.svg)](https://ollama.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

### AI-Powered Multi-Agent Legal Research & Drafting Assistant

*Research • Analyze • Draft • Export — All Running Locally with Complete Privacy*

</div>

---

# 📖 Overview

**LegalMind** is an AI-powered legal assistant that helps legal professionals, law students, and researchers perform legal research, analyze legal information, and generate professional legal drafts using a collaborative **multi-agent AI workflow**.

Built with **LangGraph**, **LangChain**, **Ollama**, and **Streamlit**, the application runs completely on your local machine, ensuring **100% privacy**, **zero API costs**, and **fast AI-powered legal assistance**.

Instead of relying on a single AI prompt, LegalMind uses multiple specialized AI agents that collaborate to produce accurate and structured legal outputs.

---

# ✨ Features

| Feature | Description |
|----------|-------------|
| 🤖 **Multi-Agent Workflow** | Research → Analysis → Drafting agents collaborate together |
| 🧠 **LangGraph Orchestration** | Stateful AI workflow with structured execution |
| 🔍 **Legal Research** | Retrieve legal information and relevant concepts |
| ⚖️ **Legal Analysis** | Extract legal principles and summarize findings |
| 📝 **Legal Drafting** | Generate professional legal memos and documents |
| 👨‍⚖️ **Human-in-the-Loop** | Review and approve drafts before exporting |
| 📄 **Export Documents** | Save generated legal memos as text files |
| 🔒 **100% Private** | Runs entirely with Ollama on your local machine |
| ⚡ **Fast Responses** | Generate results in just a few seconds |
| 🎨 **Premium UI** | Glassmorphism interface with smooth animations |

---

# 🏗️ Architecture

```
                   User
                     │
                     ▼
         ┌──────────────────────┐
         │ Streamlit Interface  │
         └──────────┬───────────┘
                    │
                    ▼
        ┌─────────────────────────┐
        │    LangGraph Workflow   │
        └──────────┬──────────────┘
                   │
    ┌──────────────┼──────────────┐
    ▼              ▼              ▼
Research Agent  Analysis Agent  Drafting Agent
    │              │              │
    └──────┬───────┴───────┬──────┘
           ▼               ▼
      Search Tool      Export Tool
           │
           ▼
       ChromaDB (Optional)
           │
           ▼
      Ollama Local LLM
```

---

# 🛠️ Technology Stack

| Category | Technology |
|-----------|------------|
| **Language** | Python 3.10+ |
| **Frontend** | Streamlit |
| **AI Framework** | LangChain |
| **Workflow Engine** | LangGraph |
| **LLM Runtime** | Ollama |
| **Models** | Llama 3.2, Llama 3.1, TinyLlama, SmolLM |
| **Vector Database** | ChromaDB |
| **Embeddings** | Sentence Transformers |
| **UI Design** | Custom CSS + Glassmorphism |

---

# 🚀 Installation

## Prerequisites

- Python 3.10+
- Git
- Ollama

Download Ollama:

https://ollama.com/download

---

## Step 1 — Clone Repository

```bash
git clone https://github.com/krishnapopat130324-art/LegalMind-AI-Assistant.git

cd LegalMind-AI-Assistant
```

---

## Step 2 — Create Virtual Environment

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### macOS/Linux

```bash
source venv/bin/activate
```

---

## Step 3 — Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Step 4 — Download an AI Model

Fast Model

```bash
ollama pull llama3.2:1b
```

Higher Quality

```bash
ollama pull llama3.1:8b
```

Optional Lightweight Models

```bash
ollama pull tinyllama

ollama pull smollm:360m
```

---

## Step 5 — Configure Environment

Create a `.env` file:

```env
LLM_MODEL=llama3.2:1b

EMBEDDING_MODEL=all-MiniLM-L6-v2

VECTOR_DB_PATH=./data/chroma_db
```

---

## Step 6 — Run the Application

```bash
streamlit run app.py
```

Open your browser:

```
http://localhost:8501
```

---

# 📖 How It Works

### Step 1

Enter your legal query.

Example:

```
Explain the doctrine of natural justice.
```

---

### Step 2

The **Research Agent** gathers legal information.

---

### Step 3

The **Analysis Agent** extracts:

- Key principles
- Important concepts
- Legal reasoning

---

### Step 4

The **Drafting Agent** prepares a structured legal memo.

---

### Step 5

Review the generated output.

Approve it.

Export the document.

---

# 🎯 Example Query

```
Draft a legal memo explaining the doctrine of natural justice with important legal principles.
```

### Output

✅ Research Summary

✅ Legal Principles

✅ Structured Analysis

✅ Professional Legal Memo

---

# 📁 Project Structure

```
LegalMind/
│
├── app.py
├── workflow.py
├── agents.py
├── rag.py
├── tools.py
├── utils.py
├── test.py
├── requirements.txt
├── .env
│
├── data/
│   └── documents/
│
└── README.md
```

---

# 🎨 User Interface

The application includes:

- ✨ Glassmorphism Design
- 🌈 Premium Gold Theme
- 📱 Responsive Layout
- ⚡ Smooth Animations
- 🎯 Interactive Sidebar
- 📄 Export Options
- 🔍 Real-time Processing Indicators

---

# ⚖️ Supported Use Cases

🏛️ Legal Research

📄 Legal Memo Drafting

⚖️ Case Analysis

📚 Legal Education

📋 Contract Review

🔍 Legal Principle Extraction

📝 Research Notes

---

# 📊 Model Comparison

| Model | Size | Speed | Quality |
|--------|------|--------|----------|
| SmolLM 360M | 229 MB | ⭐⭐⭐⭐⭐ | Basic |
| TinyLlama | 637 MB | ⭐⭐⭐⭐ | Good |
| Llama 3.2 1B | 1.3 GB | ⭐⭐⭐ | Very Good |
| Llama 3.1 8B | 4.9 GB | ⭐⭐ | Excellent |

---

# 📬 Author

**Krishna Popat**

---

<div align="center">

### ⭐ If you found this project helpful, consider giving it a star!

**Built with ❤️ by Krishna Popat**

⚖️ AI for Legal Research • 🤖 Multi-Agent Intelligence • 🔒 Privacy First

</div>
