# 🧠 Context-Aware RAG System with Chunking Optimization

An end-to-end Retrieval-Augmented Generation (RAG) system that explores and optimizes different chunking strategies (Token-based, Semantic, Hybrid) to improve retrieval accuracy and LLM response quality.

---

## 🚀 Problem Statement

Large documents degrade retrieval performance in RAG systems because:
- Embeddings become noisy
- Relevant context is diluted
- LLMs face token limitations

---

## 💡 Solution

This project implements a **context-aware chunking pipeline** that:
- Splits documents into meaningful chunks
- Compares multiple chunking strategies
- Optimizes chunk size and overlap
- Improves retrieval precision and answer relevance

---

## 🔥 Key Features

- ✅ Token-based chunking (fixed size, controlled)
- ✅ Semantic chunking (sentence/paragraph aware)
- ✅ Hybrid chunking (best of both worlds)
- ✅ Chunk overlap support (context preservation)
- ✅ CLI-based query interface
- ✅ Retrieval debugging (view retrieved chunks)
- ✅ Groq LLM integration (real-time answers)
- ✅ Experimentation framework for tuning chunk size & overlap

---

## ⚙️ Tech Stack

- Python
- LangChain
- FAISS (Vector Database)
- Sentence Transformers (Embeddings)
- Groq API (LLM)
- CLI (Command Line Interface)

---

## 🏗️ Project Structure
