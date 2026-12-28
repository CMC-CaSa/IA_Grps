# Supports stagiaires

Des fichiers Python courts, pour passer du code de cours au code attendu en entreprise.
Chaque fichier explique une notion avec un schéma, un exemple qui tourne, un exercice qui se
vérifie tout seul et une question d'entretien. Une carte PDF d'une page résume chaque notion.

## Comment travailler

1. Lis la carte PDF : une page avec le schéma, l'exemple et le vocabulaire.
2. Lance le fichier Python du même nom et compare le résultat avec le code.
3. Complète la fonction marquée **À TOI**, puis relance : le fichier te dit si c'est réussi.
4. Réponds à voix haute à la question d'entretien.

Depuis ce dossier :

```bash
pip install numpy pandas scikit-learn
python support_stagiaire_005_nettoyer_des_donnees.py
```

Python 3.9 ou plus récent. Aucun compte ni clé d'API.

## Le parcours complet

Les 20 supports sont répartis dans les dépôts de l'organisation. Suis les numéros.

| N° | Thème | Notion | Où |
|---|---|---|---|
| 001 | Bases pro | Fonctions, types, chemins, `main()` | [mathematics_for_data_science](https://github.com/CMC-CaSa/mathematics_for_data_science) |
| 002 | Bases pro | Exceptions, nouvelles tentatives, logs | [mathematics_for_data_science](https://github.com/CMC-CaSa/mathematics_for_data_science) |
| 003 | Bases pro | Tests, pytest, TDD | [mathematics_for_data_science](https://github.com/CMC-CaSa/mathematics_for_data_science) |
| 004 | Bases pro | Git, secrets, données personnelles | [mathematics_for_data_science](https://github.com/CMC-CaSa/mathematics_for_data_science) |
| 005 | Data et ML | Nettoyer avec pandas | [Carte PDF](support_stagiaire_005_nettoyer_des_donnees.pdf) et [exercice Python](support_stagiaire_005_nettoyer_des_donnees.py) |
| 006 | Data et ML | Pipeline, fuite de données | [Carte PDF](support_stagiaire_006_pipeline_ml_sans_fuite.pdf) et [exercice Python](support_stagiaire_006_pipeline_ml_sans_fuite.py) |
| 007 | Data et ML | Précision, rappel, seuil, coût | [Carte PDF](support_stagiaire_007_evaluer_un_modele.pdf) et [exercice Python](support_stagiaire_007_evaluer_un_modele.py) |
| 008 | MLOps | Registre de modèles, mise en production, retour arrière | [Carte PDF](support_stagiaire_008_mlops_cycle_de_vie.pdf) et [exercice Python](support_stagiaire_008_mlops_cycle_de_vie.py) |
| 009 | MLOps | Surveillance, dérive (PSI) | [Carte PDF](support_stagiaire_009_mlops_surveiller_la_derive.pdf) et [exercice Python](support_stagiaire_009_mlops_surveiller_la_derive.py) |
| 010 | NLP | Tokens, négation, mots entiers | [nlp_applications](https://github.com/CMC-CaSa/nlp_applications) |
| 011 | NLP | RAG sans bibliothèque | [nlp_applications](https://github.com/CMC-CaSa/nlp_applications) |
| 012 | NLP | API sécurisée, codes HTTP | [nlp_applications](https://github.com/CMC-CaSa/nlp_applications) |
| 013 | LLM | LoRA expliqué avec une matrice | [llm_engineering_projects](https://github.com/CMC-CaSa/llm_engineering_projects) |
| 014 | LLM | Comparer deux modèles équitablement | [llm_engineering_projects](https://github.com/CMC-CaSa/llm_engineering_projects) |
| 015 | LLMOps | Prompts versionnés, budget, cache, contrôles | [llm_engineering_projects](https://github.com/CMC-CaSa/llm_engineering_projects) |
| 016 | Big Data | MapReduce, shuffle, data skew | [big_data_engineering](https://github.com/CMC-CaSa/big_data_engineering) |
| 017 | Big Data | Kafka, offsets, idempotence | [big_data_engineering](https://github.com/CMC-CaSa/big_data_engineering) |
| 018 | Big Data | ETL relançable, bronze / argent / or | [big_data_engineering](https://github.com/CMC-CaSa/big_data_engineering) |
| 019 | Industrie | Maintenance prédictive : capteurs, coût des pannes | [big_data_engineering](https://github.com/CMC-CaSa/big_data_engineering) |
| 020 | Industrie | Tri des réclamations clients : NLP et humain | [nlp_applications](https://github.com/CMC-CaSa/nlp_applications) |

Les exemples sont volontairement petits, et les données sont inventées ou simulées. Ils servent à
comprendre le principe, pas à remplacer les outils cités (Spark, Kafka, MLflow, FastAPI).
