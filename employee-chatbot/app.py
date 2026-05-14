"""
Employee Chatbot with RAG (Retrieval Augmented Generation)
This application allows querying employee information using LLMs and vector search.
"""

import os
import gradio as gr
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import CSVLoader
from langchain.chains import RetrievalQA
from langchain_community.llms import OpenAI
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
import warnings
warnings.filterwarnings('ignore')


class EmployeeChatbot:
    def __init__(self, data_path="data/employees.csv", api_key=None):
        """Initialize the Employee Chatbot with RAG pipeline"""
        self.data_path = data_path
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.vectorstore = None
        self.qa_chain = None
        
        # Initialize embeddings (using free HuggingFace embeddings)
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        
        # Setup the RAG pipeline
        self.setup_rag_pipeline()
    
    def setup_rag_pipeline(self):
        """Setup the RAG pipeline with vector database"""
        try:
            # Load employee data
            loader = CSVLoader(
                file_path=self.data_path,
                encoding="utf-8",
                csv_args={'delimiter': ','}
            )
            documents = loader.load()
            
            # Split documents into chunks
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=500,
                chunk_overlap=50
            )
            splits = text_splitter.split_documents(documents)
            
            # Create vector store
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
                llm = ChatOpenAI(
                    model_name="gpt-3.5-turbo",
                    temperature=0,
                    openai_api_key=self.api_key
                )
            else:
                # Fallback to a local/free option
                from langchain_community.llms import HuggingFaceHub
                llm = HuggingFaceHub(
                    repo_id="google/flan-t5-large",
                    model_kwargs={"temperature": 0.1, "max_length": 512}
                )
            
            # Create QA chain
            self.qa_chain = RetrievalQA.from_chain_type(
                llm=llm,
                chain_type="stuff",
                retriever=self.vectorstore.as_retriever(
                    search_kwargs={"k": 3}
                ),
                chain_type_kwargs={"prompt": QA_PROMPT},
                return_source_documents=True
            )
            
            print("✅ RAG pipeline setup complete!")
            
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
            
            # Format response with sources
            response = f"{answer}\n\n"
            if sources:
                response += "📄 **Sources:**\n"
                for i, doc in enumerate(sources[:2], 1):
                    content = doc.page_content[:200]
                    response += f"{i}. {content}...\n"
            
            return response
        except Exception as e:
            return f"Error processing query: {str(e)}"


def create_gradio_interface():
    """Create Gradio interface for the chatbot"""
    
    # Initialize chatbot
    chatbot = EmployeeChatbot()
    
    # Create Gradio interface
    with gr.Blocks(theme=gr.themes.Soft(), title="Employee Chatbot") as demo:
        gr.Markdown(
            """
            # 🤖 Employee Information Chatbot
            ### Powered by RAG (Retrieval Augmented Generation)
            
            Ask questions about employees and get instant answers!
            
            **Example questions:**
            - What is John Smith's email address?
            - Who works in the Engineering department?
            - What is the salary of employee ID 101?
            - List all managers in the company
            - What are the skills of Sarah Johnson?
            """
        )
        
        with gr.Row():
            with gr.Column(scale=2):
                chatbot_interface = gr.Chatbot(
                    label="Chat History",
                    height=400
                )
                
                with gr.Row():
                    msg = gr.Textbox(
                        label="Your Question",
                        placeholder="Ask about employee information...",
                        scale=4
                    )
                    submit_btn = gr.Button("Send", variant="primary", scale=1)
                
                clear_btn = gr.Button("Clear Chat")
            
            with gr.Column(scale=1):
                gr.Markdown(
                    """
                    ### 💡 Tips
                    - Be specific in your questions
                    - Ask about departments, skills, salaries, etc.
                    - The bot uses RAG to retrieve relevant employee data
                    
                    ### 🔧 Configuration
                    Set your `OPENAI_API_KEY` environment variable for best results.
                    Otherwise, the system uses HuggingFace's free models.
                    """
                )
        
        def respond(message, chat_history):
            bot_response = chatbot.query(message)
            chat_history.append((message, bot_response))
            return "", chat_history
        
        msg.submit(respond, [msg, chatbot_interface], [msg, chatbot_interface])
        submit_btn.click(respond, [msg, chatbot_interface], [msg, chatbot_interface])
        clear_btn.click(lambda: [], None, chatbot_interface)
    
    return demo


if __name__ == "__main__":
    # Create and launch the interface
    demo = create_gradio_interface()
    demo.launch(share=False, server_name="0.0.0.0", server_port=7860)
