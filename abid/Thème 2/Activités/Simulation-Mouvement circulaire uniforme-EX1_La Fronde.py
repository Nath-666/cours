import matplotlib.pyplot as plt
import numpy as np

# Listes des variables temps et espaces

t,x,y=[],[],[]


# valeurs des listes

t=np.linspace(0,2*np.pi*0.50/7.0,2000)

x=0.50*np.cos(7.0*t/0.50)

y=0.50*np.sin(7.0*t/0.50)


#définition du temps de pause

dt=1/10


# instructions Python pour tracer une trajectoire à partir d'une liste de points

plt.figure(figsize=(6,6))
plt.title('y=f(x)')
plt.xlabel('x(en m)')
plt.ylabel('y(en m)')
plt.plot(x,y,'r-')
plt.axis([-0.6,0.6,-0.6,0.6])
plt.grid()


# listes des vitesses et accélérations

vx=[]
vy=[]
v=[]
ax=[]
ay=[]
a=[]


# instructions Python pour calculer et tracer le vecteur vitesse au point Mi

for i in range (len(x)-1) :
    vx=vx+[(x[i+1]-x[i])/(t[i+1]-t[i])]

for i in range (len(y)-1) :
    vy=vy+[(y[i+1]-y[i])/(t[i+1]-t[i])]

# instructions Python pour calculer et afficher la valeur moyenne du vecteur vitesse

v=np.sqrt(vx[i]**2+vy[i]**2)
v_moy=np.mean(v)
print("vitesse vaut :",v_moy,"m/s")

# instructions Python pour calculer et tracer le vecteur accélération au point Mi

for i in range (len(vx)-2) :
    ax=ax+[(vx[i+1]-vx[i])/(t[i+1]-t[i])]

for i in range (len(vy)-2) :
    ay=ay+[(vy[i+1]-vy[i])/(t[i+1]-t[i])]


# instructions Python pour calculer et afficher la valeur moyenne du vecteur accélération

a=np.sqrt(ax[i]**2+ay[i]**2)
a_moy=np.mean(a)
print("accélération vaut :",a_moy,"m/s"+'\u00B2')


# instructions Python pour afficher et les représentations graphiques

for i in range (1,len(t)-2,200) :

    plt.arrow(x[i], y[i], vx[i]/50, vy[i]/50,width=0.005, head_width=0.02, head_length=0.02, label="vecteur vitesse", color="blue")
    plt.arrow(x[i], y[i], ax[i]/300, ay[i]/300,width=0.005, head_width=0.02, head_length=0.02, label="accélération", color="purple")
    plt.pause(dt)



plt.show()


