from typing import List, Dict
import asyncio


async def run_search(query: str, max_results: int = 5) -> List[Dict]:
    """Simulated search that returns placeholder documents.
    Replace this with real LangChain/serpapi/web scraping code as needed.
    """
    # Simulated delay
    await asyncio.sleep(0.2)
    docs = []
    for i in range(max_results):
    docs.append({
    "id": f"doc_{i+1}",
    "title": f"{query} — Synthetic result {i+1}",
    "url": f"https://example.com/{query.replace(' ', '_')}/{i+1}",
    "text": f"This is simulated content for {query}. Paragraph {i+1}. Contains findings, methods, and results."
    })
    return docs