# RAG Framework Explorer

A Retrieval-Augmented Generation (RAG) framework built from scratch in Python, without using high-level frameworks such as LangChain or LlamaIndex.

The project includes an interactive web interface where users can upload a PDF, ask questions about it, and inspect the RAG pipeline.

## 🚀 Live Demo

https://rag-framework-explorer.vercel.app

<p align="center">
  <img src="https://github.com/user-attachments/assets/fb6718f7-9db4-4b83-8aaf-b0e5d64b9098" alt="RAG-framework" width="800" />
</p>

## 🎯 What problem does it solve?

LLMs do not automatically know the content of private or domain-specific documents.

This project combines document retrieval with an LLM to answer questions using the information contained in an uploaded document.

The pipeline is:

```text
PDF
 ↓
Loader
 ↓
Chunking
 ↓
Embeddings
 ↓
FAISS Vector Store
 ↓
Retriever
 ↓
Prompt Builder
 ↓
LLM
 ↓
Answer
```

The interface also exposes the retrieved chunks, metadata, generated prompt, and execution timings.

## 🧠 What I learned

Building this project helped me understand RAG from an engineering perspective rather than treating it as a black box.

Key areas I learned and implemented:

- RAG architecture and retrieval
- Embeddings and vector similarity
- FAISS vector search
- Document chunking and metadata
- Dependency Injection and abstractions
- Separation of concerns and low coupling
- FastAPI backend development
- React + TypeScript frontend development
- API integration and CORS
- Deployment with Render and Vercel
- Testing and debugging a production-style application

## 🛠️ Tech Stack

**Backend**
- Python
- FastAPI
- FAISS
- OpenAI API
- Pydantic

**Frontend**
- React
- TypeScript
- Vite
- Tailwind CSS

**Deployment**
- Vercel
- Render

## 👨‍💻 About

Built by **Jaume Falcó** to understand how RAG systems work internally and how to design their architecture from scratch.

The goal was not to build another chatbot, but to understand the engineering behind a RAG system.
