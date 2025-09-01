
# La simulation mathématique
# Exemple :

"""
Soit une experience (E) consistant à lancer 5 fois une pièce de monnaie. Il y a une probabilité de 1/2 d'obtenir 'pile' et 
une probabilité de 1/2 d'obtenir 'face' dans chaque lancement. Ici nous definissons l'evenement 'obtenir une pile' comme étant 
le succès et l'evenement 'obtenir une face' comme étant l'echec.
L'objectif est de répéter N fois l'expérience (E)  et de calculer la probabilité d'obtenir 5 'pile' sur les 5 lancers.

Régle : Nous utiliserons le module random de Numpy pour generer des nombres réels pseudo-aléatoires compris entre 0 et 1.
Si le nombre est inférieur ou égal à 0.5, nous considérons que l'on obtient 'pile', sinon nous considérons que l'on obtient 'face'.
"""

import numpy as np  # import matplotlib.pyplot as plt

# Realisation de l'expérience (E) :
pile = 0
face = 0
for _ in range(5):
    if np.random.rand() <= 0.5:
        pile += 1
    else:
        face += 1

probability = pile / 5

# print(f"La probabilité d'obtenir 5 'pile' sur 5 lancers est de {round( probability * 100, 2)} %")


# --------------------------------------------
# La simulation de N experiences (E) :

N = 1000000
n = 5
nb_pile = 0
nb_face = 0

for _ in range(N):
    pile = 0
    for _ in range(n):
        if np.random.rand() <= 0.5:
            pile += 1
    if pile == n:
        nb_pile += 1
    else:
        nb_face += 1

prob_pile = nb_pile / N
prob_face = nb_face / N

print(f"La probabilité d'obtenir {n} 'pile' sur {n} lancers est de {round(prob_pile * 100, 2)} %")






















