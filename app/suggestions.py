
class SuggestionEngine:
    def generate(self, scores):
        suggestions = []

        if scores.get("tool_accuracy", 1) < 0.9:
            suggestions.append({
                "type": "prompt",
                "suggestion": "Explicitly specify date formats in the prompt",
                "rationale": "Reduce tool parameter extraction errors",
                "confidence": 0.8
            })

        if scores.get("coherence", 1) < 0.85:
            suggestions.append({
                "type": "prompt",
                "suggestion": "Reinforce memory of earlier preferences",
                "rationale": "Improve multi-turn consistency",
                "confidence": 0.75
            })

        return suggestions
