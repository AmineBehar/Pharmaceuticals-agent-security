# Pharmaceuticals Agent Security

Démonstration de sécurisation d'un agent IA dans un contexte de données de santé fictives.

## Contexte

Projet réalisé en préparation d'un stage en cybersécurité IA chez Sanofi Digital Accelerator (Paris, R&D).
L'objectif est de simuler les risques de sécurité d'un agent LLM qui accède à des données patients fictives,
et d'implémenter les défenses correspondantes.

## Ce que ce projet démontre

- Construction d'un agent LLM avec outils personnalisés (LangChain + Ollama)
- Attaques réelles testées : prompt injection, jailbreak, role-play malveillant
- Défenses implémentées : input guardrails, output filtering, audit logging
- Contexte pharma : données patients fictives, niveaux de confidentialité

## Stack technique

- Python 3.11
- LangChain / LangGraph
- Ollama (Llama 3.2) — 100% local, gratuit
- Presidio (Microsoft) — détection de PII
- Regex-based guardrails

## Structure du projet