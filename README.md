LangGraph Multi-Agent Smart Research Assistant


Overview
--------
This project demonstrates a LangGraph-based multi-agent workflow that performs
an automated literature review: Search -> Analyze -> Summarize -> (optional) Validate/Format.


Structure
---------
- main.py : LangGraph workflow and orchestration
- app.py : FastAPI endpoint to trigger the workflow
- agents/ : Agent modules (search, analysis, summarizer, validator)
- requirements.txt : Python dependencies
- README.md : This file


Quickstart
----------
1. Create a virtualenv, install requirements: pip install -r requirements.txt
2. Set environment variables (OpenAI API key or other LLM provider keys) in .env
3. Run the app: uvicorn app:app --reload
4. POST to /run-workflow with JSON: {"query": "quantum computing literature review"}


Notes
-----
- Agents use a combination of LangGraph nodes, and LangChain tools for search (simulated)
- This repository uses simple, testable placeholders for web retrieval that you can replace
with real scrapers or APIs.