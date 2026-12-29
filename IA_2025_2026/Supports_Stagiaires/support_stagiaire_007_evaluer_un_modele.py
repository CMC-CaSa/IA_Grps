"""Support stagiaire 007 : évaluer un modèle au-delà de l'accuracy

Objectif  : choisir la bonne mesure, et la relier à l'argent ou au risque.
Prérequis : support 006.
Lancer    : python support_stagiaire_007_evaluer_un_modele.py   (aucune installation)

POURQUOI
--------
La majorité des projets de l'organisation qui mesurent l'accuracy ne mesurent rien
d'autre. Avec 5 fraudes sur 100 paiements, un programme qui répond toujours « pas de
fraude » a 95 % d'accuracy, et ne sert à rien.

ARCHITECTURE : la matrice de confusion
--------------------------------------

                          le modèle dit OUI      le modèle dit NON
                        +----------------------+---------------------+
    en vrai : OUI       |  vrai positif  (VP)  |  faux négatif (FN)  | --> RAPPEL = VP / (VP + FN)
                        |  fraude attrapée     |  fraude ratée       |     « combien en a-t-on trouvé ? »
                        +----------------------+---------------------+
    en vrai : NON       |  faux positif  (FP)  |  vrai négatif (VN)  |
                        |  client gêné         |  tout va bien       |
                        +----------------------+---------------------+
                              |
                              v
             PRÉCISION = VP / (VP + FP)   « quand il alerte, a-t-il raison ? »
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Matrice:
    vp: int
    fp: int
    fn: int
    vn: int

    @property
    def accuracy(self) -> float:
        return (self.vp + self.vn) / (self.vp + self.fp + self.fn + self.vn)

    @property
    def precision(self) -> float:
        return self.vp / (self.vp + self.fp) if self.vp + self.fp else 0.0

    @property
    def rappel(self) -> float:
        return self.vp / (self.vp + self.fn) if self.vp + self.fn else 0.0

    @property
    def f1(self) -> float:
        """Moyenne harmonique : elle reste basse si une des deux mesures est basse."""
        somme = self.precision + self.rappel
        return 2 * self.precision * self.rappel / somme if somme else 0.0


def confusion(verites: list[int], predictions: list[int]) -> Matrice:
    paires = list(zip(verites, predictions))
    return Matrice(
        vp=paires.count((1, 1)), fp=paires.count((0, 1)), fn=paires.count((1, 0)), vn=paires.count((0, 0))
    )


def cout(matrice: Matrice, cout_fraude: float, cout_verification: float) -> float:
    """Le métier donne les coûts : une fraude ratée coûte bien plus qu'une vérification."""
    return matrice.fn * cout_fraude + (matrice.fp + matrice.vp) * cout_verification


def meilleur_seuil(verites: list[int], probabilites: list[float], cout_fraude: float, cout_verif: float) -> float:
    """Le seuil de 0,5 n'est pas une loi : on prend celui qui coûte le moins cher."""
    def cout_du_seuil(seuil: float) -> float:
        return cout(confusion(verites, [int(p >= seuil) for p in probabilites]), cout_fraude, cout_verif)

    return min((i / 20 for i in range(1, 20)), key=cout_du_seuil)


# ── EXERCICE ────────────────────────────────────────────────────────────────
def taux_de_depart(clients: list[dict]) -> float:
    """À TOI : le taux de départ (churn), entre 0 et 100.

    Piège réel : un tableau de bord affichait toujours 100 %, car il comptait aussi comme
    partis les clients encore actifs. Divise par TOUS les clients. Liste vide : 0.0.
    Un client : {"nom": "A", "parti": True}
    """
    raise NotImplementedError


def verifier_exercice() -> None:
    clients = [{"nom": "A", "parti": True}] + [{"nom": n, "parti": False} for n in "BCD"]
    try:
        assert taux_de_depart(clients) == 25, "1 parti sur 4 clients donne 25"
        assert taux_de_depart([]) == 0.0, "aucun client : 0.0"
        print("Exercice : réussi !")
    except NotImplementedError:
        print("Exercice : à faire. Complète taux_de_depart().")
    except (AssertionError, ZeroDivisionError) as erreur:
        print(f"Exercice : pas encore. {erreur}")


def main() -> None:
    verites = [1] * 5 + [0] * 95  # 5 fraudes sur 100 paiements
    # Le modèle donne une probabilité : élevée pour 3 fraudes, moyenne pour les 2 autres.
    probabilites = [0.9, 0.8, 0.7, 0.35, 0.3] + [0.6] * 2 + [0.32] * 6 + [0.05] * 87

    print(f"{'':<24}{'accuracy':>9}{'précision':>11}{'rappel':>8}{'F1':>7}{'coût':>11}")
    seuil = meilleur_seuil(verites, probabilites, cout_fraude=5000, cout_verif=50)
    for nom, predictions in [
        ("Toujours « non »", [0] * 100),
        ("Modèle, seuil 0,50", [int(p >= 0.5) for p in probabilites]),
        (f"Modèle, seuil {seuil:.2f}".replace(".", ","), [int(p >= seuil) for p in probabilites]),
    ]:
        m = confusion(verites, predictions)
        print(f"{nom:<24}{m.accuracy:>9.0%}{m.precision:>11.0%}{m.rappel:>8.0%}{m.f1:>7.2f}{cout(m, 5000, 50):>8.0f} DH")

    print("\nLe dernier choix a l'accuracy la plus basse, et c'est pourtant le moins cher.")
    assert confusion(verites, [0] * 100).accuracy == 0.95
    assert confusion(verites, [int(p >= seuil) for p in probabilites]).rappel == 1
    print()
    verifier_exercice()


if __name__ == "__main__":
    main()

# À RETENIR
#   1. Compare toujours ton modèle à une règle simple (« toujours non », la moyenne).
#   2. Rater un malade ou une fraude coûte cher : regarde le rappel. Déranger trop de
#      clients coûte cher : regarde la précision.
#   3. Choisis le seuil sur des données de VALIDATION, jamais sur le test final.
# EN ENTRETIEN : « 95 % d'accuracy, est-ce un bon modèle ? » (cela dépend du taux de base)
