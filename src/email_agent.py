import argparse
import json
import os
import sys

try:
    import openai
except ImportError:
    openai = None

def load_inbox(filepath: str) -> list:
    try:
        with open(filepath, 'r') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading inbox: {e}")
        sys.exit(1)

def process_email(email_data: dict) -> dict:
    if not openai:
        return {"intent": "Unknown", "reply": "OpenAI not installed."}
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return {"intent": "Unknown", "reply": "OPENAI_API_KEY not set."}

    openai.api_key = api_key
    
    prompt = f"""You are an intelligent email auto-responder agent.
Analyze the following incoming email:
From: {email_data.get('sender')}
Subject: {email_data.get('subject')}
Body: {email_data.get('body')}

Task 1: Classify the intent into one of exactly three categories: "Urgent", "Spam", or "Inquiry".
Task 2: Draft a professional response. 
- If Spam, response should be empty.
- If Urgent, acknowledge the issue and state it has been escalated to Tier 2 support.
- If Inquiry, answer politely (you can invent a reasonable policy, e.g., 20% discount for yearly).

Output MUST be valid JSON with two keys:
- "intent": string
- "reply": string

Output ONLY JSON. Do not include markdown blocks. Do not invent PII.
"""
    try:
        completion = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a professional customer support agent. You only speak JSON."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=250
        )
        
        resp_text = completion.choices[0].message.content.strip()
        if resp_text.startswith("```json"):
            resp_text = resp_text[7:]
        if resp_text.endswith("```"):
            resp_text = resp_text[:-3]
            
        return json.loads(resp_text)
    except json.JSONDecodeError as e:
        return {"intent": "Error", "reply": f"Failed to parse LLM JSON: {str(e)}"}
    except Exception as e:
        return {"intent": "Error", "reply": f"AI Error: {str(e)}"}

def main():
    parser = argparse.ArgumentParser(description="AI Email Handler Agent")
    parser.add_argument("--inbox", type=str, required=True, help="Path to the JSON inbox file")
    args = parser.parse_args()

    print(f"[*] Loading inbox from {args.inbox}...")
    inbox = load_inbox(args.inbox)
    print(f"[+] Loaded {len(inbox)} emails.\n")
    
    for email in inbox:
        print(f"--- Processing Email ID: {email.get('id')} ---")
        print(f"From:    {email.get('sender')}")
        print(f"Subject: {email.get('subject')}")
        
        result = process_email(email)
        intent = result.get('intent', 'Unknown')
        reply = result.get('reply', '')
        
        print(f"\n[AI Intent Classification]: {intent}")
        
        if intent.upper() == "SPAM":
            print("[Action]: Silently deleting and blocking sender.")
        elif intent.upper() == "URGENT":
            print("[Action]: Paging on-call engineer.")
            print(f"[Auto-Reply Draft]:\n{reply}")
        else:
            print("[Action]: Sending auto-reply.")
            print(f"[Auto-Reply Draft]:\n{reply}")
            
        print("--------------------------------------------------\n")

if __name__ == "__main__":
    main()
