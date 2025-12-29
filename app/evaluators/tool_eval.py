
from app.evaluators.base import BaseEvaluator

class ToolCallEvaluator(BaseEvaluator):
    async def evaluate(self, conversation):
        total, correct, hallucinated = 0, 0, 0

        for turn in conversation["turns"]:
            for call in turn.get("tool_calls", []):
                total += 1
                if call["result"].get("status") == "success":
                    correct += 1
                if any(v == "HALLUCINATED" for v in call["parameters"].values()):
                    hallucinated += 1

        accuracy = correct / total if total else 1.0

        return {
            "scores": {
                "tool_accuracy": accuracy
            },
            "issues": [
                {"type": "hallucination", "count": hallucinated}
            ] if hallucinated else []
        }
