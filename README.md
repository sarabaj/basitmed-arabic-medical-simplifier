# BasitMed — Arabic Medical Text Simplifier 🩺

BasitMed is an Arabic medical text simplification tool that rewrites complex health content into clearer Modern Standard Arabic. It also explains difficult medical terms, shows a before/after complexity score, and supports Arabic text-to-speech through the browser.

> **Note:** This project is for educational and portfolio purposes only. It does not provide medical diagnosis or medical advice.

## Problem

Medical reports and health information in Arabic are often written in dense clinical language. Many patients may struggle to understand medical terms, instructions, or report summaries. BasitMed aims to make Arabic health content easier to read while preserving the original medical meaning.

## What the App Does

1. **Input** — the user enters Arabic medical text, such as a lab result, radiology note, prescription instruction, or general health text.
2. **Simplification** — the app rewrites the text into clearer Modern Standard Arabic.
3. **Term Explanation** — difficult medical terms are extracted and explained in simple language.
4. **Complexity Score** — the app compares the original and simplified text using a heuristic readability score.
5. **Voice Playback** — the simplified text can be read aloud using the browser Web Speech API.

## Example

**Original text:**

> ارتفاع ضغط الدم قد يؤدي إلى مضاعفات قلبية وكلوية في حال عدم الالتزام بالعلاج.

**Simplified text:**

> إذا كان ضغط الدم مرتفعًا لفترة طويلة ولم يتم علاجه، فقد يؤثر على القلب والكلى.

| Medical Term | Simple Explanation |
|---|---|
| مضاعفات | مشاكل صحية إضافية |
| الالتزام بالعلاج | استخدام الدواء حسب تعليمات الطبيب |

## Features

- Arabic medical text simplification
- Difficult term extraction and explanation
- Arabic RTL user interface
- Complexity score before and after simplification
- Arabic text-to-speech playback
- AI-based simplification using Anthropic Claude API
- Local glossary fallback when no API key is available
- FastAPI backend and simple HTML/CSS/JavaScript frontend

## Tech Stack

| Layer | Technologies |
|---|---|
| Frontend | HTML, CSS, JavaScript, RTL Arabic UI |
| Backend | FastAPI, Python, Pydantic |
| AI/NLP | Anthropic Claude API, prompt-based simplification |
| Fallback Mode | Local Arabic medical glossary |
| Readability | Custom heuristic complexity scoring |
| Voice | Browser Web Speech API |

## Project Structure

```text
basitmed-arabic-medical-simplifier/
├── backend/
│   ├── main.py             # FastAPI app and API endpoints
│   ├── simplifier.py        # AI simplification and fallback logic
│   ├── readability.py       # Arabic complexity scoring
│   ├── term_glossary.py     # Local medical glossary
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── index.html           # Arabic RTL interface
│   ├── style.css
│   └── script.js            # API calls, rendering, text-to-speech
├── .gitignore
└── README.md
```

## How to Run Locally

### 1. Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python main.py
```

For Windows:

```bash
venv\Scripts\activate
```

The backend will run at:

```text
http://localhost:8000
```

API documentation is available at:

```text
http://localhost:8000/docs
```

### 2. Frontend Setup

Open `frontend/index.html` in a browser.

Or run a simple local static server:

```bash
cd frontend
python -m http.server 5500
```

Then open:

```text
http://localhost:5500
```

## Environment Variables

Create a `.env` file inside the `backend` folder using `.env.example`:

```env
ANTHROPIC_API_KEY=your_key_here
ANTHROPIC_MODEL=claude-3-5-sonnet-latest
```

If `ANTHROPIC_API_KEY` is not provided, the app automatically uses the local glossary fallback mode.

## API Endpoint

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Health check |
| POST | `/api/simplify` | Simplify Arabic medical text |

Example request:

```json
{
  "text": "ارتفاع ضغط الدم قد يؤدي إلى مضاعفات قلبية وكلوية.",
  "report_type": "general"
}
```

## Why This Project

BasitMed connects Arabic NLP, healthcare accessibility, AI-assisted text simplification, and user-centered design. It was built as a practical portfolio project to demonstrate how Arabic medical content can be made easier to understand for non-specialist readers.

## Future Improvements

- Add evaluation using real Arabic medical simplification examples
- Expand the Arabic medical glossary
- Add PDF report upload
- Add OCR support for scanned medical reports
- Add optional Saudi dialect explanations
- Add user accounts to save past simplified reports

## GitHub Repository Description

```text
An Arabic medical text simplification tool that rewrites complex health content into clearer Modern Standard Arabic.
```
