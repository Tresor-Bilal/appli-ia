# Assistant IA local avec Docker Compose

## Présentation

Ce projet consiste à déployer un assistant d'intelligence artificielle local à l'aide de Docker Compose, sans clé API ni service externe d'inférence.

## Technologies utilisées

- Docker et Docker Compose
- Python
- Streamlit
- Ollama
- Llama 3.2 (1B)

## Architecture

L'application repose sur deux services :

- **ollama** : exécution du modèle d'intelligence artificielle.
- **web** : interface utilisateur et communication avec l'API Ollama.

Les deux services communiquent à travers le réseau interne de Docker. Un volume nommé `ollama-data` permet de conserver le modèle téléchargé.

## Installation et démarrage

Prérequis : Docker et Docker Compose installés.

Démarrer les services :

```bash
docker compose up -d --build
```

Télécharger le modèle :

```bash
docker compose exec ollama ollama pull llama3.2:1b
```

Accéder à l'application :

http://localhost:8501

## Améliorations réalisées

- Ajout d'un prompt système configurable pour personnaliser le comportement de l'assistant.
- Gestion des erreurs liées à l'indisponibilité du serveur Ollama ou du modèle.

## Arrêt de l'application

```bash
docker compose down
```

Cette commande conserve le volume contenant le modèle téléchargé.

## Contexte

Projet réalisé dans le cadre d'un travail pratique sur Docker et Docker Compose.

## Rapport du TP

[Consulter le rapport du TP (PDF)](docs/Rapport_TP_Docker_Assistant_IA.pdf)