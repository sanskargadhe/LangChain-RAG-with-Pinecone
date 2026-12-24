# Vector Database and RAG using LangChain and Pinecone

## Project Overview

This project demonstrates how to build a basic Retrieval-Augmented Generation (RAG) application using LangChain, Google Gemini, and Pinecone.

It uses Google Generative AI Embeddings to convert text into numerical vectors and stores those vectors in Pinecone. A LangChain agent uses a custom retrieval tool to search for relevant information and generate responses with Gemini Flash.

## Technologies Used

- Python
- LangChain
- Google Gemini
- Google Generative AI Embeddings
- Pinecone Vector Database
- Streamlit (not currently implemented)
- PyPDF

## Project Workflow

1. Initialize Google Gemini Embeddings.
2. Connect to the Pinecone vector database.
3. Create a Pinecone vector store.
4. Perform similarity searches to retrieve relevant information.
5. Create a custom LangChain tool called `getcontext`.
6. Initialize a Gemini Flash model.
7. Create a LangChain agent that uses the retrieval tool.
8. Generate responses based on retrieved information.

## Project Structure

```text
VectorDB_RAG/
│
├── main.py
├── embeddings_learning_notes.pdf
├── requirements.txt
├── README.md
├── .gitignore
└── .env (not uploaded)
```

## Setup Instructions

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd VectorDB_RAG
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Keys

Create a `.env` file in the project directory:

```env
GOOGLE_API_KEY=your_google_api_key
PINECONE_API_KEY=your_pinecone_api_key
```

Never share your actual API keys publicly.

### 5. Run the Project

```bash
python main.py
```

## Important Notes

- A Pinecone index named `py-index` must exist before running the application.
- The index must have a 3072-dimensional dense vector configuration compatible with the selected embedding model.
- The index must already contain documents for similarity retrieval.
- The PDF loading and ingestion code is currently commented out in `main.py`.

## Learning Outcomes

- Understanding text embeddings and vector representations.
- Working with vector databases.
- Performing semantic similarity searches.
- Integrating Pinecone with LangChain.
- Creating custom tools using LangChain.
- Building an AI agent with retrieval capabilities.

## Future Improvements

- Implement PDF document loading and ingestion.
- Add text splitting and chunking.
- Build a complete RAG question-answering pipeline.
- Add conversation history.
- Develop a Streamlit user interface.
