# Smart RAG Routing Agent (LLM Router Agent)

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
The Smart RAG Routing Agent demonstrates an architectural optimization for LLM applications. Before performing an expensive or slow Retrieval-Augmented Generation (RAG) search, a lightweight "router" agent classifies the user's intent. Based on this classification (e.g., Billing, Technical Support, Chit-Chat), the query is routed to a specialized mock backend handler, saving compute resources and improving response time.

## Features
- **Semantic Classification:** Uses a fast LLM call to classify intent.
- **Dynamic Routing:** Executes different backend logic paths based on the classified intent.
- **Graceful Fallback:** Routes ambiguous queries to a general handler.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Provide a query to the router:
```bash
python src/query_router.py --query "How do I update my credit card information?"
```
