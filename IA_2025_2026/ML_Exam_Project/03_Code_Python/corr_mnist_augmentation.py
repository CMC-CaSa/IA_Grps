"""Correction — Devoir 1 : augmentation MNIST par décalages d'un pixel.

Convention :
- dx > 0 : décalage vers la droite ; dx < 0 : vers la gauche.
- dy > 0 : décalage vers le bas    ; dy < 0 : vers le haut.

On utilise un remplissage par zéros (np.pad) plutôt que np.roll afin
d'éviter qu'un pixel sorte d'un côté et réapparaisse de l'autre côté.
"""

import numpy as np
from sklearn.datasets import fetch_openml
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier

DIRECTIONS = {
    "gauche": (-1, 0),
    "droite": (1, 0),
    "haut": (0, -1),
    "bas": (0, 1),
}


def shift_image(image, dx=0, dy=0):
    """Décale une image 28x28 d'un pixel, sans effet de bord circulaire."""
    hauteur, largeur = image.shape
    # Bordure d'un zéro tout autour : l'image décalée peut y puiser.
    paddee = np.pad(image, 1, mode="constant")
    # Nouvelle case (y, x) = ancienne case (y - dy, x - dx).
    return paddee[1 - dy : 1 - dy + hauteur, 1 - dx : 1 - dx + largeur]


def augment_dataset(X, y):
    """Ajoute les 4 copies décalées de chaque image à l'ensemble initial.

    X doit être plat (n_images x 784). Le retour contient donc
    l'original + 4 versions décalées, soit 5 fois plus d'exemples.
    """
    images = X.reshape(-1, 28, 28)
    paddees = np.pad(images, ((0, 0), (1, 1), (1, 1)), mode="constant")

    X_augmente = [X]
    y_augmente = [y]
    for dx, dy in DIRECTIONS.values():
        decalees = paddees[:, 1 - dy : 29 - dy, 1 - dx : 29 - dx]
        X_augmente.append(decalees.reshape(len(images), -1))
        y_augmente.append(y)

    return np.vstack(X_augmente), np.concatenate(y_augmente)


def creer_modele():
    """Modèle de référence : perceptron multicouche (MLP)."""
    return MLPClassifier(
        hidden_layer_sizes=(100,),
        activation="relu",
        solver="adam",
        alpha=0.0001,
        batch_size=256,
        learning_rate_init=0.001,
        max_iter=20,
        random_state=42,
    )


def main():
    # 1) Chargement MNIST (70 000 images 28x28 aplaties en 784 valeurs).
    mnist = fetch_openml("mnist_784", version=1, as_frame=False)
    X = mnist.data.astype(np.uint8)
    y = mnist.target.astype(int)

    # 2) Séparation AVANT augmentation : le test reste strictement intact.
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=10000, random_state=42, stratify=y
    )
    print("Entraînement initial :", X_train.shape)
    print("Test (non augmenté) :", X_test.shape)

    # 3) Modèle de référence entraîné sur les images originales.
    modele_initial = creer_modele()
    modele_initial.fit(X_train, y_train)
    accuracy_initiale = accuracy_score(y_test, modele_initial.predict(X_test))
    print("Accuracy sans augmentation :", accuracy_initiale)

    # 4) Augmentation : chaque image d'entraînement donne 4 copies décalées.
    X_train_aug, y_train_aug = augment_dataset(X_train, y_train)
    print("Entraînement augmenté :", X_train_aug.shape)

    # 5) Même modèle, réentraîné sur l'ensemble enrichi, évalué sur le même test.
    modele_augmente = creer_modele()
    modele_augmente.fit(X_train_aug, y_train_aug)
    accuracy_augmentee = accuracy_score(y_test, modele_augmente.predict(X_test))
    print("Accuracy avec augmentation :", accuracy_augmentee)
    print("Gain :", accuracy_augmentee - accuracy_initiale)


if __name__ == "__main__":
    main()
