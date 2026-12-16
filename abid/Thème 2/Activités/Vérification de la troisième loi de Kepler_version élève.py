import numpy as np
import matplotlib.pyplot as plt



a=[]
T=[]

a_cube=[]
T_carre=[]

nbrepoints=5

for i in range (0,nbrepoints-1) :
    a_cube.append(((a[i])*1.5e11)**3)
    T_carre.append(((T[i])*24*3600)**2)
print(a_cube,T_carre)
plt.xlabel('a_cube')
plt.ylabel('T_carre')
plt.title('troisième loi de Kepler')

fit = np.polyfit(a_cube,T_carre,1)  # modélisation pour une fonction polynomiale de degré 1
poly = np.poly1d(fit)   # on récupère l'équation de la droite modélisée

xcalc = np.linspace(0, max(a_cube) , 100)

plt.plot(a_cube,T_carre,'r+')
plt.xlabel('a'+'\u00B3')
plt.ylabel('T'+'\u00B2')
plt.plot(xcalc,poly(xcalc),c = 'b',label =poly)

plt.grid()

plt.legend()
plt.show()