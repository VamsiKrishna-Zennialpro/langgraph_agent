"""
Summarizer Agent: constructs a structured report using the analysis and original documents.
In production, this would call an LLM with a high-quality prompt. Here we show a placeholder.
"""
from typing import Dict, List




def build_summary(query: str, docs: List[Dict], analysis: Dict) -> Dict:

    intro = f"This report summarizes literature for the topic: '{query}'. {analysis['num_docs']} documents were analyzed."
    insights = []
    # build a couple of insights derived from themes and sentiment
    if analysis['top_themes']:
    insights.append(f"Top themes: {', '.join([t for t,_ in analysis['top_themes'][:5]])}.")
    insights.append(f"Average sentiment score across documents: {analysis['avg_sentiment_score']:.2f}.")
    
    
    # future trends: naive extrapolation
    future_trends = [
    "Increased replication studies and reproducibility focus.",
    "A rise in cross-disciplinary approaches combining methods."
    ]
    
    
    references = [{"title": d['title'], "url": d['url']} for d in docs]
    
    
    return {
    "introduction": intro,
    "key_insights": insights,
    "future_trends": future_trends,
    "references": references
    }