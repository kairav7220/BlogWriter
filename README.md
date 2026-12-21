<p align="center">
  <a href="https://blogwriter-5useyetbijcjdfhqwx4mf3.streamlit.app/" target="_blank">
    <img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&height=200&section=header&text=BlogWriter&fontSize=50&fontAlignY=35&desc=Automated%20Blog%20Post%20Generator&descAlignY=55" />
  </a>
</p>

<p align="center">
  <a href="https://blogwriter-5useyetbijcjdfhqwx4mf3.streamlit.app/" target="_blank">
    <img src="https://img.shields.io/badge/Live_Demo-Streamlit-FF4B4B?logo=streamlit&logoColor=white" alt="Live Demo"/>
  </a>
</p>

<p align="center">
  <a href="#features">Features</a> Â·
  <a href="#how-it-works">How It Works</a> Â·
  <a href="#quick-start">Quick Start</a> Â·
  <a href="#project-structure">Structure</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/python-3.11-blue?logo=python&logoColor=white" alt="Python 3.11"/>
  <img src="https://img.shields.io/badge/LangChain-LCEL-important?logo=langchain" alt="LangChain"/>
  <img src="https://img.shields.io/badge/Streamlit-UI-red?logo=streamlit&logoColor=white" alt="Streamlit"/>
  <img src="https://img.shields.io/badge/Groq-LLM-orange" alt="Groq"/>
  <img src="https://img.shields.io/badge/DuckDuckGo-Search-orange" alt="DuckDuckGo"/>
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT"/>
</p>

---

Enter a topic, get a researched blog post. BlogWriter searches the live web for current context, then drafts a short, high-impact post with Groq.

## Features

- **Live Web Research** - DuckDuckGo (via `ddgs`) fetches real current context on any topic
- **Groq LLM** - Drafts engaging posts with `qwen/qwen3.8-27b`
- **Word & Token Counter** - Word count plus a token estimate
- **Copy, Download, Regenerate** - Copy to clipboard, download as `.md`, or regenerate (capped at 3 per topic)
- **Cited Sources** - Every post comes with an expandable list of the sources it was built from
- **Clean Split** - Streamlit UI (`frontend.py`) separate from logic (`backend.py`)

## How It Works

1. You enter a topic in the Streamlit UI.
2. `backend.search_web()` queries DuckDuckGo for live results.
3. The results are injected into a Groq prompt (`backend.generate_blog()`).
4. The post is rendered with its sources, word/token stats, and export actions.

## Quick Start

```bash
git clone https://github.com/kairav7220/BlogWriter.git
cd BlogWriter
pip install -r requirements.txt
```

Set your Groq API key in `.streamlit/secrets.toml` (or `.env`):

```toml
GROQ_API_KEY="gsk_..."
```

> Never commit this file â€” it is already in `.gitignore`.

Run the app:

```bash
streamlit run frontend.py
```

## Project Structure

```
BlogWriter/
â”œâ”€â”€ frontend.py          # Streamlit UI (theme, actions, session state)
├── backend.py           # Web search, Groq generation, token estimate
â”œâ”€â”€ requirements.txt     # Python dependencies
â”œâ”€â”€ CONTRIBUTING.md      # Contribution guide
â”œâ”€â”€ .gitignore
â”œâ”€â”€ .streamlit/
â”‚   â”œâ”€â”€ config.toml      # App theme
â”‚   â””â”€â”€ secrets.toml     # Your API key (gitignored)
â””â”€â”€ LICENSE
```

## License

MIT Â© [kairav7220](https://github.com/kairav7220)

