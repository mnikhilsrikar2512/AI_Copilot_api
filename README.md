# 🚀 Universal AI Copilot

An elite, high-performance writing assistant powered by **FastAPI** and **MLX-LM**. This project is specifically optimized for Apple Silicon (M1/M2/M3) using the `Phi-3-mini` model to provide intelligent content drafting, rewriting, and professional expansion.

## 🛠️ Tech Stack
* **Backend:** [FastAPI](https://fastapi.tiangolo.com/)
* **ML Engine:** [MLX-LM](https://github.com/ml-explore/mlx-examples) (Apple Silicon Optimized)
* **Model:** `Phi-3-mini-4k-instruct-4bit`
* **Frontend:** HTML5 / Vanilla JavaScript / CSS3

---

## 📂 Project Structure
```text
copilot_api/
├── app/
│   ├── core/
│   │   └── config.py      # Model & Generation settings
│   ├── generator.py       # LLM logic & Prompt engineering
│   ├── main.py            # FastAPI routes & CORS setup
│   └── models.py          # Pydantic request schemas
├── index.html             # Web-based interactive editor
├── .gitignore             # Git exclusion rules (prevents large file uploads)
└── requirements.txt       # Project dependencies

```

---

## 🚀 Getting Started

### 1. Prerequisites

* A Mac with Apple Silicon (M1, M2, or M3 chip).
* Python 3.10 or higher.

### 2. Installation

```bash
# Clone the repository
git clone https://github.com/mnikhilsrikar2512/AI_Copilot_api.git
cd AI_Copilot_api

# Create and activate virtual environment
python -m venv cp_venv
source cp_venv/bin/activate

# Install dependencies
pip install -r requirements.txt

```

### 3. Running the Server

Launch the backend with Uvicorn:

```bash
uvicorn app.main:app --reload

```

* **Interactive API Docs (Swagger):** `http://127.0.0.1:8000/docs`
* **Web UI:** Open your local `index.html` file in any modern browser.

---

## 🧪 Tests

The tests use a fake model, so they run without a download:

```bash
pip install pytest httpx
python -m pytest
```

---

## 🔑 Access Keys

Set `API_KEYS` to give each customer their own key. Requests must then send it in the `X-API-Key` header, and removing a key ends that customer's access after a restart. Without `API_KEYS` the API is open, so only run it that way on your own computer.

```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"   # makes a key
API_KEYS="acme:KEY1,beta:KEY2" uvicorn app.main:app
```

The web page has a field for the key. `text` can be up to 8,000 characters and `target_words` up to 400.

---

## 📡 API Endpoints

### `POST /copilot/improve`

The primary endpoint that enhances user input. It automatically detects the intent (Drafting, Explaining, or Rewriting) based on the input text and applies specific prompt engineering.

**Request Payload:**

```json
{
  "text": "draft a sick leave email",
  "target_words": 200,
  "mode": "draft",
  "tone": "friendly"
}

```

`mode` and `tone` are optional. `mode` is `draft`, `explain`, `rewrite`, `enhance`, `shorten` or `proofread`, and is chosen from the text when left out. `tone` is `professional`, `friendly`, `simple` or `persuasive`.

**Response:**

```json
{
  "original": "draft a sick leave email",
  "improved": "Subject: Sick Leave Application - [Your Name]..."
}

```

---

## 🧠 Key Features

* **Native Mac Performance:** Utilizes Apple's MLX framework for near-instant text generation without high RAM usage.
* **Smart Contextual Prompts:** Uses logic-driven instructions to distinguish between creative writing and technical explanations.
* **Auto-Documentation:** Swagger UI is enabled by default at `/docs` for easy testing.
* **Lightweight Repository:** Clean configuration that excludes heavy model binaries and local environments.

---

## 📄 License

This project is open-source and available under the MIT License.
