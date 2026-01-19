Medical RAG System

OVERVIEW

Medical RAG is a Retrieval-Augmented Generation application that provides accurate medical information through a conversational interface. The system processes medical documents, creates vector embeddings, and uses semantic search to retrieve relevant context for answering user queries. The application enables users to ask medical questions and receive evidence-based responses sourced from a curated medical knowledge base.

TECHNOLOGY STACK

Backend Framework: Flask (Python web framework)
LLM Integration: LangChain with HuggingFace endpoints
Embeddings: HuggingFace sentence-transformers (all-MiniLM-L6-v2)
Vector Database: FAISS for efficient similarity search
Document Processing: PyPDF for PDF parsing and text extraction
Text Processing: LangChain RecursiveCharacterTextSplitter for document chunking
Deployment: Docker containerization with Python 3.10
Environment Management: python-dotenv for configuration

ARCHITECTURE

The system follows a modular architecture with separate components for document loading, embedding generation, vector storage, and question-answering. The RAG pipeline processes PDF documents, splits them into chunks, generates embeddings, and stores them in a FAISS vector store. User queries are processed through a retrieval-augmented generation chain that retrieves relevant context and generates concise medical answers.

