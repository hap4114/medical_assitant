# 🏥 MediAssist AI — Version 2

An advanced multi-agent AI hospitalisation assistant built with RAG, LangChain, and Groq.

## Architecture

```
Pre-built Knowledge Base (instant load)
        ↓
RecursiveCharacterTextSplitter
        ↓
HuggingFace Embeddings (local, free)
        ↓
ChromaDB (persistent cache — fast after first run)
        ↓
Multi-Agent Router
    ├── 📋 Admission Agent
    ├── 🔬 Surgery Agent
    ├── 🏠 Discharge Agent
    └── 💊 Follow-up Agent
        ↓
Groq LLaMA 3.1 (fast & free LLM)
        ↓
ChatGPT-style Streamlit UI
```

## Features

| Feature | Description |
|---|---|
| 🤖 Multi-Agent System | 4 specialist agents auto-routed by question type |
| 📄 PDF Upload | Upload your own medical reports for personalised answers |
| 💬 Chat Bubble UI | ChatGPT-style conversation interface |
| ⚡ Fast RAG | Pre-built knowledge base, persistent ChromaDB cache |
| 🆓 Free Stack | HuggingFace embeddings + Groq API (no cost) |

## Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Add API key to .env file
echo "GROQ_API_KEY=your_key_here" > .env

# Run
streamlit run app.py
```

Get free Groq key: https://console.groq.com

## Tech Stack

- Python + Streamlit
- LangChain (LCEL pipeline)
- Groq API — LLaMA 3.1 8B
- ChromaDB — vector database
- HuggingFace all-MiniLM-L6-v2 — local embeddings
- pdfplumber — PDF extraction

## Knowledge Base Sources

The built-in knowledge base covers:
- Hospital admission procedures and documents
- Pre-surgery preparation guidelines
- Discharge process and billing
- Post-hospitalisation recovery
- Insurance claims and TPA process
- Emergency warning signs
- Diet and medication management

