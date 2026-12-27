# Security Policy

Supported version: v0.1.0, the initial public release.

Email sender, subject and body are interpolated into the model prompt, so incoming mail can attempt prompt injection, and full bodies are sent to a third party model API without redaction. Never point this at a real inbox without validation, PII masking, and a human approval gate. Report security concerns privately through https://muhammadrauf.com/ai-solutions/ with synthetic examples only.
