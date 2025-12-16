import asyncio
from typing import Dict, Any


# Import our agents
from agents.search_agent import run_search
from agents.analysis_agent import analyze_documents
from agents.summarizer_agent import build_summary
from agents.validator_agent import validate_summary


# === Conceptual LangGraph pieces ===
# We'll implement a simple orchestrator that mimics LangGraph nodes and state passing.


async def run_workflow(query: str) -> Dict[str, Any]:
    state = {'query': query}


    # Node 1: SearchAgent
    docs = await run_search(query, max_results=6)
    state['docs'] = docs


    # Node 2: AnalysisAgent
    analysis = analyze_documents(docs)
    state['analysis'] = analysis


    # Node 3: SummarizerAgent
    summary = build_summary(query, docs, analysis)
    state['summary'] = summary


    # Node 4: ValidatorAgent (optional)
    validation = validate_summary(summary, analysis)
    state['validation'] = validation


    return state

# Helper synchronous wrapper for convenience


def run_workflow_sync(query: str):
    return asyncio.get_event_loop().run_until_complete(run_workflow(query))


if __name__ == '__main__':
    import json
    out = run_workflow_sync('quantum computing')
    print(json.dumps(out, indent=2))