
# AI Document Assistant

An artificial intelligence application that allows users to upload PDF documents and ask questions about their contents using Retrieval-Augmented Generation (RAG).

## Features

- PDF document upload
- Automatic text extraction
- Text chunking
- Vector embeddings
- Semantic similarity search
- Local large language model integration
- AI-generated answers with requested page references
- Interactive user interface

## Technologies Used

- Python
- Streamlit
- Ollama
- Qwen2.5
- NumPy
- Scikit-learn
- PyPDF
- Natural Language Processing
- Retrieval-Augmented Generation

## System Architecture

```text
PDF Document
     |
     v
Text Extraction
     |
     v
Text Chunking
     |
     v
Vector Embeddings
     |
     v
Information Retrieval
     |
     v
Large Language Model
     |
     v
Generated Answer
```

## Installation

Install Ollama from https://ollama.com/

Download the required AI models:

```bash
ollama pull qwen2.5:3b-instruct
ollama pull nomic-embed-text
```

Install the Python libraries:

```bash
pip install streamlit pypdf numpy scikit-learn ollama
```

## Run the Application

```bash
streamlit run app.py
```

## Use Cases

- Academic document analysis
- University lecture assistance
- Document question answering
- Information retrieval
- Research assistance

## Future Improvements

- Support for scanned PDFs
- Vector database integration
- Retrieval accuracy evaluation
- Support for larger documents
- Improved citation accuracy

## Project Status

AI-assisted learning project. End-to-end testing and retrieval evaluation are pending. AI-generated answers may contain errors and should be verified against the original document.

## Author

Rejan Isufi | Data Science & Artificial Intelligence Student

[GitHub Profile](https://github.com/rejan-isufi)
