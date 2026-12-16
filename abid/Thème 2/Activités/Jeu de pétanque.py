import numpy as np
import matplotlib.pyplot as plt

t=np.linspace(0,2.0,100)



v0=7.7
alpha_1=45
alpha_2=50
alpha_3=60

x_1=[]
y_1=[]
x_2=[]
y_2=[]
x_3=[]
y_3=[]


x_1=v0*np.cos(np.pi*alpha_1/180)*t
y_1=-0.5*9.81*t**2+v0*np.sin(np.pi*alpha_1/180)*t


x_2=v0*np.cos(np.pi*alpha_2/180)*t
y_2=-0.5*9.81*t**2+v0*np.sin(np.pi*alpha_2/180)*t

x_3=v0*np.cos(np.pi*alpha_3/180)*t
y_3=-0.5*9.81*t**2+v0*np.sin(np.pi*alpha_3/180)*t

plt.figure(1)
plt.subplot(1,2,1)
plt.plot(x_1,y_1,'b-',label="alpha1 en degré")
plt.plot(x_2,y_2,'r-',label="alpha2 en degré")
plt.plot(x_3,y_3,'g-',label="alpha3 en degré")
plt.title("trajectoire de la boule:v0 = 7,7 m/s ")
plt.axis([0,10,-1.1,3])
plt.grid()
plt.legend()


alpha=51
v0_1=6.7
v0_2=7.7
v0_3=8.7

x_4=[]
y_4=[]
x_5=[]
y_5=[]
x_6=[]
y_6=[]

x_4=v0_1*np.cos(np.pi*alpha/180)*t
y_4=-0.5*9.81*t**2+v0_1*np.sin(np.pi*alpha/180)*t


x_5=v0_2*np.cos(np.pi*alpha/180)*t
y_5=-0.5*9.81*t**2+v0_2*np.sin(np.pi*alpha/180)*t

x_6=v0_3*np.cos(np.pi*alpha/180)*t
y_6=-0.5*9.81*t**2+v0_3*np.sin(np.pi*alpha/180)*t

plt.subplot(1,2,2)
plt.plot(x_4,y_4,'b-',label="v01 en m/s")
plt.plot(x_5,y_5,'r-',label="v02 en m/s")
plt.plot(x_6,y_6,'g-',label="v03 en m/s")
plt.title("trajectoire de la boule :angle de tir alpha = 51°")
plt.axis([0,10,-1.1,3])

cx=[6.09,6.11]  # on rajoute la position du cochonnet pour voir si le lancer est réussi.
cy=[-1.1,-1.1]
plt.subplot(1,2,1)
plt.plot(cx,cy,'k',linewidth=4)
plt.subplot(1,2,2)
plt.plot(cx,cy,'k',linewidth=4)

plt.grid()
plt.legend()

plt.show()


