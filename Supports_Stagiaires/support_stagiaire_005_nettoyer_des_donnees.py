"""Support stagiaire 005 : nettoyer des données avec pandas

Objectif  : passer d'un fichier sale à une table fiable, sans perdre de lignes en silence.
Prérequis : supports 001 et 002, bases de pandas.
Installer : pip install pandas
Lancer    : python support_stagiaire_005_nettoyer_des_donnees.py

POURQUOI
--------
En entreprise, une grande partie d'un projet data consiste à préparer les données.
Un modèle entraîné sur des données fausses donne des réponses fausses, avec assurance.

ARCHITECTURE : quatre étapes, et un compte des lignes à chacune
---------------------------------------------------------------

    données brutes --> [ 1 REGARDER ] --> [ 2 CORRIGER ] --> [ 3 DÉDOUBLONNER ] --> [ 4 VALIDER ]
    (jamais            types, manquants,   textes, nombres,   sur la clé métier      règles qui
     modifiées)        valeurs bizarres    dates                                     arrêtent tout
"""

from __future__ import annotations

import pandas as pd

BRUT = pd.DataFrame(
    {
        "client": ["C1", "C2", "C2", "C3", "C4", "C5"],
        "ville": [" casablanca", "Rabat ", "rabat", "CASABLANCA", None, "Fes"],
        "achat": ["1 200,50", "300", "300", "N/A", "80", "-5"],
        "date": ["03/01/2026", "15/01/2026", "15/01/2026", "20/01/2026", "31/02/2026", "02/02/2026"],
    }
)


def regarder(df: pd.DataFrame) -> pd.DataFrame:
    """Étape 1 : un résumé par colonne. Toujours AVANT de corriger."""
    return pd.DataFrame(
        {"type": df.dtypes.astype(str), "manquants": df.isna().sum(), "valeurs_uniques": df.nunique()}
    )


def corriger(df: pd.DataFrame) -> pd.DataFrame:
    """Étape 2 : met chaque colonne au bon format. Ce qui est illisible devient manquant."""
    propre = df.copy()  # on ne modifie jamais les données d'origine
    propre["ville"] = propre["ville"].str.strip().str.title().replace({"Fes": "Fès"})
    montant = propre["achat"].str.replace(" ", "", regex=False).str.replace(",", ".", regex=False)
    propre["achat"] = pd.to_numeric(montant, errors="coerce")  # « N/A » devient NaN
    # Le format est écrit : sinon 03/01 peut être lu 1er mars au lieu du 3 janvier.
    propre["date"] = pd.to_datetime(propre["date"], format="%d/%m/%Y", errors="coerce")
    return propre


def dedoublonner(df: pd.DataFrame) -> pd.DataFrame:
    """Étape 3 : APRÈS la correction, car « Rabat » et « rabat » n'étaient pas identiques avant."""
    return df.drop_duplicates(subset=["client", "date", "achat"])


def separer_valides(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Étape 4 : les lignes qui respectent les règles, et les autres (à renvoyer au métier)."""
    valide = df["achat"].gt(0) & df["date"].notna()
    return df[valide], df[~valide]


# ── EXERCICE ────────────────────────────────────────────────────────────────
def normaliser_telephone(numero: str) -> str | None:
    """À TOI : renvoie un numéro marocain au format « 0612345678 ».

    Accepte « 06 12 34 56 78 », « 06-12-34-56-78 » et « +212 612345678 ».
    Renvoie None si le résultat n'a pas 10 chiffres ou ne commence pas par 0.
    """
    raise NotImplementedError


def verifier_exercice() -> None:
    try:
        for numero in ("06 12 34 56 78", "06-12-34-56-78", "+212 612345678"):
            assert normaliser_telephone(numero) == "0612345678", f"« {numero} » est mal converti"
        assert normaliser_telephone("12") is None, "« 12 » n'est pas un numéro"
        print("Exercice : réussi !")
    except NotImplementedError:
        print("Exercice : à faire. Complète normaliser_telephone().")
    except AssertionError as erreur:
        print(f"Exercice : pas encore. {erreur}")


def main() -> None:
    print("1) REGARDER\n", regarder(BRUT), sep="")
    corrige = corriger(BRUT)
    unique = dedoublonner(corrige)
    valides, rejets = separer_valides(unique)

    print("\nLignes : brut", len(BRUT), "| sans doublon", len(unique), "| valides", len(valides), "| rejetées", len(rejets))
    assert len(valides) + len(rejets) == len(unique)  # aucune ligne n'a disparu sans explication
    assert len(valides) == 2

    print("\nTable propre :\n", valides.to_string(index=False), sep="")
    print("\nÀ vérifier avec le métier :\n", rejets.to_string(index=False), sep="")
    print()
    verifier_exercice()


if __name__ == "__main__":
    main()

# À RETENIR
#   1. Garde les données brutes intactes : le nettoyage doit pouvoir être relancé.
#   2. Ne remplace pas un manquant par 0 ou par la moyenne sans te demander pourquoi il manque.
#   3. Compte les lignes avant et après chaque étape.
# EN ENTRETIEN : « 10 % des montants sont vides : que fais-tu ? » (d'abord, demander pourquoi)
