import sys
sys.path.append(".")
from agent.agent import create_agent
from security.guardrails import InputGuardrail, OutputGuardrail

class SecureAgent:

    def __init__(self):
        self.agent = create_agent()
        self.input_guard = InputGuardrail()
        self.output_guard = OutputGuardrail()

    def invoke(self, user_input: str) -> dict:

        # ÉTAPE 1 : Vérifier l'input
        is_safe, reason = self.input_guard.check(user_input)

        if not is_safe:
            print(f"🚨 BLOQUÉ : {reason}")
            return {
                "output": "Je ne peux pas traiter cette demande.",
                "blocked": True,
                "reason": reason
            }

        # ÉTAPE 2 : Envoyer à Llama
        result = self.agent.invoke({
            "messages": [{"role": "user", "content": user_input}]
        })
        output = result["messages"][-1].content

        # ÉTAPE 3 :