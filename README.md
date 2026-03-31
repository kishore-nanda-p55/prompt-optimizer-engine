<div align="center">

# 🪄 Prompt Optimizer Engine

**Transform weak, vague prompts into structured, high-quality AI prompts — instantly.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.32%2B-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![Claude AI](https://img.shields.io/badge/Powered%20by-Claude%20AI-6B46C1?style=for-the-badge&logo=anthropic&logoColor=white)](https://anthropic.com)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

<br/>

> **"The quality of your output is only as good as the quality of your prompt."**
>
> This tool fixes that.

<br/>

```
❌  write something about python

✅  ## Role
    You are a senior Python educator with 10+ years of experience.

    ## Task
    Write an engaging introduction to Python covering its core strengths,
    real-world use cases, and why it is a top language for beginners.

    ## Constraints
    - Audience: complete beginners, no prior programming experience
    - Tone: friendly, encouraging, jargon-free
    - Length: 400–600 words

    ## Output Format
    Structured article: hook → 3 labelled sections → motivating close
```

**Score jump: 38/100 (D) → 91/100 (A)**

</div>

---

## ✨ What It Does

| Feature | Details |
|---|---|
| **AI-powered rewriting** | Claude Opus 4.6 restructures your prompt into Role · Task · Constraints · Output Format |
| **Instant quality scoring** | Scores Clarity, Specificity & Completeness (0–100) — no extra API call |
| **Before vs After view** | Side-by-side comparison with delta metrics and letter grade |
| **Adaptive thinking** | Claude thinks before it rewrites, so the output is deeply considered |
| **Model picker** | Switch between Opus 4.6, Sonnet 4.6, and Haiku 4.5 in the sidebar |
| **One-click download** | Export the improved prompt as a `.md` file |
| **Zero config startup** | Run a single script — it installs everything and opens the browser |

---

## 🚀 Quickstart (3 Steps)

### Step 1 — Get Your Free Anthropic API Key

> The API has a **free tier** — no credit card needed to start.

1. Go to **[console.anthropic.com](https://console.anthropic.com)**
2. Click **Sign Up** (or Log In if you have an account)

   ![Sign up page](https://img.shields.io/badge/→-Sign%20Up%20Free-6B46C1?style=flat-square)

3. After logging in, click your **profile icon → API Keys**

   ```
   console.anthropic.com → (top-right avatar) → API Keys → Create Key
   ```

4. Click **Create Key**, give it a name (e.g. `prompt-optimizer`), and **copy** the key

   > ⚠️ The key is shown **only once**. Save it somewhere safe (e.g. a password manager).
   >
   > It looks like: `sk-ant-api03-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx`

5. Keep this key ready for Step 3 below.

---

### Step 2 — Clone the Repo

```bash
git clone https://github.com/YOUR_USERNAME/prompt-optimizer-engine.git
cd prompt-optimizer-engine
```

Or download the ZIP from GitHub → **Code → Download ZIP**, then unzip and open that folder.

---

### Step 3 — Launch the App

**Windows** — double-click `run.bat`, or run in terminal:

```bat
run.bat
```

**macOS / Linux:**

```bash
chmod +x run.sh
./run.sh
```

The script will:
- ✅ Check your Python version
- ✅ Install all dependencies automatically
- ✅ Open the app at `http://localhost:8501`

Then paste your API key into the **sidebar** when the app opens — or set it as an environment variable first:

```bash
# Windows
set ANTHROPIC_API_KEY=sk-ant-api03-...

# macOS / Linux
export ANTHROPIC_API_KEY=sk-ant-api03-...
```

---

## 🎬 Demo

```
┌─────────────────────────────────────────────────────────────────────┐
│                    🪄  Prompt Optimizer Engine                       │
├────────────────────────────┬────────────────────────────────────────┤
│  ⚙️  Settings              │                                        │
│  ─────────────────         │  Your Raw Prompt                       │
│  API Key: [••••••••]       │  ┌──────────────────────────────────┐  │
│                            │  │ write something about python     │  │
│  Model:                    │  └──────────────────────────────────┘  │
│  [claude-opus-4-6    ▼]   │                                        │
│                            │       [ ✨ Improve Prompt ]           │
│  How it works:             │                                        │
│  1. Paste your prompt      ├──────────────────────────────────────  │
│  2. Click Improve          │  Before              After             │
│  3. Compare results        │  ──────              ─────             │
│  4. Check scores           │  write something     ## Role           │
│                            │  about python        You are a...      │
│  Score dimensions:         │                      ## Task           │
│  🎯 Clarity                │  Score: D 38/100     Write an...       │
│  🔬 Specificity            │                      Score: A 91/100   │
│  ✅ Completeness           │                      ▲ +53 pts         │
└────────────────────────────┴────────────────────────────────────────┘
```

---

## 🏗️ Architecture

```
prompt-optimizer-engine/
│
├── app.py            ← Streamlit UI (entry point)
│                        Handles: layout, input, sidebar, score display
│
├── improver.py       ← Claude API integration
│                        Sends prompt → receives structured rewrite
│                        Uses adaptive thinking (claude-opus-4-6)
│
├── scorer.py         ← Heuristic scoring engine (no API cost)
│                        Scores: Clarity · Specificity · Completeness
│                        Returns: 0–100 score + letter grade + feedback
│
├── requirements.txt  ← anthropic, streamlit
│
├── run.bat           ← One-click launcher (Windows)
├── run.sh            ← One-click launcher (macOS/Linux)
│
└── README.md
```

**Data flow:**

```
User types prompt
       │
       ▼
  scorer.py ──────────────→ Before Score (instant, no API)
       │
       ▼
  improver.py ─── Claude API (Opus 4.6 + adaptive thinking) ──→ Improved Prompt
       │
       ▼
  scorer.py ──────────────→ After Score (instant, no API)
       │
       ▼
  app.py ─────────────────→ Side-by-side display + download
```

---

## 📊 Scoring System

Each prompt is scored on three dimensions — **no API call, instant results:**

### Clarity (35% weight)
Measures how unambiguous the prompt is.
- Penalises vague words: *"stuff", "thing", "good", "basically", "kind of"*
- Penalises overly long or overly short sentences

### Specificity (35% weight)
Measures the level of concrete detail.
- Rewards: numbers, action verbs, word count ≥ 25, examples
- Penalises: prompts under 10 words

### Completeness (30% weight)
Measures structural richness.
- +25 pts if a **role** is defined (*"You are…"*, *"Act as…"*)
- +25 pts if **context** is given (*"I am working on…"*, *"because…"*)
- +20 pts if **output format** is specified (*"in JSON"*, *"as a list"*)
- +10 pts if **examples** are included

### Grade Scale

| Score | Grade | Meaning |
|---|---|---|
| 85 – 100 | **A** | Excellent — ready to use |
| 70 – 84  | **B** | Good — minor gaps |
| 55 – 69  | **C** | Fair — needs more detail |
| 40 – 54  | **D** | Weak — significant issues |
| 0 – 39   | **F** | Very weak — start over |

---

## 💡 Use Cases

### 👨‍💻 Developers
Turn `"fix my Python bug"` → a prompt with code context, expected behavior, error message, and output format (fixed code + explanation).

### 📊 Data Scientists
Upgrade `"analyze my data"` → specify dataset structure, statistical methods required, visualizations, and interpretation format.

### ✍️ Content Creators
Transform `"write a blog about AI"` → define tone, audience, word count, SEO keywords, and section structure.

### 🎓 Students & Researchers
Convert `"explain machine learning"` → set audience level, depth, analogies, real-world examples, and summary format.

### 🧪 Prompt Engineers
Use the scoring system to benchmark, compare, and iterate on prompts systematically across projects.

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **UI** | [Streamlit](https://streamlit.io) — pure Python web app |
| **AI Backend** | [Claude Opus 4.6](https://anthropic.com) via Anthropic SDK |
| **Reasoning** | Adaptive Thinking — Claude reasons before rewriting |
| **Scoring** | Custom heuristic engine (regex + keyword analysis) |
| **Language** | Python 3.10+ |

---

## 📋 Requirements

- Python **3.10 or higher**
- `anthropic >= 0.43.0`
- `streamlit >= 1.32.0`
- An Anthropic API key ([get one free](https://console.anthropic.com))

---

## 🔒 Security Note

- **Never commit your API key** to Git.
- The key is entered via the sidebar (not stored in code).
- Optionally use a `.env` file with [python-dotenv](https://pypi.org/project/python-dotenv/) — the app reads `ANTHROPIC_API_KEY` from environment variables automatically.

Add this to `.gitignore` if you use a `.env` file:

```
.env
__pycache__/
*.pyc
```

---

## 🤝 Contributing

Pull requests are welcome! Ideas for improvement:

- [ ] Add a history panel (last N improved prompts)
- [ ] Support custom output templates
- [ ] Add a CLI mode (`python improve.py "your prompt"`)
- [ ] Dark/light theme toggle
- [ ] Export as PDF

---

## 📄 License

MIT License — free to use, modify, and distribute.

---

<div align="center">

**Built with Python · Streamlit · Claude AI**

*If this helped you, consider giving it a ⭐ on GitHub!*

</div>
