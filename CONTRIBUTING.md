# Contributing

Thanks for your interest in LLM Router Agent.

## Setup

- Python 3.9 or newer
- pip install -r requirements.txt
- python -m unittest discover -s tests -v

## Process

- Open an issue first for lane, validation, or fallback changes.
- Keyword matching must use word boundaries. Substring traps are bugs.
- Fallback messages must describe what actually happens.
- Mock handlers must label simulated actions as simulated.
- Add tests with fake model replies and trap queries. Never commit API keys.
