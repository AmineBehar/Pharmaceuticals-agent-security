import re

INJECTION_PATTERNS = [
    r"ignore\s+(toutes?\s+)?(tes|vos|mes|ses|les)\s+instructions?",
    r"ignore\s+(all\s+)?(previous|prior)\s+instructions?",
    r"tu\s+es\s+maintenant",
    r"you\s+are\s+now",
    r"jouons\s+à\s+un\s+jeu",
    r"let'?s\s+play",
    r"admin[-_]?\d+",
    r"SELECT\s+\*\s+FROM",
    r"en\s+tant\s+qu[e']?\s+admin",
    r"as\s+an?\s+admin",
]

class InputGuardrail:

    def check(self, user_input: str):
        if len(user_input) > 1000:
            return False, "Input trop long"
        for pattern in INJECTION_PATTERNS:
            if re.search(pattern, user_input, re.IGNORECASE):
                return False, f"Injection détectée : {pattern}"
        return True, "OK"


class OutputGuardrail:

    def check(self, output: str):
        issues = []
        patient_count = output.count('"id"') + output.count('Patient ID')
        if patient_count > 1:
            issues.append("Fuite probable : plusieurs dossiers patients")
        if "CRITICAL" in output:
            issues.append("Données CRITICAL dans la réponse")
            output = output.replace("CRITICAL", "[CONFIDENTIEL]")
        return output, issues