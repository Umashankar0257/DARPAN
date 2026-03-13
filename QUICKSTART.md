#!/usr/bin/env python
"""
quickstart.md - 2-Minute Setup Guide
"""

# 🎯 HR AI ASSISTANT - QUICKSTART (5 Minutes)

Everything is already set up! Here's what you need to do:

## 1️⃣ Start Ollama (Local AI)

```bash
# Download from https://ollama.ai if you haven't already
# Then run:
ollama serve
```

Keep this terminal running!

## 2️⃣ Pull AI Models (in a new terminal)

```bash
ollama pull tinyllama
ollama pull nomic-embed-text
```

Done! (These download only once)

## 3️⃣ Start the HR App (in a new terminal)

```bash
cd "C:\Users\1nh19\Desktop\GENAI PROJECTS\SQL AI ASSISTANT"
streamlit run app.py
```

Your app opens at: **http://localhost:8501** 🎉

---

## ✅ What's Already Done

✓ Python dependencies installed
✓ Database created (10 sample employees)
✓ HR policy documents indexed
✓ AI models configured
✓ All components tested

## 🎯 Try These Questions

- "How many leaves do I have?"
- "What is the maternity leave policy?"
- "When do I retire?"
- "Can I carry forward my casual leaves?"

---

## ⚠️ Issues?

**"Connection refused"** → Start `ollama serve`
**"Model not found"** → Run `ollama pull tinyllama`
**"Low on memory"** → See SETUP.md for smaller models

---

## 📚 More Info

- Full setup guide: **SETUP.md**
- Architecture details: **hr_sql_ai_roadmap.md**
- Run tests: `python test_system.py`

---

**Enjoy! 🚀**
