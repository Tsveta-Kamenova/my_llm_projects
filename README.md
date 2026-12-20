# LLM Engineering Projects
 
My own notebooks from the course **"Mastering Generative AI and LLMs: An 8-Week Hands-On Journey"** by Ed Donner. This repository contains my own work, organised by course week. The course material itself is not included.
 
## Projects
 
| Day | Project | Where |
|---|---|---|
| 1 | YouTube video summarizer using an OpenAI model | [`week1/day1_youtube_summarizer.ipynb`](week1/day1_youtube_summarizer.ipynb) |
| 1 | Banking operations learning document from a web page, using a stronger OpenAI model | [`week1/day1_summarize_legal.ipynb`](week1/day1_summarize_legal.ipynb) |
| 2 | Website summarizer using a local model through Ollama | [`week1/day2_Ollama.ipynb`](week1/day2_Ollama.ipynb) |
| 3 | Learning notes: types of models, a short history of LLMs, tokens and context windows | [`week1/`](week1) |
 
## Day 1: YouTube video summarizer
 
Takes a YouTube URL and produces a structured summary of the video.
 
1. Extracts the video ID from common YouTube URL formats (`watch`, `youtu.be`, `embed`, `shorts`).
2. Fetches the transcript with `youtube-transcript-api`. Bulgarian captions are requested.
3. Estimates the input tokens locally with `tiktoken` and the maximum cost from per-million-token prices, then **asks for confirmation (y/n) before spending anything**.
4. Streams the summary from the OpenAI API, then prints the actual token usage and cost reported by the API.
5. Saves the result as a Markdown file (`summary_day1.md`). If the run was cancelled, nothing is saved.
 
**Settings:** model `gpt-4o-mini`, output limit 1,200 tokens, prices of $0.15 per 1M input tokens and $0.60 per 1M output tokens (checked December 2026; prices change, so verify them on OpenAI's pricing page before relying on them). The summary is written in Bulgarian by default, in five sections: overview, key takeaways, detailed summary, important claims and evidence, conclusion.
 
## Day 1: Banking operations learning document
 
Turns a web page about payments into a structured learning document for a data analyst who is new to banking. The page used is the European Payments Council's explanation of clearing and settlement mechanisms for SEPA payments.
 
1. Fetches the page with `scraper.fetch_website_contents` (default limit of 20,000 characters) and prints the length and the extracted text, so I can see what the model will receive.
2. A long system prompt sets the role of a banking operations and payments specialist teaching a learner who knows data analysis but has never worked in a bank. It also sets source rules: treat the page as the primary reference, do not invent processes or requirements, say when the page does not cover something, and label any extra explanation as supplementary banking knowledge.
3. The user prompt asks for ten sections: an executive summary, terminology, how a credit transfer works behind the scenes, clearing versus settlement with a numerical netting example, the different clearing and settlement arrangements, the roles of the organisations involved, the operational view inside a bank, a data analyst's view with KPIs, a case study, and key takeaways with a knowledge check and answers.
4. Calls a stronger OpenAI model (set in `MODEL`) with `reasoning_effort="medium"` and a limit of 10,000 completion tokens, then displays the result as Markdown.
 
A model's explanation of payment processes is a study aid, not a statement of how any particular bank works. The page is short, so much of what the prompt asks for (examples, KPIs, the case study) comes from the model's general knowledge rather than from the page, and it has to be checked against authoritative sources.
 
## Day 2: Website summarizer with Ollama
 
Summarizes a web page with a model that runs on my own computer. The notebook was cleaned up after the first version.
 
1. Connects to a local [Ollama](https://ollama.com) server through its OpenAI-compatible endpoint (`http://localhost:11434/v1`), using the same `openai` client library as Day 1.
2. Downloads the small `llama3.2:1b` model with `ollama pull`.
3. Fetches a page's title and text with `scraper.fetch_website_contents`.
4. Sends the text to the local model with a system prompt asking for a short, humorous Markdown summary, and displays it in the notebook.
 
The Ollama cells need no API key, and the page text is not sent to any external model service.
 
## Day 3: Notes on models, history, tokens and context
 
A notebook of learning notes covering the different types of models, a short history of LLMs, and definitions of tokens and context windows. It contains no application code.
 
## The scraper
 
`week1/scraper.py` started from the version in the course and I rewrote large parts of it:
 
- A 10-second timeout, so a slow site cannot hang the notebook.
- An HTTP status check and a content-type check, so an error page or a PDF raises a clear error instead of being summarized as if it were the site.
- Downloaded pages are cached, so asking for the same URL twice downloads it once.
- Navigation, header, footer and similar tags are removed, and the main or article area is preferred when the page marks one. Inside that area, headers and footers are kept, because they usually belong to the content.
- A configurable `max_chars` limit (default 20,000), with the text cut at a line break so it never ends in the middle of a word.
- Links come back as clean, absolute, de-duplicated http(s) URLs.
 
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
- A character limit that is too small quietly turns a long document into a summary of its first part, so I check the length and the start of the text before summarizing.
- A stronger model writes better and follows instructions more closely, but it cannot add facts that are not in the source text.
- A prompt for formal documents should tell the model to stay within the source and to say when something is not covered.
- Web pages carry navigation text and tables that waste the limit, so cleaning the text is part of the job. Without timeouts and status checks, an error page can end up summarized as if it were the content.
- Tokens, not characters, are the unit that limits how much a model can read, and the context window limits input and output together.
 
## Known limitations
 
- The Markdown section headings in the Day 1 YouTube prompt are written in Bulgarian, even if another output language is requested.
- The YouTube summary is capped at 1,200 output tokens, so a long summary can be cut off.
- Whole transcripts and whole pages go into one request. Texts longer than the model's context window would need chunking, which is not implemented yet.
- The YouTube summarizer works only for videos with captions in the requested language.
- Prices are hard-coded constants in the YouTube notebook and need manual updating. The banking learning document does not report token usage or cost yet.
- The scraper reads one page as plain text. Pages that depend on JavaScript return little content, and long tables add noise.
- In the banking learning document, the parts that go beyond the source page are the model's own knowledge and are not verified.
- `llama3.2:1b` is a very small model, so the quality of its summaries is limited.
- Model summaries can contain mistakes and should be checked against the source.
 
## Setup
 
**Requirements:** Python 3.11 or newer (developed on 3.12), [uv](https://docs.astral.sh/uv/), an OpenAI API key for the Day 1 notebooks, and Ollama for Day 2.
 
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
3. Open a notebook in VS Code and select the `.venv` kernel. Keep `scraper.py` in the same folder as the notebooks that import it.
 
## Repository structure
 
```
my_llm_projects/
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
└── week1/
    ├── day1_youtube_summarizer.ipynb
    ├── day1_summarize_legal.ipynb
    ├── day2_Ollama.ipynb
        └── scraper.py
```
 
Summary files created by the notebooks (for example `summary_day1.md`) are saved next to the notebook that produced them.
 
## Acknowledgements
 
Course by Ed Donner. `scraper.py` started from the version in the course repository ([ed-donner/llm_engineering](https://github.com/ed-donner/llm_engineering)), and parts of the Day 2 notebook are adapted from it. Both remain subject to that repository's license.
 
## License
 
No license has been chosen for my own code yet.
 