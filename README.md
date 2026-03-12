# 🧠 NLP Text Summarizer

Extractive text summarization using NLP word-frequency scoring.  
Built with **Python**, **NLTK**, and **Streamlit**.

**By:** PRIYADHARSHAN S · Information Technology · K.S. Rangasamy College of Technology

---

## 🚀 Deploy on Streamlit Cloud (Free)

### Step 1 — Push to GitHub

```bash
# Create a new repo on github.com, then:
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/YOUR_USERNAME/nlp-summarizer.git
git push -u origin main
```

### Step 2 — Deploy on Streamlit Cloud

1. Go to **[share.streamlit.io](https://share.streamlit.io)**
2. Sign in with your GitHub account
3. Click **"New app"**
4. Select your repository → branch: `main` → Main file: `app.py`
5. Click **"Deploy"** — your app will be live in ~2 minutes!

Your app URL will be: `https://YOUR_USERNAME-nlp-summarizer-app-XXXX.streamlit.app`

---

## 🖥️ Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

---

## 📁 Project Structure

```
nlp-summarizer/
├── app.py              # Streamlit UI
├── summarizer.py       # NLP engine (tokenization, scoring, summary)
├── requirements.txt    # Dependencies
└── README.md
```

---

## ⚙️ How It Works

1. **Text Cleaning** — Remove HTML, normalize whitespace
2. **Sentence Tokenization** — Split into sentences using NLTK
3. **Word Tokenization** — Break sentences into words
4. **Stopword Removal** — Filter out common words (the, is, at…)
5. **Word Frequency Scoring** — Compute normalized word frequencies
6. **Sentence Scoring** — Score sentences by sum of word frequencies ÷ length
7. **Summary Generation** — Select top-N sentences in original order

---

## 📦 Dependencies

| Package | Purpose |
|---------|---------|
| `streamlit` | Web UI framework |
| `nltk` | Tokenization + stopwords |

No paid APIs. No GPU. Runs entirely on free-tier cloud.
