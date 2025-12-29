
from app.evaluators.llm_judge import LLMEvaluator
from app.evaluators.tool_eval import ToolCallEvaluator
from app.evaluators.coherence import CoherenceEvaluator
from app.evaluators.heuristics import HeuristicEvaluator
from app.suggestions import SuggestionEngine

class EvaluationOrchestrator:
    def __init__(self):
        self.evaluators = [
            LLMEvaluator(),
            ToolCallEvaluator(),
            CoherenceEvaluator(),
            HeuristicEvaluator()
        ]
        self.suggester = SuggestionEngine()

    async def run(self, conversation):
        scores = {}
        issues = []

        for ev in self.evaluators:
            result = await ev.evaluate(conversation)
            scores.update(result.get("scores", {}))
            issues.extend(result.get("issues", []))

        suggestions = self.suggester.generate(scores)

        return {
            "scores": scores,
            "issues_detected": issues,
            "improvement_suggestions": suggestions
        }
