"""
Validator (optional): checks consistency between analysis and summary.
"""
from typing import Dict, Any


def validate_summary(summary: Dict, analysis: Dict) -> Dict:
    issues = []
    if 'key_insights' not in summary or not summary['key_insights']:
    issues.append('Missing key insights')
    if analysis.get('num_docs', 0) == 0:
    issues.append('No documents analyzed')
    return {"ok": len(issues) == 0, "issues": issues}