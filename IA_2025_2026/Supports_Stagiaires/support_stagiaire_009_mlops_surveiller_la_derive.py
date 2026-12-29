"""Support stagiaire 009 : MLOps, surveiller un modèle en production

Objectif  : voir qu'un modèle vieillit avant que les clients ne le voient.
Prérequis : support 008.
Installer : pip install numpy
Lancer    : python support_stagiaire_009_mlops_surveiller_la_derive.py

POURQUOI
--------
Un modèle n'a pas de panne visible : il continue de répondre, mais de plus en plus mal.
Les prix montent, les clients changent, un capteur se dérègle. C'est la DÉRIVE.
Les vraies réponses arrivent souvent des semaines plus tard ; on surveille donc
d'abord les données qui ENTRENT dans le modèle.

ARCHITECTURE
------------

    entraînement --> répartition de RÉFÉRENCE --+
                                                |--> [ PSI ] --> vert    : rien à faire
    production ----> répartition de LA SEMAINE -+                orange  : regarder
         |                                                       rouge   : alerter, réentraîner ?
         +--> à surveiller aussi : volume, valeurs manquantes, temps de réponse, erreurs

Le PSI (indice de stabilité) compare deux répartitions, tranche par tranche :

    PSI = somme de (part_actuelle - part_référence) x ln(part_actuelle / part_référence)

    Repères courants : moins de 0,10 stable | 0,10 à 0,25 à surveiller | plus de 0,25 forte dérive
"""

from __future__ import annotations

import numpy as np


def parts_par_tranche(valeurs: np.ndarray, bornes: np.ndarray) -> np.ndarray:
    """Part des valeurs dans chaque tranche. Les tranches des bords vont jusqu'à l'infini."""
    tranches = np.searchsorted(bornes, valeurs, side="right")
    parts = np.bincount(tranches, minlength=len(bornes) + 1) / len(valeurs)
    return np.clip(parts, 1e-4, None)  # évite ln(0) quand une tranche est vide


def psi(reference: np.ndarray, actuel: np.ndarray, tranches: int = 10) -> float:
    # Les bornes viennent de la RÉFÉRENCE : chaque tranche y contient environ 10 % des valeurs.
    bornes = np.quantile(reference, np.linspace(0, 1, tranches + 1)[1:-1])
    avant, maintenant = parts_par_tranche(reference, bornes), parts_par_tranche(actuel, bornes)
    return float(np.sum((maintenant - avant) * np.log(maintenant / avant)))


def etat(valeur: float) -> str:
    if valeur < 0.10:
        return "vert"
    return "orange" if valeur < 0.25 else "rouge"


# ── EXERCICE ────────────────────────────────────────────────────────────────
def alerte_manquants(taux_reference: float, taux_semaine: float) -> bool:
    """À TOI : True si le taux de valeurs manquantes de la semaine doit alerter.

    Règle de l'équipe : alerter s'il dépasse 5 % ET s'il a au moins doublé par rapport
    à la référence. Les taux sont entre 0 et 1.
    """
    raise NotImplementedError


def verifier_exercice() -> None:
    try:
        assert alerte_manquants(0.02, 0.10) is True, "de 2 % à 10 % : il faut alerter"
        assert alerte_manquants(0.01, 0.03) is False, "3 % reste sous la limite de 5 %"
        assert alerte_manquants(0.08, 0.09) is False, "8 % à 9 % : ce n'est pas un doublement"
        assert alerte_manquants(0.0, 0.2) is True, "de 0 % à 20 % : il faut alerter"
        print("Exercice : réussi !")
    except NotImplementedError:
        print("Exercice : à faire. Complète alerte_manquants().")
    except (AssertionError, ZeroDivisionError) as erreur:
        print(f"Exercice : pas encore. {erreur}")


def main() -> None:
    hasard = np.random.default_rng(0)
    # Exemple : revenu mensuel (DH) des clients d'un modèle de crédit.
    reference = hasard.normal(8000, 2000, 20000)
    semaines = {
        "semaine 1 (rien ne change)": hasard.normal(8000, 2000, 5000),
        "semaine 8 (petite hausse)": hasard.normal(8800, 2000, 5000),
        "semaine 20 (nouveaux clients)": hasard.normal(10500, 2600, 5000),
    }
    etats = []
    for nom, valeurs in semaines.items():
        indice = psi(reference, valeurs)
        etats.append(etat(indice))
        print(f"  {nom:<32} moyenne {valeurs.mean():>6.0f} DH   PSI {indice:.3f}   {etat(indice)}")
    assert etats == ["vert", "orange", "rouge"]

    print("\nRouge ne veut pas dire « réentraîner sans réfléchir ». D'abord comprendre : vrai")
    print("changement des clients, ou erreur en amont (une unité modifiée, un capteur en panne) ?\n")
    verifier_exercice()


if __name__ == "__main__":
    main()

# À RETENIR
#   1. Mettre un modèle en production est le début du travail, pas la fin.
#   2. Surveille les données d'entrée, puis la vraie performance dès que les réponses arrivent.
#   3. Une alerte doit dire QUI fait QUOI. Trop d'alertes, et plus personne ne les lit.
# EN ENTRETIEN : « Comment sais-tu que ton modèle est encore bon six mois après ? »
