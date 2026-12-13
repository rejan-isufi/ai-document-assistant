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

Use Python 3.11 or 3.12. Clone the repository and create a virtual environment (macOS/Linux):

```bash
git clone https://github.com/rejan-isufi/ai-document-assistant.git
cd ai-document-assistant
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Install and start [Ollama](https://ollama.com/), then download the local models:

```bash
ollama pull qwen2.5:3b-instruct
ollama pull nomic-embed-text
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

## Input and model limitations

Start Ollama locally before uploading a PDF. The app supports text-based PDFs up to 15 MB and indexes at most 200 chunks, retaining page numbers. It retrieves relevant excerpts with cosine similarity and requests an answer with page references. Inspect the excerpts before relying on a response. Scanned PDFs need OCR, and the model may produce inaccurate answers. The automated smoke test checks the initial interface only; it does not test local model inference or retrieval accuracy.

## Repository structure

| File | Purpose |
| --- | --- |
| `app.py` | Main application |
| `requirements.txt` | Python dependencies |
| `.gitignore` | Excludes local environments, data and secrets |
| `tests/test_smoke.py` | Basic automated smoke tests |
| `.github/workflows/tests.yml` | GitHub Actions test workflow |

## Testing

```bash
python -m unittest discover -s tests -v
```

The [Actions tab](https://github.com/rejan-isufi/ai-document-assistant/actions) shows automated test runs. Smoke tests check basic behavior, not production readiness.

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
