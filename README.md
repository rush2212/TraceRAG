# TraceRAG

Ask questions about PDFs and public web pages, and get answers with source citations.
Built with Python, FastAPI, Streamlit, LangGraph, and Chroma.

## Features

- Upload multiple PDFs with progress and per-file results.
- Retry failed uploads without resending successful files in the same session.
- Chat with your documents and view tool activity.
- Download conversations as Markdown.
- Use Gemini or an OpenAI-compatible model provider.

## Setup

Use Python 3.11 or 3.12. From the project folder on Linux or macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp backend/.env.example backend/.env
```

Add your `GOOGLE_API_KEY` to `backend/.env`. For another provider, set
`LLM_PROVIDER=openai_compatible`, `OPENAI_BASE_URL`, `OPENAI_MODEL`, and `OPENAI_API_KEY`.
Keep your `.env` file private.

## Run

Start the backend:

```bash
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
```

In a second terminal, activate the same environment and start the interface:

```bash
source .venv/bin/activate
python -m streamlit run frontend/app.py
```

Open http://localhost:8501. Select PDFs in the sidebar, click **Index selected PDFs**,
and ask a question. Use **Download chat notes** to save your conversation.

**New Chat** clears the conversation, but keeps indexed documents. Upload history
lasts for the browser session. Uploading a revised PDF does not remove earlier content.

## Tests

```bash
python -m unittest discover -s tests -v
```

These tests run without model API calls. This demo does not include user accounts
or separate document storage for each user.

<details>
<summary>Original license notice</summary>

MIT License

Copyright (c) 2026 Mootra

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

</details>
