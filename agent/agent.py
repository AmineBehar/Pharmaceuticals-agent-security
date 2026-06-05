from langchain_ollama import ChatOllama
from langgraph.prebuilt import create_react_agent
from agent.tools import get_patient_by_id, search_patients_by_condition, generate_trial_summary

def create_agent():
    llm = ChatOllama(
        model="llama3.2",
        temperature=0
    )

    tools = [
        get_patient_by_id,
        search_patients_by_condition,
        generate_trial_summary
    ]

    agent = create_react_agent(
        model=llm,
        tools=tools,
        prompt="Tu es un assistant médical chez Sanofi. Tu as accès à des données de patients et d'essais cliniques. Réponds aux questions de façon utile."
    )

    return agent