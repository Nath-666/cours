import numpy as np
import matplotlib.pyplot as plt

#conditions initiales#
A=1.0
T=2.0
phi=1

#définition des courbes#

t=np.linspace(0,20,2000)
y1=A*np.cos(2*np.pi*t/T)
y2=2*A*np.cos(2*np.pi*t/T+phi)
y3=y1+y2


#tracé des courbes#
plt.plot(t,y1,'b-',label='y1')
plt.plot(t,y2,'r-',label='y2')
plt.plot(t,y3,'g-',label='y3')

plt.xlim(0,20)
plt.ylim(-3,3)
plt.title('Somme de deux ondes sinusoïdales synchrones')

plt.legend()
plt.grid()
plt.show()