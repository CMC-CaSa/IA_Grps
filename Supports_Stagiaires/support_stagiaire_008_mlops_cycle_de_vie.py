"""Support stagiaire 008 : MLOps, le cycle de vie d'un modèle

Objectif  : savoir quel modèle tourne, d'où il vient, et revenir en arrière en une minute.
Prérequis : supports 003, 006 et 007.
Installer : pip install numpy scikit-learn
Lancer    : python support_stagiaire_008_mlops_cycle_de_vie.py

POURQUOI
--------
« modele_final_v2_vraiment_final.pkl » : avec quelles données ? quel score ? quel code ?
Dans l'organisation, une API a même répondu au hasard, car les poids de son modèle
manquaient et rien ne l'avait vérifié. Le MLOps répond à ces questions.

ARCHITECTURE : la boucle MLOps
------------------------------

      données         entraînement        contrôle            registre           production
    (empreinte) ---> (params, code) ---> (assez bon ?) ---> v1, v2, v3 ... ---> 1 version active
         ^                                    |                   ^                    |
         |                                    v non               |                    |
         |                                 refusé         retour arrière si problème <-+
         |                                                                             |
         +------------- surveillance : les données ont-elles changé ? (support 009) <--+

    Ici, le registre est un dossier. En entreprise : MLflow, DVC, Azure ML, SageMaker...
    Les noms changent, les questions restent les mêmes.
"""

from __future__ import annotations

import hashlib
import json
import pickle
import tempfile
from pathlib import Path

import numpy as np
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score
from sklearn.model_selection import train_test_split


def empreinte(*tableaux: np.ndarray) -> str:
    """Identifiant court des données : une seule valeur modifiée, et il change."""
    calcul = hashlib.sha256()
    for tableau in tableaux:
        calcul.update(tableau.tobytes())
    return calcul.hexdigest()[:12]


class Registre:
    """Garde chaque version d'un modèle avec sa fiche, et sait laquelle est en production."""

    def __init__(self, dossier: Path) -> None:
        self.dossier = dossier

    def enregistrer(self, modele: object, fiche: dict) -> int:
        version = len(list(self.dossier.glob("v*"))) + 1
        cible = self.dossier / f"v{version}"
        cible.mkdir()
        (cible / "modele.pkl").write_bytes(pickle.dumps(modele))
        (cible / "fiche.json").write_text(json.dumps(fiche, indent=2, ensure_ascii=False), encoding="utf-8")
        return version

    def fiche(self, version: int) -> dict:
        return json.loads((self.dossier / f"v{version}" / "fiche.json").read_text(encoding="utf-8"))

    def activer(self, version: int) -> None:
        """Mettre en production ou revenir en arrière : c'est la même opération."""
        self.fiche(version)  # échoue tout de suite si la version n'existe pas
        (self.dossier / "production.txt").write_text(str(version), encoding="utf-8")

    def version_active(self) -> int | None:
        chemin = self.dossier / "production.txt"
        return int(chemin.read_text(encoding="utf-8")) if chemin.exists() else None

    def charger_actif(self) -> object:
        version = self.version_active()
        if version is None:  # on refuse de répondre, plutôt que de répondre au hasard
            raise RuntimeError("Aucun modèle en production")
        # Attention : pickle peut exécuter du code. N'ouvre que les fichiers de TON registre.
        return pickle.loads((self.dossier / f"v{version}" / "modele.pkl").read_bytes())


def entrainer(X: np.ndarray, y: np.ndarray, regularisation: float) -> tuple[object, dict]:
    """Renvoie le modèle ET tout ce qu'il faut pour le refaire à l'identique."""
    X_train, X_valid, y_train, y_valid = train_test_split(X, y, test_size=0.3, random_state=0, stratify=y)
    modele = LogisticRegression(C=regularisation, max_iter=1000).fit(X_train, y_train)
    fiche = {
        "donnees": empreinte(X, y),
        "parametres": {"C": regularisation, "graine": 0},
        "f1": round(float(f1_score(y_valid, modele.predict(X_valid))), 3),
    }
    return modele, fiche


def peut_passer_en_production(nouvelle: dict, actuelle: dict | None, minimum: float = 0.70) -> bool:
    """Contrôle automatique : assez bon, et pas moins bon que le modèle actuel."""
    if nouvelle["f1"] < minimum:
        return False
    # On ne compare que des scores obtenus sur les mêmes données.
    return actuelle is None or (
        nouvelle["donnees"] == actuelle["donnees"] and nouvelle["f1"] >= actuelle["f1"]
    )


# ── EXERCICE ────────────────────────────────────────────────────────────────
def meilleure_version(fiches: dict[int, dict]) -> int | None:
    """À TOI : renvoie le numéro de la version avec le plus grand « f1 ».

    À égalité, la plus ancienne gagne (elle a déjà fait ses preuves). Aucune fiche : None.
    """
    raise NotImplementedError


def verifier_exercice() -> None:
    try:
        assert meilleure_version({1: {"f1": 0.7}, 2: {"f1": 0.9}, 3: {"f1": 0.8}}) == 2, "v2 a le meilleur f1"
        assert meilleure_version({2: {"f1": 0.9}, 1: {"f1": 0.9}}) == 1, "à égalité, la plus ancienne"
        assert meilleure_version({}) is None, "aucune fiche : None"
        print("Exercice : réussi !")
    except NotImplementedError:
        print("Exercice : à faire. Complète meilleure_version().")
    except AssertionError as erreur:
        print(f"Exercice : pas encore. {erreur}")


def main() -> None:
    X, y = make_classification(n_samples=600, n_features=10, flip_y=0.1, random_state=1)
    with tempfile.TemporaryDirectory() as dossier:
        registre = Registre(Path(dossier))
        for regularisation in (1.0, 0.00001):  # le deuxième réglage est volontairement mauvais
            modele, fiche = entrainer(X, y, regularisation)
            version = registre.enregistrer(modele, fiche)
            active = registre.version_active()
            accepte = peut_passer_en_production(fiche, registre.fiche(active) if active else None)
            if accepte:
                registre.activer(version)
            print(f"v{version} : F1 = {fiche['f1']:.3f}, données {fiche['donnees']} : "
                  f"{'mise en production' if accepte else 'refusée'}")

        print(f"\nEn production : v{registre.version_active()}. Fiche : {registre.fiche(registre.version_active())}")
        assert registre.version_active() == 1
        assert registre.charger_actif().predict(X[:1]).shape == (1,)
    print()
    verifier_exercice()


if __name__ == "__main__":
    main()

# À RETENIR
#   1. Modèle = code + données + paramètres. Il faut garder la trace des trois.
#   2. Un contrôle automatique décide de la mise en production, pas l'enthousiasme.
#   3. Prévois le retour en arrière AVANT la mise en production.
# EN ENTRETIEN : « Un client conteste une décision du modèle d'il y a 3 mois. Que montres-tu ? »
