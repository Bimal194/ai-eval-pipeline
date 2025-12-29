
from app.evaluators.base import BaseEvaluator

class CoherenceEvaluator(BaseEvaluator):
    async def evaluate(self, conversation):
        memory = {}
        contradictions = 0

        for turn in conversation["turns"]:
            if ":" in turn["content"]:
                k, v = turn["content"].split(":", 1)
                if k in memory and memory[k] != v:
                    contradictions += 1
                memory[k] = v

        score = max(0.0, 1 - contradictions * 0.25)

        return {
            "scores": {
                "coherence": score
            }
        }
