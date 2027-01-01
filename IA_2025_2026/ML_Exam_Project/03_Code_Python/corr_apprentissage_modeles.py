# -*- coding: utf-8 -*-
"""
Correction — Exercices : Apprentissage des modèles
Ex1 choix de solveur (ordres de grandeur) | Ex2 PolynomialFeatures
Ex4 sigmoïde sigma(-4+x) | Ex5 softmax + entropie croisée
Tous les nombres ci-dessous sont calculés, jamais recopiés à la main.
"""
import math
import numpy as np
from sklearn.preprocessing import PolynomialFeatures

print("=" * 70)
print("EX1 — ordres de grandeur mémoire / coût")
# Cas 3 : 200 000 x 150 000 en float64 dense
n3, p3 = 200_000, 150_000
octets = n3 * p3 * 8
print(f"Cas 3 dense float64 : {n3*p3/1e9:.1f} milliards de cases = {octets/1e9:.0f} Go")
print(f"Cas 3 matrice X^T X : {p3}x{p3} = {p3*p3/1e9:.1f} milliards de cases = {p3*p3*8/1e9:.0f} Go")
print(f"Cas 3 inversion/support SVD ~ p^3 = {p3**3:.3e} opérations (inutilisable)")
n2, p2 = 100_000_000, 20
print(f"Cas 2 dense float64 : {n2*p2*8/1e9:.0f} Go (ne tient pas en RAM -> streaming)")

print("\n" + "=" * 70)
print("EX2 — PolynomialFeatures")
for (n, d) in [(2, 3), (10, 3)]:
    for bias in [False, True]:
        pf = PolynomialFeatures(degree=d, include_bias=bias)
        pf.fit(np.zeros((1, n)))
        names = list(pf.get_feature_names_out())
        print(f"n={n}, d={d}, include_bias={bias} -> {len(names)} variables")
pf = PolynomialFeatures(degree=3, include_bias=False).fit(np.zeros((1, 2)))
print("n=2, d=3, sans biais :", list(pf.get_feature_names_out()))
pf = PolynomialFeatures(degree=3, include_bias=True).fit(np.zeros((1, 2)))
print("n=2, d=3, avec biais :", list(pf.get_feature_names_out()))
for d in [1, 2, 3]:
    print(f"  degré {d} (n=10) : C({10+d-1},{d}) = {math.comb(10+d-1, d)}")
print(f"  total sans biais vérifié : {math.comb(13,3)-1} ; avec biais : {math.comb(13,3)}")

print("\n" + "=" * 70)
print("EX4 — p = sigma(-4 + x), sigma(t) = 1/(1+e^-t)")
def sigma(t):
    return 1.0 / (1.0 + math.exp(-t))
for x in [2, 4, 6]:
    print(f"x={x} -> t={x-4:+d} -> p = {sigma(x-4):.10f} ({100*sigma(x-4):.2f} %)")
print("Frontière p=0.5 : sigma(t)=0.5 -> t=0 -> x = 4.")

print("\n" + "=" * 70)
print("EX5 — softmax s = (2.0, 1.0, 0.1)")
s = np.array([2.0, 1.0, 0.1])
def softmax(v):
    e = np.exp(v - v.max())
    return e / e.sum()
p = softmax(s)
for i, (si, pi) in enumerate(zip(s, p), start=1):
    print(f"classe {i} : s={si:.1f} exp={math.exp(si):.6f} p={pi:.10f} ({100*pi:.2f} %)")
print(f"somme exp = {np.exp(s).sum():.6f}")
for c in [0, 2]:
    ce_nats = -math.log(p[c])
    print(f"vraie classe {c+1} : entropie croisée = -ln({p[c]:.6f}) = {ce_nats:.6f} nats ({ce_nats/math.log(2):.4f} bits)")
p10 = softmax(s + 10)
print("scores +10 :", s + 10, "-> probabilités :", np.round(p10, 10))
print("écart max avec s :", float(np.max(np.abs(p10 - p))))
print("=" * 70)
