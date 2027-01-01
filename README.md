# AI Copilot API

A writing assistant that drafts, rewrites, shortens and proofreads text. It has an API and a simple web page, and runs a small AI model on your own Mac, so your text stays on your computer.

![The web page with a text to rewrite in a friendly tone](screenshot.png)

## Features

- **Six jobs:** draft, rewrite, enhance, shorten, proofread and explain
- **Four tones:** professional, friendly, simple and persuasive
- **Length:** aim for a number of words
- **Web page:** with a Copy button
- **Access keys:** one for each customer

It writes one text at a time, and other requests wait their turn.

## Setup

You need a Mac with Apple Silicon (M1 or newer) and Python 3.10 or newer. The model, `Phi-3-mini-4k-instruct-4bit`, downloads the first time you start the app.

```bash
git clone https://github.com/mnikhilsrikar2512/AI_Copilot_api.git
cd AI_Copilot_api
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app
```

- **Web page:** open `index.html` in your browser while the app is running.
- **API docs:** `http://127.0.0.1:8000/docs`

## API

### `POST /copilot/improve`

```json
{
  "text": "draft a sick leave email",
  "target_words": 200,
  "mode": "draft",
  "tone": "friendly"
}
```

```json
{
  "original": "draft a sick leave email",
  "improved": "Subject: Sick leave..."
}
```

| Field | Values |
|---|---|
| `text` | Required, up to 8,000 characters |
| `target_words` | Optional, 1 to 400. Ignored by `proofread` |
| `mode` | Optional: `draft`, `explain`, `rewrite`, `enhance`, `shorten` or `proofread`. Chosen from the text when left out |
| `tone` | Optional: `professional`, `friendly`, `simple` or `persuasive`. Ignored by `proofread` |

### `POST /copilot/edit`

Takes the same request and returns only `{"result": "..."}`.

## Access keys

Set `API_KEYS` to give each customer their own key. Requests must then send it in the `X-API-Key` header, and removing a key ends that customer's access after a restart. Without `API_KEYS` the API is open, so only run it that way on your own computer.

```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"   # makes a key
API_KEYS="acme:KEY1,beta:KEY2" uvicorn app.main:app
```

The web page has a field for the key.

## Files

| File | Purpose |
|---|---|
| `app/main.py` | The API |
| `app/generator.py` | Builds the prompt and runs the model |
| `app/models.py` | Request fields and limits |
| `app/auth.py` | Access keys |
| `app/core/config.py` | Model and generation settings |
| `index.html` | The web page |

## Tests

The tests use a stand-in model, so they need no download or Apple Silicon:

```bash
pip install pytest httpx
python -m pytest
```
