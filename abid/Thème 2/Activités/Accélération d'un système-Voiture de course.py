import matplotlib.pyplot as plt
import numpy as np

# Listes des variables temps et espaces

t,x,y=[],[],[]


# valeurs des listes

t=[0,1.0,2.0,3.0,4.0,5.0]
x=[?]
y=[?]


#définition du temps de pause
dt=0.5


# instructions Python pour tracer une trajectoire à partir d'une liste de points

plt.title('y=f(x)')
plt.xlabel('x(en m)')
plt.ylabel('y(en m)')
plt.plot(x,y,'r+')
plt.axis([0,150,-1,1])
plt.grid()


# listes des vitesses et accélérations

vx=[]
vy=[]
ax=[]
ay=[]
a=[]


# instructions Python pour calculer et tracer le vecteur vitesse au point Mi

for i in range (0,5) :
    vxi=(?)
    vx.append(vxi)
    vyi=(?)
    vy.append(vyi)

# instructions Python pour calculer et tracer le vecteur accélération au point Mi
for i in range (0,4) :
    axi=(?)
    ax.append(axi)
    ayi=(?)
    ay.append(ayi)

# instructions Python pour calculer et afficher la valeur moyenne du vecteur accélération

a=np.sqrt((axi)**2+(ayi)**2)
a_moy=np.mean(a)
print("accélération vaut :",a_moy,"m/s"+'\u00B2')

for i in range (1,5) :

    plt.arrow(x[i], y[i], 0.5*vx[i], 0.5*vy[i], head_width=0.05, head_length=1.5, length_includes_head=True,color='b')
    plt.pause(dt)

for i in range (1,4) :

    plt.arrow(x[i], y[i], 1*ax[i], 1*ay[i],head_width=0.05, head_length=1.5, length_includes_head=True, color="purple")
    plt.pause(dt)

plt.show()


