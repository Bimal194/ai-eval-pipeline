
from app.evaluators.base import BaseEvaluator

class HeuristicEvaluator(BaseEvaluator):
    async def evaluate(self, conversation):
        issues = []
        latency = conversation["metadata"].get("total_latency_ms", 0)

        if latency > 1000:
            issues.append({
                "type": "latency",
                "severity": "warning",
                "value": latency
            })

        return {
            "scores": {
                "latency_score": 1.0 if latency <= 1000 else 0.7
            },
            "issues": issues
        }
