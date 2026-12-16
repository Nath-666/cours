import matplotlib.pyplot as plt                                                  #permet d'importer la bibliothèque pour faire le graphique
import numpy as np                                                              #permet d'importer la bibliothèque pour faire les opérations mathématiques


nu=[]                                        #crée la liste des valeurs de la fréquence
Ec=[]                                       # crée la liste des valeurs de l'énergie cinétique

fit = np.polyfit(nu,Ec,1)                                         # modélisation pour une fonction polynomiale de degré 1
poly = np.poly1d(fit)                                           # on récupère l'équation de la droite modélisée

xcalc = np.linspace(0, max(nu) , 100)

plt.scatter(nu,Ec,c= 'b', marker='o')                           #placer les points de coordonnées (nu,Ec) mais sans les relier
plt.title("courbe Ec en fonction de nu")                                          #mettre un titre
plt.xlabel("fréquence en Hz")                                                    #nommer l'axe des abscisses
plt.ylabel("Energie cinétique en eV")                                            #nommer l'axe des ordonnées
plt.axis([0,250e14,-10,100])                                                       #redéfinir l'étendue des axes [numin,numax,Ecmin,Ecmax]
plt.plot(xcalc,poly(xcalc),c = 'r',label =poly)                                  #tracer la courbe correspondant à la modélisation
plt.legend()                                                                     #afficher la légende ici équation de la droite
plt.show()                                                                      #afficher le graphique
