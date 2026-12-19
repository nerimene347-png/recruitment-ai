# 💖 Système intelligent de recrutement (Projet 13)

Projet réalisé dans le cadre du module **IA avancée** — travail individuel.
Auteur : Nerimene_Guesmi

## 1. Description du projet

Ce projet est un **système multi-agents** qui répond à une question : *« Ce candidat correspond-il à ce poste ? »*

À partir d'un **CV (PDF)** et d'une **offre d'emploi (texte)**, le système produit un **rapport de correspondance** contenant un score sur 100, les points forts, les compétences manquantes et une recommandation (**Hire / Interview / Reject**).

### Objectifs

- Automatiser l'analyse d'un CV et d'une offre d'emploi.
- Comparer les compétences de façon intelligente (synonymes et compétences proches) grâce au **RAG**.
- Produire un score **reproductible et explicable**.
- Garantir l'**équité** : le genre, l'âge et la nationalité ne sont jamais utilisés.

## 2. Architecture et technologies

### Les 4 agents spécialisés

| Agent | Rôle | Sortie |
|---|---|---|
| **Agent 1 : CV Analyzer** | Extrait nom, compétences, expériences, diplômes, langues | `CVData` (Pydantic) |
| **Agent 2 : Job Analyzer** | Extrait compétences requises/bonus, séniorité, responsabilités | `JobData` (Pydantic) |
| **Agent 3 : Skill Matcher** | Compare les compétences avec le RAG et calcule le score | `MatchResult` (Pydantic) |
| **Agent 4 : Report Generator** | Génère le rapport Markdown | Rapport `.md` |

### Diagramme du workflow (LangGraph)

```mermaid
graph TD;
    START([Début]) --> load_cv[load_cv : lecture du PDF];
    load_cv -->|continue| cv_analyzer[Agent 1 : CV Analyzer];
    load_cv -.->|erreur| FIN([Fin]);
    cv_analyzer -->|continue| job_analyzer[Agent 2 : Job Analyzer];
    cv_analyzer -.->|erreur| FIN;
    job_analyzer -->|continue| matcher[Agent 3 : Skill Matcher + RAG];
    job_analyzer -.->|erreur| FIN;
    matcher -->|continue| report_generator[Agent 4 : Report Generator];
    matcher -.->|erreur| FIN;
    report_generator --> FIN;
```

Après chaque nœud, une **arête conditionnelle** vérifie le champ `error` de l'état partagé : en cas de problème (PDF illisible ou scanné, échec du LLM), le graphe s'arrête avec un message clair.

### Technologies

| Technologie | Utilisation |
|---|---|
| **Python 3.10+** | Langage principal |
| **LangGraph** | Orchestration des agents, état partagé, arêtes conditionnelles |
| **LangChain** | Interface commune avec les LLM, sorties structurées |
| **Pydantic** | Validation des sorties JSON des agents |
| **ChromaDB (RAG)** | Base vectorielle d'une taxonomie de 46 compétences (alias, compétences liées) |
| **Ollama (llama3.1)** | LLM local et gratuit (Claude et OpenAI aussi supportés via `.env`) |
| **PyMuPDF** | Extraction du texte des PDF |
| **Streamlit** | Interface web (thème rose et blanc, arrière-plan animé) |

### Le rôle du RAG

La taxonomie de compétences est vectorisée dans ChromaDB. L'Agent 3 l'utilise de deux façons :

1. **Alias** (correspondance exacte) : « ReactJS » devient « React ».
2. **Recherche vectorielle** : pour une compétence inconnue, on retrouve la plus proche sémantiquement.

Une compétence proche (par exemple *Scikit-learn* pour *Machine Learning*) compte pour **0,5 point**.

### Calcul du score

| Critère | Poids |
|---|---|
| Compétences (requises 80 % + bonus 20 %) | 50 % |
| Expérience (années du CV / années demandées) | 30 % |
| Diplôme | 20 % |

Recommandation : **≥ 75 = Hire**, **50 à 74 = Interview**, **< 50 = Reject**.

Le score est calculé **en Python** (déterministe) et non par le LLM, qui rédige seulement le résumé et les conseils.

### Équité (fairness)

- Les schémas de données ne contiennent aucun champ lié au genre, à l'âge ou à la nationalité.
- Les prompts interdisent explicitement leur utilisation.
- Chaque rapport contient une note d'équité.
- Le score est un outil d'aide à la décision : il ne remplace pas un recruteur humain.

## 3. Structure du projet

```
recruitment-ai/
├── app.py                 # Interface Streamlit
├── graph.py               # Workflow LangGraph
├── state.py               # Schémas Pydantic + état partagé
├── prompts.py             # Tous les prompts
├── llm.py                 # Fabrique de LLM (Ollama / Claude / OpenAI)
├── pdf_parser.py          # PDF -> texte
├── make_sample_data.py    # Génère un CV et une offre d'exemple
├── agents/
│   ├── cv_analyzer.py
│   ├── job_analyzer.py
│   ├── matcher.py
│   └── report_generator.py
├── rag/
│   ├── skills_taxonomy.py # 46 compétences
│   └── retriever.py       # ChromaDB + alias
├── data/                  # CV et offre d'exemple
├── screenshots/           # Captures d'écran
├── .streamlit/config.toml # Thème de l'interface
├── test_*.py              # Tests de chaque phase
└── requirements.txt
```

## 4. Étapes de réalisation

1. **Mise en place** : environnement virtuel, dépendances, fabrique de LLM (`llm.py`).
2. **Extraction** : parsing PDF, Agents 1 et 2 avec sorties structurées Pydantic.
3. **RAG** : taxonomie de compétences vectorisée dans ChromaDB.
4. **Agent 3** : matching (alias + RAG) et score pondéré.
5. **Agent 4** : rapport Markdown (faits calculés par Python, commentaire rédigé par le LLM).
6. **LangGraph** : assemblage, état partagé, gestion des erreurs par arêtes conditionnelles.
7. **Interface Streamlit** : progression en direct des agents, jauge, barres, chips colorés.
8. **Tests** et documentation.

Chaque agent a été testé seul avant l'assemblage : `test_agents.py`, `test_rag.py`, `test_matcher.py`, `test_report.py`, `test_graph.py`.

## 5. Installation et exécution

### Prérequis

- Python 3.10 ou plus
- [Ollama](https://ollama.com) installé (ou une clé API Claude/OpenAI)

### Installation

```bash
git clone https://github.com/nerimene347-png/recruitment-ai.git
cd recruitment-ai
python -m venv venv
venv\Scripts\activate        # Windows (Mac/Linux : source venv/bin/activate)
pip install -r requirements.txt
ollama pull llama3.1
```

### Configuration

Créer un fichier `.env` à la racine du projet :

```
LLM_PROVIDER=ollama
LLM_MODEL=llama3.1
```

### Exécution

```bash
python make_sample_data.py     # génère le CV et l'offre d'exemple
streamlit run app.py           # lance l'interface
```

Dans l'application : cliquer sur **Load sample CV + job offer** (barre latérale), puis sur **Analyze the match**. L'analyse prend 1 à 3 minutes sur CPU avec un modèle local.

Le workflow complet peut aussi être testé en ligne de commande :

```bash
python test_graph.py
```

> Au premier lancement du RAG, ChromaDB télécharge un petit modèle d'embedding (environ 80 Mo) : une connexion internet est nécessaire.

## 6. Démonstration

###  Vidéo de démonstration

 [Voir la vidéo de démonstration](https://drive.google.com/file/d/1UoCKbvOkiF1623w6OF-b7_FumB85B56-/view?usp=sharing)


## 7. Limites et améliorations possibles

- L'extraction par un modèle local (8B) peut varier légèrement d'un appel à l'autre, donc le score aussi.
- Les PDF scannés ne sont pas supportés (pas d'OCR) : un message d'erreur clair est affiché.
- Améliorations possibles : OCR, taxonomie de compétences plus large, comparaison de plusieurs CV, export PDF du rapport.# 💖 Système intelligent de recrutement (Projet 13)
