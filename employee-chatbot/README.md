# 🤖 Employee Chatbot with RAG

An intelligent employee information chatbot powered by **LLMs** and **RAG (Retrieval Augmented Generation)** technology. Query employee data naturally using conversational questions.

## 🌟 Features

- **RAG-Powered Search**: Uses vector embeddings and semantic search to find relevant employee information
- **LLM Integration**: Supports OpenAI GPT models and HuggingFace alternatives
- **Natural Language Queries**: Ask questions in plain English
- **Interactive UI**: Modern Gradio-based web interface
- **Source Attribution**: Shows which employee records were used to generate answers
- **Sample Employee Dataset**: Pre-loaded with 25 employee records

## 🏗️ Architecture

```
┌─────────────┐
│   User      │
│   Query     │
└──────┬──────┘
       │
       ▼
┌─────────────────┐
│   Gradio UI     │
└──────┬──────────┘
       │
       ▼
┌─────────────────────────┐
│  Employee Chatbot       │
│  ┌─────────────────┐    │
│  │ Question        │    │
│  └────────┬────────┘    │
│           │             │
│           ▼             │
│  ┌─────────────────┐    │
│  │ Embedding       │    │
│  │ (HuggingFace)   │    │
│  └────────┬────────┘    │
│           │             │
│           ▼             │
│  ┌─────────────────┐    │
│  │ Vector Search   │    │
│  │ (ChromaDB)      │    │
│  └────────┬────────┘    │
│           │             │
│           ▼             │
│  ┌─────────────────┐    │
│  │ Retrieve Top-K  │    │
│  │ Documents       │    │
│  └────────┬────────┘    │
│           │             │
│           ▼             │
│  ┌─────────────────┐    │
│  │ LLM (GPT/FLAN)  │    │
│  │ Generate Answer │    │
│  └────────┬────────┘    │
│           │             │
└───────────┼─────────────┘
            │
            ▼
     ┌──────────────┐
     │   Response   │
     │  + Sources   │
     └──────────────┘
```

## 📦 Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd C:\Users\HP\CascadeProjects\employee-chatbot
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up OpenAI API Key (Optional but recommended):**
   ```bash
   # Windows Command Prompt
   set OPENAI_API_KEY=your-api-key-here

   # Windows PowerShell
   $env:OPENAI_API_KEY="your-api-key-here"
   ```

   If no API key is provided, the system will use HuggingFace's free FLAN-T5 model.

## 🚀 Usage

1. **Start the application:**
   ```bash
   python app.py
   ```

2. **Access the web interface:**
   - Open your browser and go to: `http://localhost:7860`

3. **Ask questions about employees:**
   - "What is John Smith's email address?"
   - "Who works in the Engineering department?"
   - "What are the skills of the DevOps Engineer?"
   - "List all managers in the company"
   - "What is the salary range in the Sales department?"

## 📊 Sample Data

The project includes a sample dataset (`data/employees.csv`) with 25 employee records containing:

- **Personal Info**: Name, Email, Phone
- **Job Details**: Department, Position, Salary
- **Work Info**: Hire Date, Manager, Location
- **Skills**: Technical and soft skills
- **Status**: Employment status

## 🛠️ Technology Stack

- **LangChain**: Orchestration framework for LLM applications
- **ChromaDB**: Vector database for embeddings storage
- **HuggingFace**: Embeddings and alternative LLM models
- **OpenAI GPT**: Primary LLM for answer generation
- **Gradio**: Web UI framework
- **Sentence Transformers**: Text embeddings generation

## 📁 Project Structure

```
employee-chatbot/
├── app.py                 # Main application file
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── data/
│   └── employees.csv     # Sample employee dataset
├── chroma_db/            # Vector database (auto-created)
└── venv/                 # Virtual environment (optional)
```

## 🔧 Configuration

### Using Different LLMs

**OpenAI (Recommended):**
```python
# Set environment variable
os.environ["OPENAI_API_KEY"] = "your-key"
```

**HuggingFace (Free alternative):**
```python
# Set environment variable
os.environ["HUGGINGFACEHUB_API_TOKEN"] = "your-token"
```

### Customizing the Vector Database

Adjust retrieval parameters in `app.py`:
```python
retriever=self.vectorstore.as_retriever(
    search_kwargs={"k": 3}  # Number of documents to retrieve
)
```

### Modifying the Prompt

Edit the template in the `setup_rag_pipeline` method to customize chatbot behavior.

## 💡 How RAG Works

1. **Indexing**: Employee data is split into chunks and converted to vector embeddings
2. **Storage**: Embeddings are stored in ChromaDB for fast similarity search
3. **Retrieval**: When a question is asked, it's converted to an embedding and similar documents are retrieved
4. **Generation**: Retrieved context + question are sent to the LLM to generate a natural answer

## 🤝 Contributing

Feel free to extend this project by:
- Adding more employee data
- Integrating with real HR systems
- Adding authentication and access control
- Implementing conversation history
- Adding export/reporting features

## 📝 License

This is a demonstration project. Modify and use as needed.

## ⚠️ Important Notes

- **Privacy**: This is a demo. In production, implement proper access controls for sensitive employee data
- **API Costs**: Using OpenAI API incurs costs. Monitor your usage
- **Data Security**: Don't commit real employee data or API keys to version control

## 🐛 Troubleshooting

**Issue: "OpenAI API Key not found"**
- Solution: Set the `OPENAI_API_KEY` environment variable or the system will use HuggingFace models

**Issue: "ChromaDB errors"**
- Solution: Delete the `chroma_db` folder and restart the application

**Issue: Slow responses**
- Solution: Reduce the chunk size or number of retrieved documents, or use a faster LLM

## 📧 Support

For issues or questions, check the code comments or modify the configuration based on your needs.

---

**Built with ❤️ using LangChain, RAG, and LLMs**
