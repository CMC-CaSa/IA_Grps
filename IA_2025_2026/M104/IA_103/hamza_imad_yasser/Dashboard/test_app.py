"""Vérifie les chiffres affichés par le dashboard, calculés ici directement depuis data.csv.

Lancer depuis ce dossier : python -m pytest test_app.py
"""

from pathlib import Path

import pandas as pd
import pytest
from streamlit.testing.v1 import AppTest

DOSSIER = Path(__file__).parent


@pytest.fixture
def app(monkeypatch):
    monkeypatch.chdir(DOSSIER)  # app.py lit data.csv dans le dossier courant
    return AppTest.from_file(str(DOSSIER / "app.py"), default_timeout=60).run()


def churn_attendu(paiement=None):
    """Pourcentage de lignes qui ont une date d'annulation dans le fichier d'origine."""
    lignes = pd.read_csv(DOSSIER / "data.csv")
    if paiement:
        lignes = lignes[lignes["was_subscription_paid"] == paiement]
    return round(lignes["canceled_date"].notna().mean() * 100, 2)


def churn_affiche(app):
    assert not app.exception
    return float(next(m.value for m in app.metric if m.label == "Taux de churn (%)"))


def test_churn_sans_filtre(app):
    assert churn_affiche(app) == churn_attendu() == 65.3


@pytest.mark.parametrize("paiement", ["Yes", "No"])
def test_churn_suit_le_filtre_paiement(app, paiement):
    app.sidebar.selectbox[0].select(paiement).run()
    assert churn_affiche(app) == churn_attendu(paiement)


def test_probabilite_annule_sachant_non_paye(app):
    assert any("P(Annulé | Non payé) = 0.92" in m.value for m in app.markdown)


def test_le_tableau_distingue_actifs_et_annules(app):
    tableau = app.dataframe[0].value
    assert set(tableau["statut"]) == {"Active", "Annulé"}
    assert (tableau["statut"] == "Active").equals(tableau["canceled_date"].isna())
