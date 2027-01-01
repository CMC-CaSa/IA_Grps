"""Correction — Devoir 2 : prédire la survie des passagers du Titanic.

Le pipeline apprend toutes les transformations (imputation, encodage,
standardisation) uniquement sur les données d'entraînement de chaque pli
de validation croisée : il n'y a donc pas de fuite de données.
"""

import tarfile
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

RANDOM_STATE = 42
BASE = Path(__file__).resolve().parent
DATA_DIR = BASE / "data"
ARCHIVE = DATA_DIR / "titanic.tgz"
TITANIC_DIR = DATA_DIR / "titanic"


def charger_donnees():
    """Télécharge (si besoin) puis charge train.csv et test.csv."""
    DATA_DIR.mkdir(exist_ok=True)
    if not (TITANIC_DIR / "train.csv").exists():
        if not ARCHIVE.exists():
            urllib.request.urlretrieve("https://homl.info/titanic.tgz", ARCHIVE)
        with tarfile.open(ARCHIVE) as archive:
            archive.extractall(DATA_DIR, filter="data")
    train = pd.read_csv(TITANIC_DIR / "train.csv")
    test = pd.read_csv(TITANIC_DIR / "test.csv")
    return train, test


def ajouter_features(df):
    """Crée des variables déterministes, calculées ligne par ligne."""
    X = df.copy()
    # Première lettre de la cabine = pont du navire ; 'U' si inconnue.
    X["Deck"] = X["Cabin"].fillna("U").astype(str).str[0]
    X["FamilySize"] = X["SibSp"] + X["Parch"] + 1
    X["IsAlone"] = (X["FamilySize"] == 1).astype(int)
    return X


def construire_modele():
    """Retourne un pipeline complet entraînement + prétraitement + modèle."""
    features_numeriques = ["Age", "Fare", "SibSp", "Parch", "FamilySize", "IsAlone"]
    features_categorielles = ["Sex", "Embarked", "Pclass", "Deck"]

    preprocesseur = ColumnTransformer(
        transformers=[
            (
                "num",
                Pipeline(
                    [
                        ("imputer", SimpleImputer(strategy="median")),
                        ("scaler", StandardScaler()),
                    ]
                ),
                features_numeriques,
            ),
            (
                "cat",
                Pipeline(
                    [
                        ("imputer", SimpleImputer(strategy="most_frequent")),
                        ("onehot", OneHotEncoder(handle_unknown="ignore")),
                    ]
                ),
                features_categorielles,
            ),
        ]
    )

    # Une forêt aléatoire est robuste, simple à régler et peu sensible
    # à la standardisation (conservée ici pour un pipeline homogène).
    modele = Pipeline(
        [
            ("prep", preprocesseur),
            (
                "rf",
                RandomForestClassifier(
                    n_estimators=300,
                    min_samples_leaf=2,
                    n_jobs=-1,
                    random_state=RANDOM_STATE,
                ),
            ),
        ]
    )
    return modele


def main():
    train, test = charger_donnees()
    train = ajouter_features(train)
    test = ajouter_features(test)

    y = train["Survived"]
    X = train.drop(columns=["Survived", "PassengerId", "Name", "Ticket", "Cabin"])
    X_test = test.drop(columns=["PassengerId", "Name", "Ticket", "Cabin"])

    modele = construire_modele()

    # Validation croisée stratifiée : le prétraitement est réappris sur
    # les seuls plis d'entraînement à chaque itération.
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)
    scores_cv = cross_val_score(modele, X, y, cv=cv, scoring="accuracy")
    print("Scores CV :", np.round(scores_cv, 4))
    print(f"Accuracy CV : {scores_cv.mean():.4f} ± {scores_cv.std():.4f}")

    # Entraînement final sur tout le jeu train, puis prédictions du test.
    modele.fit(X, y)
    print("Accuracy sur l'entraînement :", round(modele.score(X, y), 4))
    print("Dimensions après prétraitement :", modele.named_steps["prep"].transform(X.head()).shape)

    predictions = modele.predict(X_test)
    submission = pd.DataFrame(
        {"PassengerId": test["PassengerId"], "Survived": predictions}
    )
    submission.to_csv(DATA_DIR / "submission.csv", index=False)
    print("Fichier écrit : data/submission.csv")


if __name__ == "__main__":
    main()
