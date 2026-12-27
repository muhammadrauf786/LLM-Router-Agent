# LLM Router Agent: Query Intent Routing in Python

A small Python experiment in logical routing. It classifies a user query into Billing, Support, Docs or General with one model call, validates the label exactly, falls back safely, and dispatches to a handler per lane.

Full write-up: https://muhammadrauf.com/llm-query-router-intent-classification-python/

## Scope, read first

The four handlers are printed lines, not integrations. There is no Stripe or billing database connection, no ticket is created, no vector database search runs, and no chit-chat model answers. The support and docs handlers print claims (ticket created, expensive search executing, a fixed v2 endpoint answer) that no code performs, so label them simulated before any real use. When the package is missing, keyword fallback matches substrings without word boundaries, so discard and billion route to Billing and doctor, capital and rapid route to Docs, and Billing keywords are checked first so a billing page bug routes to Billing. When the package is installed but the API key is missing, the message says keyword fallback but the function returns General without keyword checks. Model replies must match the label exactly after stripping, so lowercase or punctuated labels demote to General. No confidence, accuracy, latency or cost measurement exists, so savings over a single handler are a hypothesis. Live model behaviour was not verified in the 2026-12-27 check because the package was unavailable.

## Features

- Four lane intent classification: Billing, Support, Docs, General
- Model prompt with category definitions, ten token cap, temperature zero
- Exact label validation with General fallback on invalid or failed replies
- Keyword fallback when the package is missing
- Required query flag on the command line

## Installation

```bash
git clone https://github.com/muhammadrauf786/LLM-Router-Agent.git
cd LLM-Router-Agent
pip install -r requirements.txt
python src/query_router.py --query "How do I update my credit card information?"
```

Set OPENAI_API_KEY in your environment for a live run. Python 3.9 or newer.

## Testing

```bash
python -m unittest discover -s tests -v
```

One test exists and passed in the 2026-12-27 check. It assumes the package is absent, since the assertions exercise keyword fallback. Probes that day verified substring traps (discard, billion, payday to Billing; Show capital, doctor, rapid, however to Docs), billing priority over bug and how, empty query accepted as General, and missing flag exit two. Fake model replies showed exact labels passing, lowercase, uppercase, punctuated and extra word labels demoting to General, and empty content, empty choices and exceptions returning General after an error line. Installed package with missing key returned General for a billing query despite the fallback message.

## Limitations

- Handlers are mocks that print unperformed claims, no real backend in any lane
- Keyword fallback matches substrings, no word boundaries, fixed lane priority
- Missing key path returns General while announcing keyword fallback
- Exact label match demotes lowercase or punctuated correct answers
- No confidence score, clarifying route, or separate low confidence lane
- No accuracy, latency or cost measurement, savings unproven
- Hardcoded dated model, unpinned dependency, empty query accepted
- Query interpolated into the prompt, lane injection possible
- One test only, and it depends on the package being absent

## Contributing

See CONTRIBUTING.md. Routing changes need fake reply and keyword trap tests first.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
