# 🚀 Quick Start Guide

## ✅ TWO VERSIONS AVAILABLE

### Option 1: CLI Version (Recommended - Works Now!)
**Lightweight command-line interface - no web browser needed**

```powershell
python app_cli.py
```

**Required packages** (installing now):
- langchain
- langchain-community  
- chromadb
- sentence-transformers

### Option 2: Web UI Version (Gradio)
**Modern web interface - requires Gradio (large download ~60MB)**

```powershell
python app.py
```

**Additional package needed:**
- gradio (currently downloading - may take 10-15 minutes on slow connection)

---

## 📝 WHAT TO DO RIGHT NOW

### Step 1: Wait for Current Installation
The dependencies are currently installing. You'll see "Successfully installed..." when done.

### Step 2: Test the CLI Version
Once installation completes, run:
```powershell
cd C:\Users\HP\CascadeProjects\employee-chatbot
python app_cli.py
```

### Step 3: Ask Questions!
```
Example questions:
• What is John Smith's email?
• Who works in Engineering?
• List all managers
• What skills does the DevOps Engineer have?
```

---

## ⚠️ IF YOU GET "ModuleNotFoundError"

This means the installation hasn't finished yet. Wait for the pip install command to complete.

To check if it's done, look for this message in your terminal:
```
Successfully installed langchain-... chromadb-... sentence-transformers-...
```

---

## 🔑 OPTIONAL: Add OpenAI API Key (Better Responses)

```powershell
$env:OPENAI_API_KEY="your-api-key-here"
```

**Without API key:** Uses free HuggingFace models (slower, less accurate)
**With API key:** Uses GPT-3.5 (faster, more accurate)

---

## 📊 What's Included

- **25 sample employees** with realistic data
- **RAG technology** for intelligent search
- **Vector database** (ChromaDB) for semantic matching
- **LLM integration** for natural language responses

---

## 🐛 Troubleshooting

**Error: "No module named 'gradio'"**
- Use `app_cli.py` instead of `app.py`
- Or wait for gradio to finish downloading

**Error: "No module named 'langchain'"**
- The installation is still running, please wait

**Slow responses**
- First query takes longer (loading models)
- Subsequent queries are faster

---

## 📂 Project Files

- `app_cli.py` - **Command-line version (USE THIS FIRST)**
- `app.py` - Web UI version (needs Gradio)
- `data/employees.csv` - Sample employee dataset
- `test_queries.py` - Automated testing script

---

**Created:** October 27, 2025
**Status:** Ready to use once dependencies install ✅
