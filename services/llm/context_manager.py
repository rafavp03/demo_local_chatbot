from services.llm.prompts import Prompts as p

class ContextManager:
    def __init__(self):
        self.contexts = {
            "default": p.default_context_prompt,
            "academic": p.academic_context_prompt,
            "mental_health": p.mental_health_context_prompt,
            "technical": p.technical_context_prompt,
        }
        self.current_context = self.contexts["default"]
        self.context_tracker = []