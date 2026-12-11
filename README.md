# LLM Engineering Projects

My own hands-on projects from the course **"Mastering Generative AI and LLMs: An 8-Week Hands-On Journey"** by Ed Donner. Each day's work has its own folder and notebook. This repository contains my own work. The course material itself is not included.

> **Status:** work in progress. Items marked `TODO` are for me to fill in from my notebooks and measurements.

## Projects

| Day | Project | Folder | Status |
|---|---|---|---|
| 1 | YouTube video summarizer using an OpenAI model | [`day1-youtube-summarizer`](day1-youtube-summarizer) | Done |
| 2 | The URL summarization with a local model through Ollama | [`day2-ollama-local`](day2-ollama-local) | Done |

## Day 1: YouTube summarizer

**What it does:** takes a YouTube video (`TODO`: URL or transcript) and produces a summary with an OpenAI model.

**How it works**

1. `TODO`: how the transcript or text is obtained (library or method).
2. The text is measured with `tiktoken`, and the cost of a run is estimated from per-million-token input and output prices.
3. The text is sent to the model (`TODO`: model name) with a system prompt (`TODO`: one line describing the prompt).
4. The summary is displayed as Markdown in the notebook.

**Notes**

- Token counts are estimates before the call. The API response reports exact usage.
- Prices change, so the price constants in the notebook need checking against the provider's pricing page.

## Day 2: Local summarization with Ollama

**What it does:** repeats the Day 1 summarization workflow with a model running on my own machine through [Ollama](https://ollama.com), so the text never leaves the computer and there are no API fees.

**Model used:** `TODO` (name and size).

**Setup**

1. Install Ollama from ollama.com.
2. Download the model: `ollama pull <model-name>`
3. Make sure Ollama is running, then open the notebook.


## What I learned

`TODO`: three or four honest points. For example: what broke, how long transcripts affect the result, where the local model was clearly worse or better, what I would change.

## Setup

**Requirements:** Python `TODO` (confirm the version), [uv](https://docs.astral.sh/uv/), an OpenAI API key for Day 1, and Ollama for Day 2.

```
git clone https://github.com/Tsveta-Kamenova/llm-projects.git
cd llm-projects
uv venv
uv pip install -r requirements.txt
```

Copy `.env.example` to `.env` and put your own key in it. The `.env` file is ignored by git. Never commit it.

Then open a notebook in VS Code and select the `.venv` kernel.

## Repository structure

```
llm-projects/
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
├── day1-youtube-summarizer/
│   └── youtube_summarizer.ipynb
└── day2-ollama-local/
    └── TODO-notebook-name.ipynb
```

## Roadmap

- `TODO`: next course projects (RAG, fine-tuning, agents) and my own variations.

## Acknowledgements

Course by Ed Donner. Parts of the starter code come from the course.

