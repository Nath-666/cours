import matplotlib.pyplot as plt                 #permet d'importer la bibliothèque pour faire le graphique
import numpy as np                              #permet d'importer la bibliothèque pour faire les opérations mathématiques

t=[0,200,400,600,800,1000,2000]                #créer la liste des valeurs du temps
C=[200,100,50,25,12.5,6.3,3.1]                 #créer la liste des valeurs de la concentration
Ci=[200,100,50,25,12.5,6.3]                    #créer la liste des valeurs de [N-1]C
vd=[]
dt=200

for i in range(0,6,1):
    vitesse=(?)/(dt)                  #calcul approché de la vitesse de disparition du saccharose à la date ti
    vd.append(vitesse)
print(vd)                                       #imprimer la liste des valeurs de la vitesse

fit = np.polyfit(Ci,vd,1)                     # modélisation pour une fonction polynomiale de degré 1
poly = np.poly1d(fit)                           # on récupère l'équation de la droite modélisée

xcalc = np.linspace(0, max(Ci) , 100)

plt.scatter(Ci,vd,c= 'blue', marker='o')       #placer les points de coordonnées (vd,Ci) mais sans les relier
plt.title("vitesse de disparition du saccharose en fonction de sa concentration")        #mettre un titre
plt.xlabel("Concentration du saccharose en mmol/L")           #nommer l'axe des abscisses
plt.ylabel("vitesse de disparition en mmol/L/min")                        #nommer l'axe des ordonnées#
plt.plot(xcalc,poly(xcalc),c = 'r',label =poly)   #tracer la courbe correspondant à la modélisation
plt.axis([0,200,0,0.6])

plt.legend()                                      #afficher la légende ici équation de la droite
plt.show()







