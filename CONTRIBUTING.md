# Contributing

Thanks for your interest in Email Inbox Auto Responder.

## Setup

- Python 3.9 or newer
- pip install -r requirements.txt
- python -m unittest discover -s tests -v

## Process

- Open an issue first for routing, validation, or drafting changes.
- Unknown and error intents must route to human review, never to sending.
- Drafts need a grounded policy source. Invented pricing is a bug.
- Add tests with fake model replies: invented intents, missing keys, wrong shapes, failures.
- Use synthetic emails only. Never commit API keys or real inbox data.
