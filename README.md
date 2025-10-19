# AI Email Handler Agent (Email Inbox Auto Responder)

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
The Email Inbox Auto Responder is an autonomous agent designed to read incoming emails, classify their intent (Spam, Urgent, Inquiry), and generate contextual, professional replies using an LLM. It demonstrates the core loop of an automated customer support inbox.

## Features
- **JSON Inbox Processing:** Reads simulated emails from a structured JSON file.
- **Intent Triage:** Classifies emails to determine the appropriate response strategy.
- **Auto-Reply Generation:** Drafts professional responses and flags actions (e.g., escalations).

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Process a mock inbox:
```bash
python src/email_agent.py --inbox mock_inbox.json
```
