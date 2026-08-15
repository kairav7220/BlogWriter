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
  <a href="#features">Features</a> ·
  <a href="#how-it-works">How It Works</a> ·
  <a href="#quick-start">Quick Start</a> ·
  <a href="#project-structure">Structure</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/python-3.11-blue?logo=python&logoColor=white" alt="Python 3.11"/>
  <img src="https://img.shields.io/badge/LangChain-LCEL-important?logo=langchain" alt="LangChain"/>
  <img src="https://img.shields.io/badge/Streamlit-UI-red?logo=streamlit&logoColor=white" alt="Streamlit"/>
  <img src="https://img.shields.io/badge/Mistral-LLM-blue" alt="Mistral"/>
  <img src="https://img.shields.io/badge/DuckDuckGo-Search-orange" alt="DuckDuckGo"/>
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT"/>
</p>

---

Enter a topic, get a researched blog post. BlogWriter searches the live web for current context, then drafts a short, high-impact post with Mistral AI.

## Features

- **Live Web Research** — DuckDuckGo (via `ddgs`) fetches real current context on any topic
- **Mistral AI** — Drafts engaging posts with temperature 0.9 for creative output
- **Word & Token Counter** — Exact word count plus a real token count from Mistral's tokenizer (`mistral-common`)
- **Copy, Download, Regenerate** — Copy to clipboard, download as `.md`, or regenerate (capped at 3 per topic)
- **Cited Sources** — Every post comes with an expandable list of the sources it was built from
- **Clean Split** — Streamlit UI (`frontend.py`) separate from logic (`backend.py`)

## How It Works

1. You enter a topic in the Streamlit UI.
2. `backend.search_web()` queries DuckDuckGo for live results.
3. The results are injected into a Mistral prompt (`backend.generate_blog()`).
4. The post is rendered with its sources, word/token stats, and export actions.

## Quick Start

```bash
git clone https://github.com/kairav7220/BlogWriter.git
cd BlogWriter
pip install -r requirements.txt
```

Set your Mistral API key in `.streamlit/secrets.toml`:

```toml
MISTRAL_API_KEY="..."
```

> Never commit this file — it is already in `.gitignore`.

Run the app:

```bash
streamlit run frontend.py
```

## Project Structure

```
BlogWriter/
├── frontend.py          # Streamlit UI (theme, actions, session state)
├── backend.py           # Web search, Mistral generation, tokenizer
├── requirements.txt     # Python dependencies
├── CONTRIBUTING.md      # Contribution guide
├── .gitignore
├── .streamlit/
│   ├── config.toml      # App theme
│   └── secrets.toml     # Your API key (gitignored)
└── LICENSE
```

## License

MIT © [kairav7220](https://github.com/kairav7220)
