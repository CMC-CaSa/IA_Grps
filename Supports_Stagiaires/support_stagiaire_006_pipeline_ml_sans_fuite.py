"""Support stagiaire 006 : un pipeline de machine learning sans fuite de données

Objectif  : obtenir un score honnête, qui tiendra en production.
Prérequis : support 005, bases de scikit-learn.
Installer : pip install numpy scikit-learn
Lancer    : python support_stagiaire_006_pipeline_ml_sans_fuite.py

POURQUOI
--------
Un projet de l'organisation annonçait 100 % d'accuracy. En réalité, il n'y avait que
45 textes différents sur 3000 : le modèle retrouvait au test des phrases déjà vues à
l'entraînement. C'est une FUITE : le test contient des informations de l'entraînement.

ARCHITECTURE
------------

    FAUX                                      JUSTE
    ----                                      -----
    données                                   données
       |                                         |
    préparation (voit TOUT)                   enlever les doublons
       |                                         |
    découpage                                 découpage ---------> test (enfermé à clé)
     /     \\                                     |                       |
    train  test (déjà vu !)                   Pipeline.fit(train)        |
                                              [ préparation -> modèle ]  |
                                                 |                       |
                                                 +--> Pipeline.score(test), UNE fois

Les deux expériences utilisent des étiquettes tirées AU HASARD. Il n'y a rien à
apprendre : un score honnête doit donc être proche de 50 %.
"""

from __future__ import annotations

import numpy as np
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

GRAINE = 0  # même graine = même résultat, sur tous les ordinateurs


def score_knn(X: np.ndarray, y: np.ndarray) -> float:
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=GRAINE)
    return KNeighborsClassifier(n_neighbors=1).fit(X_train, y_train).score(X_test, y_test)


def fuite_par_doublons() -> tuple[float, float]:
    """300 exemples différents, copiés 10 fois. Renvoie (score avec doublons, score sans)."""
    hasard = np.random.default_rng(GRAINE)
    X, y = hasard.normal(size=(300, 5)), hasard.integers(0, 2, 300)
    X_copies, y_copies = np.repeat(X, 10, axis=0), np.repeat(y, 10)
    _, positions = np.unique(X_copies, axis=0, return_index=True)  # une seule copie de chaque
    return score_knn(X_copies, y_copies), score_knn(X_copies[positions], y_copies[positions])


def fuite_par_preparation() -> tuple[float, float]:
    """100 exemples, 5000 colonnes de bruit. Renvoie (score avec fuite, score avec Pipeline)."""
    hasard = np.random.default_rng(GRAINE)
    X, y = hasard.normal(size=(100, 5000)), np.tile([0, 1], 50)

    # FAUX : on choisit les 20 « meilleures » colonnes en regardant aussi les données de test
    X_choisi = SelectKBest(f_classif, k=20).fit_transform(X, y)
    faux = cross_val_score(LogisticRegression(), X_choisi, y, cv=5).mean()

    # JUSTE : le choix est DANS le pipeline, donc refait sur le train seul à chaque découpage
    pipeline = make_pipeline(SelectKBest(f_classif, k=20), StandardScaler(), LogisticRegression())
    juste = cross_val_score(pipeline, X, y, cv=5).mean()
    return faux, juste


# ── EXERCICE ────────────────────────────────────────────────────────────────
def textes_en_commun(train: list[str], test: list[str]) -> set[str]:
    """À TOI : renvoie les textes présents dans les deux listes.

    « Bonjour » et «  bonjour » comptent comme le même texte (majuscules, espaces autour).
    Renvoie-les en minuscules et sans espaces autour. À lancer avant chaque entraînement !
    """
    raise NotImplementedError


def verifier_exercice() -> None:
    try:
        assert textes_en_commun(["Super", "nul"], [" super", "moyen"]) == {"super"}, "« super » est dans les deux"
        assert textes_en_commun(["a"], ["b"]) == set(), "aucun texte commun : ensemble vide"
        print("Exercice : réussi !")
    except NotImplementedError:
        print("Exercice : à faire. Complète textes_en_commun().")
    except AssertionError as erreur:
        print(f"Exercice : pas encore. {erreur}")


def main() -> None:
    print("Étiquettes au hasard : un score honnête est proche de 50 %.\n")

    avec, sans = fuite_par_doublons()
    print(f"Doublons entre train et test : {avec:.0%}   |  sans doublons : {sans:.0%}")
    assert avec > 0.95 and sans < 0.65

    faux, juste = fuite_par_preparation()
    print(f"Préparation avant découpage  : {faux:.0%}   |  dans un Pipeline : {juste:.0%}")
    assert faux > 0.75 and juste < 0.65
    print()
    verifier_exercice()


if __name__ == "__main__":
    main()

# À RETENIR
#   1. Un score trop beau est d'abord un bug à chercher.
#   2. On découpe AVANT toute préparation qui apprend quelque chose (fit).
#   3. Données par client ou dans le temps : même client d'un seul côté, et test après le train.
# EN ENTRETIEN : « Ton modèle a 99 % en test et 60 % en production. Pourquoi ? »
