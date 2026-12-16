from math import log10
import matplotlib.pyplot as plt
import numpy as np

CAHi,CB,VA,VE=0.01,0.01,10,10
nAH,nA,nHO,pH,V=[],[],[],[],[]

for VB in np.arange(1,26,0.4) :

    if VB<VE :                                                     # Condition 1
        V.append(VB)
        nAH.append()
        nA.append()
        nHO.append(0)
        pH.append(4.8+log10((CB*VB)/(CAHi*VA-CB*VB)))

    elif VB>VE :                                                   # Condition 2
        V.append(VB)
        nAH.append()
        nA.append()
        nHO.append()
        pH.append(14.0+log10((CB*VB-CAHi*VA)/(VA+VB)))



plt.subplot(121)
plt.plot(V,nAH,'bx-',label="nAH")
plt.plot(V,nA,'rx-',label="nA")

plt.xlabel("VB (en mL)")
plt.legend()

plt.subplot(122)
plt.ylim(0,14)
plt.plot(V,pH,'gx-',label="pH")
plt.xlabel("VB (en mL)")
plt.legend()
plt.show()