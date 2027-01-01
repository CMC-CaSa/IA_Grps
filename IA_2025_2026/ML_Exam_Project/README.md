# 🎮 Projet ML complet — Révision gamifiée pour l'examen

**Commencez par : `04_Revision_Interactive/Revision_Gamifiee_FR.html`** (ou ouvrez `index.html` dans ce dossier).

## 📁 Structure du dossier

```
ML_Exam_Project/
├── index.html                                      ← page d'accueil du pack (liens cliquables)
├── README.md                                       ← ce fichier
├── 01_Source_Documents/
│   └── Exercices et Devoir.pdf                     ← énoncés d'origine (théorie, exercices, devoirs)
├── 02_Corrections_PDF/
│   ├── Correction_Exercices_ML.pdf                 ← corrigé : théorie + exercices 1-6 + seuils + OvR/OvO (10 p.)
│   └── Correction_Devoirs_ML.pdf                   ← corrigé : MNIST + Titanic, code inclus (8 p.)
├── 03_Code_Python/
│   ├── corr_exercices_ml.py                        ← calculs des exercices (vérifiés par exécution)
│   ├── corr_mnist_augmentation.py                  ← décalage 1 pixel + augmentation (split avant augmentation)
│   ├── corr_titanic_pipeline.py                    ← pipeline Titanic complète (CV vérifiée : RF 82,94 %)
│   └── corr_apprentissage_modeles.py               ← solveurs, polynômes, sigmoïde, softmax (vérifié)
└── 04_Revision_Interactive/
    ├── Revision_Gamifiee_FR.html                   ← ⭐ VERSION GAMIFIÉE (XP, niveaux, badges, missions)
    ├── ML_Revision_Examen_Interactive_FR.html      ← version française classique (sans jeu)
    ├── ML_Exam_Interactive_Revision.html           ← English version
└── 05_Apprentissage_Modeles/
    ├── Exercise_Apprentissage_Modeles.pdf          ← énoncés des 5 exercices bonus (1 p.)
    ├── Correction_Apprentissage_Modeles.pdf        ← correction détaillée + code (4 p.)
    └── corr_apprentissage_modeles.py               ← script de vérification du module bonus
```

## 🎮 Comment marche la gamification

Chaque notion est présentée comme un mécanisme de jeu, et chaque labo devient une **mission** qui rapporte des **XP** :

| Notion | Analogie de jeu | Mission à accomplir |
|---|---|---|
| Carte Train/Val/Test | Entraînement → match amical → finale (une seule fois) | Explorer les sections |
| Familles de ML | Choisir la classe de son personnage | — |
| Matrice de confusion | Tableau de score (but valide, fausse alerte, but manqué) | Déplacer TP/FP/FN/TN + tester le classifieur toujours négatif |
| MAE vs RMSE | Pénalité honnête vs pénalité qui s'emballe | Afficher les erreurs au carré (outlier D4) |
| Échantillonnage | Loupe statistique (√N) | Déplacer N |
| Corrélation | Chasseur de motifs invisibles | Ouvrir la forme en U (r ≈ 0) |
| Prétraitement | Préparer son équipement | Manipuler le one-hot |
| Seuil de décision | Curseur attaque ↔ défense | Choisir C / un scénario de coût |
| OvR vs OvO | Formats de tournoi (champion vs duels) | Pousser le curseur à 26 classes (325 duels) |
| Validation croisée | 5 manches d'entraînement | Cliquer les 5 plis |
| MNIST | Entraîner son avatar dans 4 poses | Décaler dans les 4 directions |
| Titanic | Fabrique de survie | Explorer le pipeline |
| Solveurs (SVD vs gradient) | Choisir le moteur selon la taille | 3 cas à décider (O/X) |
| Polynômes | Compter les combinaisons de monômes | Monter n/d, activer le biais |
| Biais/variance | Lire les courbes d'apprentissage | Diagnostiquer A puis B |
| Sigmoïde | Franchir la frontière x = 4 | Déplacer x, presets 2/4/6 |
| Softmax | Podium des probabilités | Scores, entropie croisée, translation +10 |
| Cartes mémoire | Défis de mémoire | Retourner les 8 cartes |
| Quiz | Combat final contre le boss | Terminer le quiz (10 XP par bonne réponse) |

**Niveaux :** 🌱 Débutant ML → 🔭 Explorateur (80 XP) → 🧪 Analyste (150 XP) → 🎯 Stratège (240 XP) → 🏆 Champion ML (340 XP).
**Badges :** Premier pas, Anti-paradoxe, Chasseur d'extrêmes, Non-linéaire, Maître des seuils, Tournoi 325, Augmenteur MNIST, Validation croisée, Constructeur Titanic, Mémoire active/totale, Quiz terminé, Solveur choisi, Polynômes comptés, Softmax maîtrisé.

La progression est sauvegardée dans le navigateur (sauf en aperçu intégré sans stockage persistant, où elle reste en mémoire le temps de la session). Bouton « Réinitialiser la partie » en haut de la page pour recommencer.

## 🗓️ Parcours de révision conseillé

1. **Session 1 (~30 min)** — Jouer la version gamifiée en entier : tous les labos manipulés, toutes les cartes retournées, quiz jusqu'à 9-10/10. Objectif : niveau 🧪 Analyste ou plus.
2. **Session 2 (~30 min)** — Relire les deux PDF de correction dans l'ordre, en refaisant chaque calcul à la main (erreurs, IC 95 %, matrice, seuils, OvO).
3. **Session 3 (~20 min)** — Rejouer le quiz + les cartes manquées la veille de l'examen ; vérifier la checklist finale de la page de révision.

## ⚠️ Rappels d'honnêteté scientifique

- Les résultats Titanic (CV 80,20 % / 82,16 %, validation 81,56 %, 144 survivants prédits) ont été **revérifiés par exécution** du pipeline.
- La fonction de décalage MNIST a été **testée unitairement** (4 directions + bords) ; le réentraînement complet sur 300 000 images n'a pas été réexécuté dans l'environnement de préparation — les scores 96,89 % → 97,99 % sont ceux de votre exécution.
- Convention à écrire dans la copie : **erreur signée = prédit − réel** (et restez cohérent) ; découpage **avant** prétraitement/augmentation (anti-fuite).
