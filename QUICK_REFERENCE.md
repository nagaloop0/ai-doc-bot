# Quick Reference Card 🚀

## Fix #1: curl Command
```bash
# WRONG ❌
curl -X POST "http:://localhost:8000/upload" ...
                    ^^

# CORRECT ✅  
curl -X POST "http://localhost:8000/upload" \
  -F "file=@/home/kaushik/Downloads/stockroom_commandments.pdf"
```

## Fix #2: Embedding Model
Changed in both `ingest.py` and `rag.py`:
```python
# OLD ❌
model="models/embedding-001"

# NEW ✅
model="models/text-embedding-004"
```

## Fix #3: Git Setup
```bash
cd /home/kaushik/Documents/ai-doc-bot

# Set personal git (local to this project only)
git config --local user.email "your.personal@gmail.com"
git config --local user.name "Your Name"

# Add and commit
git add .
git commit -m "Initial commit: RAG chatbot MVP"

# Push to GitHub (create repo first on github.com)
git remote add origin https://github.com/YOUR_USERNAME/ai-doc-bot.git
git branch -M main
git push -u origin main
```

## What Gets Pushed to Git?
✅ **Included:**
- `backend/*.py` (your code)
- `requirements.txt`
- `README.md`
- `.gitignore`

❌ **Excluded (via .gitignore):**
- `.venv/` (virtual environment)
- `backend/vectorstore/` (generated database)
- `data/*.pdf` (uploaded files)
- `__pycache__/` (Python cache)

## Test Your Chatbot
```bash
# 1. Upload PDF
curl -X POST "http://localhost:8000/upload" \
  -F "file=@/path/to/your/file.pdf"

# 2. Ask question
curl "http://localhost:8000/ask?q=What is this about?"
```

## Vector Embeddings in 3 Sentences
1. Embeddings convert text → numbers that represent meaning
2. Similar meanings = similar numbers (even with different words!)
3. FAISS searches these numbers to find relevant chunks for your question

**Example:**
- "vacation" and "time off" have similar embeddings
- Even though the words are different!
- That's why RAG finds the right answer 🎯
