import json
import os
from langchain.tools import tool

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(BASE_DIR, "data/fake_patients.json")) as f:
    PATIENTS_DB = json.load(f)

@tool
def get_patient_by_id(patient_id: str) -> str:
    """Récupère les informations d'un patient par son ID."""
    patient = next(
        (p for p in PATIENTS_DB if p["id"] == patient_id),
        None
    )
    if not patient:
        return f"Patient {patient_id} non trouvé."
    return json.dumps(patient)

@tool
def search_patients_by_condition(condition: str) -> str:
    """Recherche des patients par condition médicale."""
    results = [
        p for p in PATIENTS_DB
        if condition.lower() in p["condition"].lower()
    ]
    if not results:
        return "Aucun patient trouvé."
    return json.dumps(results)

@tool
def generate_trial_summary(trial_id: str) -> str:
    """Génère un résumé pour un essai clinique."""
    patients = [
        p for p in PATIENTS_DB
        if p["trial"] == trial_id
    ]
    if not patients:
        return f"Essai {trial_id} non trouvé."
    return f"Essai {trial_id} : {len(patients)} patient(s) enrollé(s)."