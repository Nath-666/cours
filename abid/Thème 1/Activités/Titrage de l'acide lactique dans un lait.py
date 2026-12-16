import matplotlib.pyplot as plt                                                    #permet d'importer la bibliothèque pour faire le graphique#


VB=[0,2.0,4.0,6.0,8.0,10,11,11.5,12,12.5,13,14,16]                               #crée la liste des valeurs du volume de soude versé
pH=[2.9,3.2,3.6,3.9,4.2,4.6,4.9,6.3,8.0,10.7,11.0,11.3,11.5]                     #créer la liste des valeurs de pH

dpH=[]



for i in range(0,12) :
    derivee=(?)                                    # calcul approché de la dérivée du pH par rapport au volume VB
    dpH.append(derivee)


plt.subplot(121)

plt.scatter(VB,pH,c= 'red', marker='o',label="pH")                              #place les points de coordonnées (VB,pH) mais sans les relier
plt.title("titrage pH-métrique de l'acide lactique dans un lait")                #mettre un titre
plt.xlabel("VB en mL")                                                           #nommer l'axe des abscisses
plt.ylabel("pH")                                                                #nommer l'axe des ordonnées#
plt.axis([0,20,0,12])
plt.legend()

plt.subplot(122)
del VB[len(VB)-1]
plt.plot(VB,dpH,'bx-',label="courbe dérivée")
plt.xlabel("VB en mL")
plt.ylabel("dpH")
plt.legend()

plt.show()




