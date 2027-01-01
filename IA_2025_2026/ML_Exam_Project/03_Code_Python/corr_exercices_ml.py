"""Corrections numériques des exercices ML (calculs vérifiés)."""

import math

import numpy as np
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import MinMaxScaler, OneHotEncoder, StandardScaler

# ---------------------------------------------------------------------------
# EX1 — Erreurs de prédiction, MAE et RMSE
# ---------------------------------------------------------------------------
y_reel = np.array([200, 150, 300, 250, 100], dtype=float)
y_pred = np.array([180, 170, 310, 200, 110], dtype=float)

erreurs = y_pred - y_reel
erreurs_absolues = np.abs(erreurs)
mae = np.mean(erreurs_absolues)
rmse = np.sqrt(np.mean(erreurs**2))

# ---------------------------------------------------------------------------
# EX2 — Échantillon stratifié et variabilité d'une proportion
# ---------------------------------------------------------------------------
proportions = np.array([0.10, 0.30, 0.35, 0.20, 0.05])
effectifs_stratifies = proportions * 1000

p = 0.05
n = 1000
ecart_type_proportion = math.sqrt(p * (1 - p) / n)
ic95_basse = p - 1.96 * ecart_type_proportion
ic95_haute = p + 1.96 * ecart_type_proportion

# ---------------------------------------------------------------------------
# EX3 — Corrélation de Pearson
# ---------------------------------------------------------------------------
x = np.array([1, 2, 3, 4, 5], dtype=float)
y = np.array([2, 4, 5, 4, 5], dtype=float)

moyenne_x = x.mean()
moyenne_y = y.mean()
correlation = np.corrcoef(x, y)[0, 1]

# ---------------------------------------------------------------------------
# EX4 — Prétraitement : imputation, standardisation, min-max, one-hot
# ---------------------------------------------------------------------------
colonne = np.array([[3.0], [5.0], [np.nan], [8.0], [np.nan], [4.0]])
imputer_median = SimpleImputer(strategy="median")
colonne_imputee = imputer_median.fit_transform(colonne)
mediane = float(imputer_median.statistics_[0])

valeurs = np.array([[2.0], [4.0], [6.0], [8.0]])
standardisees = StandardScaler().fit_transform(valeurs).ravel()
normalisees = MinMaxScaler().fit_transform(valeurs).ravel()

categories = np.array(
    [["<1H OCEAN"], ["INLAND"], ["ISLAND"], ["NEAR OCEAN"], ["NEAR BAY"]]
)
encodeur = OneHotEncoder(sparse_output=False).fit(categories)
matrice_category_encodee = encodeur.transform(categories)

# ---------------------------------------------------------------------------
# EX5 — Matrice de confusion et métriques de classification
# ---------------------------------------------------------------------------
VP, VN, FP, FN = 80, 860, 20, 40

accuracy = (VP + VN) / (VP + VN + FP + FN)
precision = VP / (VP + FP)
rappel = VP / (VP + FN)
f1_score = 2 * precision * rappel / (precision + rappel)
fpr = FP / (FP + VN)
accuracy_toujours_negatif = (VN + FP) / (VP + VN + FP + FN)  # prédit toujours « négatif »

# ---------------------------------------------------------------------------
# EX6 — Seuils de décision : précision, rappel et F1
# ---------------------------------------------------------------------------
seuils = [
    ("A (bas)", 90, 60, 10),
    ("B (moyen)", 70, 10, 30),
    ("C (haut)", 40, 2, 60),
]

resultats_seuils = []
for nom, vp, fp, fn in seuils:
    prec = vp / (vp + fp)
    rec = vp / (vp + fn)
    f1 = 2 * prec * rec / (prec + rec)
    resultats_seuils.append((nom, prec, rec, f1))

# ---------------------------------------------------------------------------
# EX7 — One-vs-Rest (OvR) et One-vs-One (OvO)
# ---------------------------------------------------------------------------
def nombre_classifieurs(n_classes):
    ovr = n_classes
    ovo = math.comb(n_classes, 2)
    return ovr, ovo


# ---------------------------------------------------------------------------
# Affichage de contrôle
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print("EX1 erreurs signées :", erreurs)
    print("EX1 erreurs absolues :", erreurs_absolues)
    print("EX1 MAE =", mae, "RMSE =", rmse)

    print("EX2 effectifs stratifiés :", effectifs_stratifies)
    print("EX2 écart-type proportion =", ecart_type_proportion)
    print("EX2 IC95 proportion =", (ic95_basse, ic95_haute))

    print("EX3 moyennes =", (moyenne_x, moyenne_y), "corrélation =", correlation)

    print("EX4 médiane =", mediane)
    print("EX4 standardisées =", standardisees)
    print("EX4 min-max =", normalisees)
    print("EX4 one-hot shape =", matrice_category_encodee.shape)

    print("EX5 accuracy/precision/rappel/F1/FPR =", accuracy, precision, rappel, f1_score, fpr)
    print("EX5 accuracy toujours négatif =", accuracy_toujours_negatif)

    print("EX6 seuils :", resultats_seuils)
    print("EX7 10 classes :", nombre_classifieurs(10), "| 26 classes :", nombre_classifieurs(26))
