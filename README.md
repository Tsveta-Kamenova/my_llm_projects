# LLM Engineering Projects

My own notebooks from the course **"Mastering Generative AI and LLMs: An 8-Week Hands-On Journey"** by Ed Donner. This repository contains my own work, organised by course week. The course material itself is not included.

## Projects

| Day | Project | Notebook |
|---|---|---|
| 1 | YouTube video summarizer using an OpenAI model | [`week1/day1_youtube_summarizer.ipynb`](week1/day1_youtube_summarizer.ipynb) |
| 2 | Website summarizer using a local model through Ollama | [`week1/day2_Ollama.ipynb`](week1/day2_Ollama.ipynb) |

## Day 1: YouTube video summarizer

Takes a YouTube URL and produces a structured summary of the video.

1. Extracts the video ID from common YouTube URL formats (`watch`, `youtu.be`, `embed`, `shorts`).
2. Fetches the transcript with `youtube-transcript-api`. Bulgarian captions are requested.
3. Estimates the input tokens locally with `tiktoken` and the maximum cost from per-million-token prices, then **asks for confirmation (y/n) before spending anything**.
4. Streams the summary from the OpenAI API, then prints the actual token usage and cost reported by the API.
5. Saves the result as a Markdown file (`summary_day1.md`). If the run was cancelled, nothing is saved.

**Settings:** model `gpt-4o-mini`, output limit 1,200 tokens, prices of $0.15 per 1M input tokens and $0.60 per 1M output tokens (checked December 2026; prices change, so verify them on OpenAI's pricing page before relying on them). The summary is written in Bulgarian by default, in five sections: overview, key takeaways, detailed summary, important claims and evidence, conclusion.

## Day 2: Website summarizer with Ollama

Summarizes a web page with a model that runs on my own computer.

1. Connects to a local [Ollama](https://ollama.com) server through its OpenAI-compatible endpoint (`http://localhost:11434/v1`), using the same `openai` client library as Day 1.
2. Downloads the small `llama3.2:1b` model with `ollama pull`.
3. Fetches a page's title and text with `scraper.fetch_website_contents` (the first 2,000 characters).
4. Sends the text to the local model with a system prompt asking for a short, humorous Markdown summary, and displays it in the notebook.

The Ollama cells need no API key, and the page text is not sent to any external model service.

## What I learned

- Fetching a transcript and counting tokens with `tiktoken` both run locally and cost nothing. Only the model call uses billable tokens.
- A token count before the call is an estimate. The usage the API reports afterwards is the number to trust.
- A chat request is a list of messages with roles: the system message sets the behaviour and the user message carries the task.
- Streaming shows the answer as it is generated, and the usage information arrives in the final chunk.
- A confirmation prompt before the API call protects against surprise costs.
- Ollama serves an OpenAI-compatible API, so the same client code can talk to a local model by changing the `base_url` and the model name.
- A cancelled run returned `None`, and saving it wrote the word "None" into the summary file, until I added a check before saving.
- Each notebook is its own session, so it needs its own imports. A notebook must also use the right kernel, which here is the project's `.venv`.
- API keys belong in `.env`, which `.gitignore` keeps out of the repository. `.env.example` shows the expected format without a real key.

## Known limitations

- The Markdown section headings in the Day 1 prompt are written in Bulgarian, even if another output language is requested.
- The output is capped at 1,200 tokens, so a long summary can be cut off.
- The whole transcript goes into one request. Very long videos could exceed the model's context window, and there is no chunking yet.
- Day 1 works only for videos with captions in the requested language.
- Prices are hard-coded constants and need manual updating.
- Day 2 reads only the first 2,000 characters of a page, which are often navigation text, and pages that depend on JavaScript return little content.
- `llama3.2:1b` is a very small model, so the quality of its summaries is limited.

## Setup

**Requirements:** Python 3.11 or newer (developed on 3.12), [uv](https://docs.astral.sh/uv/), an OpenAI API key for Day 1, and Ollama for Day 2.

```
git clone https://github.com/Tsveta-Kamenova/my_llm_projects.git
cd my_llm_projects
uv venv
uv pip install -r requirements.txt
Copy-Item .env.example .env
```

The last command is for PowerShell. On macOS or Linux use `cp .env.example .env`.

1. Open `.env` and replace the placeholder with your own OpenAI API key. The file is ignored by git, so never commit it.
2. For Day 2, install Ollama, then run `ollama pull llama3.2:1b` and make sure the Ollama server is running.
3. Open a notebook in VS Code and select the `.venv` kernel. Keep `scraper.py` in the same folder as the Day 2 notebook.

## Repository structure

```
my_llm_projects/
├── README.md
├── requirements.txt
├── .gitignore
└── week1/
    ├── day1_youtube_summarizer.ipynb
    ├── day2_Ollama.ipynb
    └── scraper.py
```

Summary files created by the notebooks (for example `summary_day1.md`) are saved next to the notebook that produced them.

## Acknowledgements

Course by Ed Donner. `scraper.py` and parts of the Day 2 notebook are adapted from the course repository ([ed-donner/llm_engineering](https://github.com/ed-donner/llm_engineering)) and remain subject to its license.

