from typing import List, Dict
import statistics




def analyze_documents(docs: List[Dict]) -> Dict:
    """Lightweight analysis: extracts lengths, faux sentiment, and 'themes' from text.
    Replace with real LLM-based analysis or NLP pipelines.
    """
    theme_counts = {}
    sentiments = []
    
    
    for d in docs:
    text = d.get("text", "")
    # naive theme extraction: pick words longer than 6 characters as 'themes'
    words = [w.strip('.,').lower() for w in text.split()]
    themes = [w for w in words if len(w) > 6]
    for t in themes:
    theme_counts[t] = theme_counts.get(t, 0) + 1
    # fake sentiment: positive if even index id, negative otherwise
    sentiments.append(1 if int(d['id'].split('_')[-1]) % 2 == 0 else -0.2)
    
    
    avg_sentiment = statistics.mean(sentiments) if sentiments else 0
    top_themes = sorted(theme_counts.items(), key=lambda x: x[1], reverse=True)[:10]
    
    
    return {
    "num_docs": len(docs),
    "avg_sentiment_score": avg_sentiment,
    "top_themes": top_themes,
    "raw_theme_counts": theme_counts,
    }