import numpy as np
import matplotlib.pyplot as plt

t=[]
x=[]
z=[]
temps=[]

t=np.linspace(0,1.3,100)
x=7.16*np.cos(np.pi*45/180)*t
z=-0.5*9.81*t**2+7.16*np.sin(np.pi*45/180)*t+2.50



N=len(t)
vx=[]
vz=[]
v=[]


for i in range (0,N-1) :
    vxi=(?)
    vx.append(vxi)
    vzi=(?)
    vz.append(vzi)
    vi=(?)
    v.append(vi)

Ec=[]
Epp=[]
Em=[]

for i in range (0,N-1) :
    Eci=(?)
    Ec.append(Eci)
    Eppi=(?)
    Epp.append(Eppi)
    Emi=(?)
    Em.append(Emi)
    temps.append(t[i])





plt.plot(temps,Ec,'b+-',label="Ec")
plt.plot(temps,Epp,'r+-',label="Epp")
plt.plot(temps,Em,'g+-',label="Em")
plt.xlabel("t en s")
plt.ylabel("Energies en J")
plt.xlim(0,1.3)
plt.ylim(0,40)
plt.title("Evolution des énergies au cours du temps")
plt.grid()
plt.legend()
plt.show()





