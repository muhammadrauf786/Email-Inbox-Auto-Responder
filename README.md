# Email Inbox Auto Responder: AI Email Triage in Python

A small Python experiment in AI email triage. It loads a JSON inbox, asks one model call to classify each email as Urgent, Spam or Inquiry and draft a reply, then prints a routing action per email.

Full write-up: https://muhammadrauf.com/ai-email-auto-responder-triage-python/

## Scope, read first

Nothing here connects to a real inbox. Sending, deleting, blocking and paging are printed lines, not actions. Every intent that is not exactly Spam or Urgent falls into an else branch that announces Sending auto-reply, including Unknown, Error, invented intents and spam with a trailing space. The drafting prompt explicitly permits inventing a reasonable policy, for example a yearly discount, so replies must never be sent without human review and grounded pricing. When the package or API key is missing, the failure text becomes the reply draft and the run still exits zero. Inbox and model output shapes are not validated: a list of strings crashes, a JSON list or string reply crashes the main loop, and a partial email is processed with None fields. Live model behaviour was not verified in the 2026-12-27 check because the package was unavailable.

## Features

- JSON inbox loading with required inbox flag
- One model call per email: intent classification plus reply draft as JSON
- Printed routing: delete and block for Spam, page on-call for Urgent, auto-reply otherwise
- Mock inbox with urgent, spam and pricing examples included

## Installation

```bash
git clone https://github.com/muhammadrauf786/Email-Inbox-Auto-Responder.git
cd Email-Inbox-Auto-Responder
pip install -r requirements.txt
python src/email_agent.py --inbox mock_inbox.json
```

Set OPENAI_API_KEY in your environment for a live run. Python 3.9 or newer.

## Testing

```bash
python -m unittest discover -s tests -v
```

One test exists and passed in the 2026-12-27 check. Probes that day found all three mock emails classified Unknown with Sending auto-reply and exit zero when the package was absent, missing flag exit two, missing or malformed inbox exit one, empty list and object inbox accepted as zero emails, a string in the list crashing, and a partial email processed with None fields. Fake model replies showed invented intent Billing and spam with a trailing space routing to Sending auto-reply, missing keys defaulting, JSON list and string replies crashing the main loop, and plain fenced or prose wrapped JSON becoming an Error whose parse message is presented as the reply draft.

## Limitations

- No real inbox, sending, deleting, blocking or paging, actions are printed only
- Unsafe default: unknown, error and invented intents route to Sending auto-reply
- Prompt permits inventing policy such as a discount, no grounded pricing source
- No human approval gate, confidence threshold, or needs human bucket
- Email body interpolated into the prompt, injection and PII exposure by design
- Hardcoded dated model, unpinned dependency, 250 token cap can truncate JSON
- One import test only, no fake reply tests

## Contributing

See CONTRIBUTING.md. Routing, validation, and drafting changes need fake reply tests first.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
