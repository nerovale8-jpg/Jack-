# Jack: Gaming + Devotional Companion

An AI chat buddy for gaming and daily devotionals, built with Streamlit and the Claude API.

## Run it

1. Get an API key from the Claude Console (usage is paid).
2. Install and start:

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY="your-key"   # Windows PowerShell: $env:ANTHROPIC_API_KEY="your-key"
streamlit run app.py
```

## Customize

Edit `persona.txt` for personality, and `BOT_NAME` in `app.py` for the name.

## Put it online

On Streamlit Community Cloud, pick this repo and add this under the app's Secrets:

```toml
ANTHROPIC_API_KEY = "your-key"
```

Never commit your API key to GitHub. Anyone who can use your deployed app spends your API credit.
