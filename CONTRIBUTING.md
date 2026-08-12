# Contributing

Thanks for your interest in BlogWriter! All contributions are welcome.

## Setup

```bash
git clone https://github.com/kairav7220/BlogWriter.git
cd BlogWriter
pip install -r requirements.txt
```

Add your Mistral API key to `.streamlit/secrets.toml`:

```toml
MISTRAL_API_KEY="..."
```

Run the app:

```bash
streamlit run frontend.py
```

## Development

- Fork the repo and create a feature branch.
- Keep the split clean: UI in `frontend.py`, logic in `backend.py`.
- Make sure `.streamlit/secrets.toml` stays untracked (it's in `.gitignore`).
- Verify your changes run with `streamlit run frontend.py`.

## PR Guidelines

- One feature or fix per PR.
- Describe what the change does and how you tested it.
- Keep the diff focused — avoid unrelated renames or formatting churn.
- Update the README if your change affects setup, structure, or features.
