# Ex 6 — Retrieval-Augmented Generation (RAG) with FAISS

**Aim:** Combine dense retrieval (sentence-transformers + FAISS) with a
generator LLM (FLAN-T5) to answer questions grounded in a small knowledge base.

## Run
```bash
pip install -r requirements.txt
python rag_faiss.py
```

## Expected Output (from lab manual)
```
Retrieved Context: ['Retrieval-Augmented Generation combines document retrieval with
text generation.', 'Vector databases store embeddings and support fast similarity search.']
Answer: RAG combines document retrieval with text generation using vector databases.
```
