import numpy as np
import matplotlib.pyplot as plt

pH=np.linspace(0,14,100)                # graduation de l'axe du pH avec 100 points allant de la valeur 0 à la valeur 14


pKA=?                                   # pKa du couple acide acide/base

p_base=[]                               # définition de la liste des valeurs du pourcentage de la base (Ind-)
p_acide=[]                              # définition de la liste des valeur du pourcentage de l'acide (HInd)

p_base=?                                 # calcul du pourcentage de l'espèce basique base dans la solution
p_acide=?                                # calcul du pourcentage de l'espèce acide dans la solution

print([p_base])                         # liste des valeurs du pourcentage de l'espèce basique
print([p_acide])                        # liste des valeurs du pourcentage de l'espèce acide

plt.plot(pH,p_acide,'r-',label="pourcentage d'acide")
plt.plot(pH,p_base,'b-',label="pourcentage de base")
plt.xlabel('pH')
plt.ylabel('%acide,%base')
plt.title("diagramme de distribution des espèces du couple HInd/Ind-")
plt.xlim(0,14)
plt.legend()
plt.grid()
plt.show()