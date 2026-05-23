# Markdown AI Summarizer

A lightweight tool for summarizing long-form markdown documents using LLM APIs.

## Features

- Markdown parsin g
- AI-powered summarization
- FastAPI backend
- REST API support
- Docker-ready setup

## Tech Stack

- Python
- FastAPI
- Uvicorn
- OpenAI / Claude APIs

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/markdown-ai-summarizer.git
cd markdown-ai-summarizer
pip install -r requirements.txt
```

## Run

```bash
uvicorn app:app --reload
```

## API Example

```bash
POST /summarize
```

## Roadmap

- [ ] Streaming responses
- [ ] PDF support
- [ ] Multi-language summaries
- [ ] Web interface
