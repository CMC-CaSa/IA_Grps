<!-- Structure inspirée de https://github.com/othneildrew/Best-README-Template -->
<a id="readme-top"></a>

<div align="center">

[![Python][python-shield]][python-url]
[![scikit-learn][sklearn-shield]][sklearn-url]
[![NumPy][numpy-shield]][numpy-url]
[![pandas][pandas-shield]][pandas-url]
[![Issues][issues-shield]][issues-url]

<h1> Révise le Machine Learning en jouant</h1>

<p>
  <strong>20 missions · 15 badges · 13 cartes mémoire · 15 questions de quiz</strong>
  <br />
  Déplace les curseurs, gagne des XP et arrive à l'examen niveau <strong> Champion ML</strong>.
  <br /><br />
  <a href="#demarrer"><strong>Commencer à jouer »</strong></a>
  <br /><br />
  <a href="#defis">Défis éclair</a>
  &middot;
  <a href="#corrections">Corrections</a>
  &middot;
  <a href="https://github.com/CMC-CaSa/data_science_labs/issues/new">Signaler une erreur</a>
</p>

</div>

![La page du jeu : niveau, XP et badges](images/jeu.png)

<details>
  <summary><strong>Sommaire</strong></summary>
  <ol>
    <li><a href="#defis">Défis éclair</a></li>
    <li><a href="#a-propos">À propos</a></li>
    <li><a href="#demarrer">Démarrer en 2 minutes</a></li>
    <li><a href="#missions">Les missions</a></li>
    <li><a href="#niveaux">Niveaux</a></li>
    <li><a href="#plan">Plan de révision</a></li>
    <li><a href="#corrections">Énoncés et corrections</a></li>
    <li><a href="#code">Lancer le code Python</a></li>
    <li><a href="#pieges">Les pièges de l'examen</a></li>
    <li><a href="#contribuer">Contribuer</a></li>
    <li><a href="#remerciements">Remerciements</a></li>
  </ol>
</details>

<a id="defis"></a>
## Défis éclair

Réponds de tête, puis clique pour vérifier. Si tu hésites sur une question, tu sais par quelle mission commencer.

<details>
  <summary><strong>1.</strong> Sur 1 000 e-mails, 120 sont des spams. Un modèle répond toujours « pas spam ». Quelle est son accuracy ?</summary>
  <br />

  **88 %**, alors qu'il ne détecte aucun spam. Voilà pourquoi l'accuracy seule ne suffit pas. → *Mission 3*
</details>

<details>
  <summary><strong>2.</strong> Tu veux reconnaître 26 lettres en One-vs-One. Combien de classifieurs faut-il entraîner ?</summary>
  <br />

  **325**, un par paire de lettres : 26 × 25 / 2. En One-vs-Rest, 26 suffisent. → *Mission 9*
</details>

<details>
  <summary><strong>3.</strong> Un modèle a une MAE de 22 et une RMSE de 26,46. Pourquoi la RMSE est-elle plus grande ?</summary>
  <br />

  La RMSE met les erreurs **au carré** : une seule grosse erreur pèse très lourd. → *Mission 4*
</details>

<details>
  <summary><strong>4.</strong> La corrélation entre x et y est proche de 0. Sont-ils forcément sans lien ?</summary>
  <br />

  **Non.** La corrélation de Pearson ne voit que les liens linéaires. Une courbe en U peut donner r ≈ 0. → *Mission 6*
</details>

<p align="right">(<a href="#readme-top">retour en haut</a>)</p>

<a id="a-propos"></a>
## À propos

Ce pack rassemble tout pour préparer l'examen de Machine Learning :

- **un jeu de révision** où chaque notion devient une mission à manipuler ;
- **les énoncés** et leurs **corrections détaillées** en PDF ;
- **le code Python** des corrections, à lancer et à modifier.

Dans le labo ci-dessous, par exemple, tu changes les valeurs de la matrice de confusion et tu vois aussitôt l'effet sur la précision, le rappel et le F1.

![Labo interactif de la matrice de confusion](images/matrice_confusion.png)

<p align="right">(<a href="#readme-top">retour en haut</a>)</p>

<a id="demarrer"></a>
## Démarrer en 2 minutes

Pour jouer, un navigateur suffit : rien à installer.

1. **Récupère le dépôt** : sur [sa page d'accueil](https://github.com/CMC-CaSa/data_science_labs), clique sur **Code → Download ZIP** puis décompresse. Ou, avec Git :
   ```sh
   git clone https://github.com/CMC-CaSa/data_science_labs.git
   ```
2. **Ouvre le dossier** `IA_2025_2026/ML_Exam_Project`.
3. **Double-clique sur `index.html`**, puis choisis **Révision gamifiée (FR)**.

> [!NOTE]
> Sur GitHub, un fichier HTML s'affiche sous forme de code. Il faut le télécharger pour jouer.

Ta progression est enregistrée dans ton navigateur. Pour repartir de zéro, clique sur **Réinitialiser la partie**.

**Autres versions :** [française sans le jeu](04_Revision_Interactive/ML_Revision_Examen_Interactive_FR.html) · [anglaise](04_Revision_Interactive/ML_Exam_Interactive_Revision.html)

<p align="right">(<a href="#readme-top">retour en haut</a>)</p>

<a id="missions"></a>
## Les missions

| # | Notion | Dans le jeu, c'est… |
|:-:|---|---|
| 1 | Train / validation / test | L'entraînement, le match amical, puis la finale, jouée une seule fois |
| 2 | Familles de ML | Choisir la classe de ton personnage |
| 3 | Matrice de confusion | Le tableau de score : buts valides, fausses alertes, buts manqués |
| 4 | MAE et RMSE | Une pénalité honnête contre une pénalité qui s'emballe |
| 5 | Échantillonnage | Une loupe statistique qui s'affine avec N |
| 6 | Corrélation | La chasse aux motifs invisibles |
| 7 | Prétraitement | Préparer ton équipement |
| 8 | Seuil de décision | Le curseur entre attaque et défense |
| 9 | OvR et OvO | Un champion contre tous, ou un tournoi de duels |
| 10 | Validation croisée | 5 manches d'entraînement |
| 11 | Augmentation MNIST | Entraîner ton avatar dans 4 poses |
| 12 | Pipeline Titanic | La fabrique de survie |
| 13 | Cartes mémoire | Les défis de mémoire |
| 14 | Quiz | **Le combat final contre le boss** |
| 15 | Formules | Ton aide-mémoire |
| 16–20 | **Bonus** | Solveurs, polynômes, biais/variance, sigmoïde, softmax |

<p align="right">(<a href="#readme-top">retour en haut</a>)</p>

<a id="niveaux"></a>
## Niveaux

| Niveau | Titre | XP |
|:-:|---|--:|
| 1 | Débutant ML | 0 |
| 2 | Explorateur | 80 |
| 3 | Analyste | 150 |
| 4 | Stratège | 240 |
| 5 | Champion ML | 340 |

Tu débloques les badges en chemin. **Anti-paradoxe**, **Chasseur d'extrêmes**, **Tournoi 325** : à toi de trouver comment.

<p align="right">(<a href="#readme-top">retour en haut</a>)</p>

<a id="plan"></a>
## Plan de révision

**Session 1 : jouer (30 min)**
- [ ] Manipuler tous les labos
- [ ] Retourner les 13 cartes mémoire
- [ ] Terminer le quiz et noter les questions ratées

**Session 2 : refaire (30 min)**
- [ ] Refaire les exercices sur papier, **sans** regarder la correction
- [ ] Comparer avec les PDF et reprendre chaque calcul faux

**Session 3 : la veille de l'examen (20 min)**
- [ ] Rejouer le quiz et viser au moins 13/15
- [ ] Revoir les cartes ratées, l'aide-mémoire et [les pièges](#pieges)

<p align="right">(<a href="#readme-top">retour en haut</a>)</p>

<a id="corrections"></a>
## Énoncés et corrections

| Sujet | Énoncé | Correction | Code |
|---|:-:|:-:|:-:|
| Questions de cours et exercices | [PDF][enonces] | [PDF][corr-exercices] | [Python][py-exercices] |
| Devoir 1 : augmentation MNIST | [PDF][enonces] | [PDF][corr-devoirs] | [Python][py-mnist] |
| Devoir 2 : pipeline Titanic | [PDF][enonces] | [PDF][corr-devoirs] | [Python][py-titanic] |
| Bonus : apprentissage des modèles | [PDF][enonces-bonus] | [PDF][corr-bonus] | [Python][py-bonus] |

> [!TIP]
> Cherche d'abord par toi-même, au moins dix minutes. Une erreur que tu corriges se retient mieux qu'une solution que tu lis.

<p align="right">(<a href="#readme-top">retour en haut</a>)</p>

<a id="code"></a>
## Lancer le code Python

Il te faut Python 3.12 ou plus récent. Depuis le dossier `ML_Exam_Project` :

```sh
pip install numpy pandas scikit-learn
```

```sh
python 03_Code_Python/corr_exercices_ml.py
```

| Script | Ce qu'il fait | Internet |
|---|---|:-:|
| `corr_exercices_ml.py` | Les calculs des exercices | Non |
| `corr_apprentissage_modeles.py` | Les calculs du module bonus | Non |
| `corr_titanic_pipeline.py` | Prédit les survivants du Titanic | Oui |
| `corr_mnist_augmentation.py` | Entraîne un réseau avec et sans augmentation ; peut être long | Oui |

**Pour aller plus loin, modifie le code :**

- **Facile :** dans `corr_exercices_ml.py`, change une prédiction de l'exercice 1. Devine l'effet sur la MAE et la RMSE avant de lancer.
- **Moyen :** dans `corr_titanic_pipeline.py`, remplace la forêt aléatoire par une régression logistique. Le score baisse-t-il ?
- **Difficile :** dans `corr_mnist_augmentation.py`, ajoute les décalages en diagonale. Le gain vaut-il le temps de calcul ?

<p align="right">(<a href="#readme-top">retour en haut</a>)</p>

<a id="pieges"></a>
## ⚠️ Les pièges de l'examen

- **Fuite de données :** découpe train/test **avant** le prétraitement et l'augmentation.
- **Jeu de test :** il sert une seule fois, à la fin. Pour choisir un modèle, utilise la validation.
- **Signe des erreurs :** ici, erreur = prédit − réel. Écris ta convention sur la copie et garde-la.
- **Accuracy :** méfie-t'en quand les classes sont déséquilibrées. Donne aussi la précision et le rappel.

<p align="right">(<a href="#readme-top">retour en haut</a>)</p>

<a id="contribuer"></a>
## Contribuer

Tu as trouvé une erreur ou tu as une idée de question ? [Ouvre une issue](https://github.com/CMC-CaSa/data_science_labs/issues/new), ou propose ta correction :

1. Fais un fork du dépôt.
2. Crée une branche : `git checkout -b ma-correction`
3. Enregistre tes changements : `git commit -am "Corrige la question 3 du quiz"`
4. Envoie la branche : `git push origin ma-correction`
5. Ouvre une pull request.

<p align="right">(<a href="#readme-top">retour en haut</a>)</p>

<a id="remerciements"></a>
## Remerciements

- Aurélien Géron, *Hands-On Machine Learning* (O'Reilly) : les deux devoirs et plusieurs questions de cours correspondent à des exercices de ce livre, qui reste protégé par le droit d'auteur. L'auteur publie ses [notebooks](https://github.com/ageron/handson-ml3) sous licence Apache 2.0
- [Best-README-Template](https://github.com/othneildrew/Best-README-Template), pour la structure de cette page
- [Shields.io](https://shields.io), pour les badges
- [scikit-learn](https://scikit-learn.org/stable/user_guide.html), pour son guide, à lire après l'examen

<div align="center">

**Bonne chance pour l'examen ! **

(<a href="#readme-top">retour en haut</a>)

</div>

<!-- LIENS -->
[python-shield]: https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white
[python-url]: https://www.python.org/
[sklearn-shield]: https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white
[sklearn-url]: https://scikit-learn.org/
[numpy-shield]: https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white
[numpy-url]: https://numpy.org/
[pandas-shield]: https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white
[pandas-url]: https://pandas.pydata.org/
[issues-shield]: https://img.shields.io/github/issues/CMC-CaSa/data_science_labs.svg?style=for-the-badge
[issues-url]: https://github.com/CMC-CaSa/data_science_labs/issues
[enonces]: 01_Source_Documents/Exercices%20et%20Devoir.pdf
[enonces-bonus]: 05_Apprentissage_Modeles/Exercise_Apprentissage_Modeles.pdf
[corr-exercices]: 02_Corrections_PDF/Correction_Exercices_ML.pdf
[corr-devoirs]: 02_Corrections_PDF/Correction_Devoirs_ML.pdf
[corr-bonus]: 05_Apprentissage_Modeles/Correction_Apprentissage_Modeles.pdf
[py-exercices]: 03_Code_Python/corr_exercices_ml.py
[py-mnist]: 03_Code_Python/corr_mnist_augmentation.py
[py-titanic]: 03_Code_Python/corr_titanic_pipeline.py
[py-bonus]: 03_Code_Python/corr_apprentissage_modeles.py
