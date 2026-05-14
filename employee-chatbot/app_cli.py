"""
Employee Chatbot with RAG - Command Line Interface
This is a lightweight version that works without Gradio
"""

import os
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import CSVLoader
from langchain.chains import RetrievalQA
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
import warnings
warnings.filterwarnings('ignore')


class EmployeeChatbot:
    def __init__(self, data_path="data/employees.csv", api_key=None):
        """Initialize the Employee Chatbot with RAG pipeline"""
        print("🤖 Initializing Employee Chatbot...")
        self.data_path = data_path
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.vectorstore = None
        self.qa_chain = None
        
        # Initialize embeddings (using free HuggingFace embeddings)
        print("📦 Loading embeddings model...")
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        
        # Setup the RAG pipeline
        self.setup_rag_pipeline()
    
    def setup_rag_pipeline(self):
        """Setup the RAG pipeline with vector database"""
        try:
            # Load employee data
            print("📄 Loading employee data...")
            loader = CSVLoader(
                file_path=self.data_path,
                encoding="utf-8",
                csv_args={'delimiter': ','}
            )
            documents = loader.load()
            print(f"✅ Loaded {len(documents)} employee records")
            
            # Split documents into chunks
            print("✂️  Splitting documents...")
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=500,
                chunk_overlap=50
            )
            splits = text_splitter.split_documents(documents)
            
            # Create vector store
            print("🗄️  Creating vector database...")
            self.vectorstore = Chroma.from_documents(
                documents=splits,
                embedding=self.embeddings,
                persist_directory="./chroma_db"
            )
            
            # Create custom prompt template
            template = """You are an helpful HR assistant chatbot that provides information about employees.
            Use the following pieces of context to answer the question at the end.
            If you don't know the answer, just say that you don't have that information, don't try to make up an answer.
            Always be professional and respectful when discussing employee information.
            
            Context: {context}
            
            Question: {question}
            
            Helpful Answer:"""
            
            QA_PROMPT = PromptTemplate(
                template=template,
                input_variables=["context", "question"]
            )
            
            # Initialize LLM
            if self.api_key:
                print("🔑 Using OpenAI GPT-3.5...")
                llm = ChatOpenAI(
                    model_name="gpt-3.5-turbo",
                    temperature=0,
                    openai_api_key=self.api_key
                )
            else:
                # Fallback to a local/free option
                print("⚠️  No OpenAI API key found. Using HuggingFace model...")
                from langchain_community.llms import HuggingFaceHub
                llm = HuggingFaceHub(
                    repo_id="google/flan-t5-large",
                    model_kwargs={"temperature": 0.1, "max_length": 512}
                )
            
            # Create QA chain
            print("🔗 Creating QA chain...")
            self.qa_chain = RetrievalQA.from_chain_type(
                llm=llm,
                chain_type="stuff",
                retriever=self.vectorstore.as_retriever(
                    search_kwargs={"k": 3}
                ),
                chain_type_kwargs={"prompt": QA_PROMPT},
                return_source_documents=True
            )
            
            print("\n✅ RAG pipeline setup complete!\n")
            
        except Exception as e:
            print(f"❌ Error setting up RAG pipeline: {e}")
            raise
    
    def query(self, question):
        """Query the chatbot with a question"""
        if not self.qa_chain:
            return "Error: RAG pipeline not initialized properly."
        
        try:
            result = self.qa_chain.invoke({"query": question})
            answer = result['result']
            sources = result.get('source_documents', [])
            
            # Format response
            response = f"\n🤖 Answer:\n{answer}\n"
            if sources:
                response += "\n📄 Sources:\n"
                for i, doc in enumerate(sources[:2], 1):
                    content = doc.page_content[:150].replace('\n', ' ')
                    response += f"  {i}. {content}...\n"
            
            return response
        except Exception as e:
            return f"❌ Error processing query: {str(e)}"


def main():
    """Main function to run the CLI chatbot"""
    print("=" * 60)
    print("🤖 EMPLOYEE INFORMATION CHATBOT")
    print("=" * 60)
    print("\nPowered by RAG (Retrieval Augmented Generation)")
    print()
    
    # Initialize chatbot
    try:
        chatbot = EmployeeChatbot()
    except Exception as e:
        print(f"\n❌ Failed to initialize chatbot: {e}")
        print("\nMake sure you have the required dependencies installed:")
        print("  pip install langchain langchain-community chromadb sentence-transformers")
        return
    
    print("=" * 60)
    print("💡 EXAMPLE QUESTIONS:")
    print("=" * 60)
    print("  • What is John Smith's email address?")
    print("  • Who works in the Engineering department?")
    print("  • What are the skills of the DevOps Engineer?")
    print("  • List all managers in the company")
    print("  • What is the salary of employee ID 105?")
    print("=" * 60)
    print("\nType 'quit' or 'exit' to end the conversation.")
    print()
    
    # Chat loop
    while True:
        try:
            # Get user input
            question = input("\n👤 You: ").strip()
            
            # Check for exit commands
            if question.lower() in ['quit', 'exit', 'q', 'bye']:
                print("\n👋 Goodbye! Have a great day!")
                break
            
            # Skip empty questions
            if not question:
                continue
            
            # Get response
            print("🔍 Searching...")
            response = chatbot.query(question)
            print(response)
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye! Have a great day!")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")
            continue


if __name__ == "__main__":
    main()
