import numpy as np
import matplotlib.pyplot as plt

#la réaction considérée est AH(aq) + H2O(l)-->A-(aq) + H3O+(aq)

'''  Declaration des reactifs  '''

nom_reac = ["AH","H2O"]     # Liste contenant le nom des deux reactifs
nom_prod = ["A-","H3O+"]    # Liste contenant le nom des deux produits

Ci_AH=?                     # concentration initiale apportée de l'acide AH en mol/L


x_max="avancement maximale"
x_f="avancement final"

V=?                 # volume de la solution en L

pH=3.2              #valeur du pH de la solution à l'état final

x_max=?             # calcul de la valeur de l'avancement maximal en supposant la réaction totale
x_f =?              # calcul de l'ancement final de la réaction
tau=?               # calcul du taux d'avancement final
nf_AH=?             #calcul de la quantité final d'acide AH
nf_A=?                       # calcul de la quantité finale de la base A-
nf_oxonium=?                    # calcul de la quantité finale des ions oxonium

if x_f==x_max :                   #première condition
    print("tau vaut",tau)
    print ("acide fort")
    print("quantité finale de l'acide AH vaut",nf_AH)
    print("quantité finale de la base A- vaut",nf_A)
    print("quantité finale des ions oxonium H3O+ vaut",nf_oxonium)

elif x_f<x_max :                  # deuxième condition
    print("tau vaut",tau)
    print("acide faible")
    print("quantité finale de l'acide AH vaut",nf_AH)
    print("quantité finale de la base A- vaut",nf_A)
    print("quantité finale des ions oxonium H3O+ vaut",nf_oxonium)












