import argparse
import json
import os
import sys

try:
    import openai
except ImportError:
    openai = None

def classify_intent(query: str) -> str:
    if not openai:
        print("OpenAI not installed, falling back to basic keyword routing.")
        q = query.lower()
        if "card" in q or "bill" in q or "pay" in q: return "Billing"
        if "error" in q or "bug" in q or "crash" in q: return "Support"
        if "how" in q or "doc" in q or "api" in q: return "Docs"
        return "General"
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("OPENAI_API_KEY not set, falling back to basic keyword routing.")
        return "General"

    openai.api_key = api_key
    
    prompt = f"""You are a query router. Categorize the user's query into exactly one of these categories:
- Billing (for payment, invoice, or credit card issues)
- Support (for technical errors, bugs, or troubleshooting)
- Docs (for "how-to" questions, API usage, or documentation)
- General (for chit-chat, ambiguous, or out-of-scope queries)

User Query: "{query}"

Output ONLY the exact category name as a plain string.
"""
    
    try:
        completion = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a fast, highly accurate classification agent."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=10,
            temperature=0.0
        )
        category = completion.choices[0].message.content.strip()
        
        valid_categories = ["Billing", "Support", "Docs", "General"]
        if category in valid_categories:
            return category
        return "General"
    except Exception as e:
        print(f"AI Router Error: {e}")
        return "General"

def handle_billing(query: str):
    print(f"[HANDLER: Billing] -> Connecting to Stripe / Billing DB for query: '{query}'")
    print("Response: Please visit your account dashboard to update billing details.")

def handle_support(query: str):
    print(f"[HANDLER: Support] -> Connecting to Zendesk / JIRA for query: '{query}'")
    print("Response: I have created a support ticket for this issue. A human agent will respond shortly.")

def handle_docs(query: str):
    print(f"[HANDLER: Docs] -> Executing expensive Vector DB RAG search for query: '{query}'")
    print("Response: According to the documentation, you should use the v2 API endpoint for this.")

def handle_general(query: str):
    print(f"[HANDLER: General] -> Passing to chit-chat LLM for query: '{query}'")
    print("Response: I'm a helpful routing agent! I can help with billing, support, or documentation.")

def main():
    parser = argparse.ArgumentParser(description="Smart LLM Query Router")
    parser.add_argument("--query", type=str, required=True, help="The user query to route")
    args = parser.parse_args()

    print(f"[*] Original Query: {args.query}")
    print("[*] Routing query via LLM classifier...")
    
    intent = classify_intent(args.query)
    print(f"[+] Classified Intent: {intent}\n")
    
    if intent == "Billing":
        handle_billing(args.query)
    elif intent == "Support":
        handle_support(args.query)
    elif intent == "Docs":
        handle_docs(args.query)
    else:
        handle_general(args.query)

if __name__ == "__main__":
    main()
