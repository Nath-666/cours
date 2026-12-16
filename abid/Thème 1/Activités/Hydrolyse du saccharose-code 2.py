import matplotlib.pyplot as plt                     #permet d'importer la bibliothèque pour faire le graphique
import numpy as np                                  #permet d'importer la bibliothèque pour faire les opérations mathématiques

t=[0,200,400,600,800,1000]                #créer la liste des valeurs du temps
C=[200e-3,100e-3,50e-3,25e-3,12.5e-3,6.3e-3]                 #créer la liste des valeurs de la concentration



lnC=[]                                  #lnC est une liste
lnC=np.log(C)                           #Calcul du logarithme népérien de la concentration
print(?)                              #imprimer les valeurs de lnC

fit = np.polyfit(t,lnC,1)  # modélisation pour une fonction polynomiale de degré 1
poly = np.poly1d(fit)   # on récupère l'équation de la droite modélisée

xcalc = np.linspace(0, max(t) , 100)

plt.scatter(t,lnC,c= 'blue', marker='o')                 #placer les points de coordonnées (t,lnC) mais sans les relier
plt.title("Evolution de lnC en fonction du temps")        #mettre un titre
plt.xlabel("temps en min")                            #nommer l'axe des abscisses
plt.ylabel("lnC sans unité")                               #nommer l'axe des ordonnées#
plt.plot(xcalc,poly(xcalc),c = 'r',label =poly)       #tracer la courbe correspondant à la modélisation
plt.legend()                                            #afficher la légende ici équation de la droite
plt.show()



