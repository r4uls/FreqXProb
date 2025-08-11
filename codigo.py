import matplotlib.pyplot as plt
import numpy as np
plt.style.use('ggplot')

np.random.seed(1678)
options = np.array([1, 2, 3, 4, 5, 6])

#a medida em que é aumentado, converge para uma probabilidade.
n=1000

values=[]  
index=[]
index
for i in range(n):
    number=np.random.choice(options)
    values.append(number)
    index.append(i)
    
freq1=[]
count=0
indexador=0
for i in values:
    indexador=indexador + 1
    if i == 1:
        count=count + 1
        med1=count/indexador
        freq1.append(med1)

freq2=[]
count=0
indexador=0
for i in values:
    indexador=indexador + 1
    if i == 2:
        count=count + 1
        med1=count/indexador
        freq2.append(med1)

freq3=[]
count=0
indexador=0
for i in values:
    indexador=indexador + 1
    if i == 3:
        count=count + 1
        med1=count/indexador
        freq3.append(med1)

freq4=[]
count=0
indexador=0
for i in values:
    indexador=indexador + 1
    if i == 4:
        count=count + 1
        med1=count/indexador
        freq4.append(med1)

freq5=[]
count=0
indexador=0
for i in values:
    indexador=indexador + 1
    if i == 5:
        count=count + 1
        med1=count/indexador
        freq5.append(med1)

freq6=[]
count=0
indexador=0
for i in values:
    indexador=indexador + 1
    if i == 6:
        count=count + 1
        med1=count/indexador
        freq6.append(med1)

cores=['red', 'blue', 'green', 'orange', 'purple', 'brown']

plt.plot(freq1, label='Resultado: 1', color=cores[0])
plt.plot(freq2, label='Resultado: 2', color=cores[1])
plt.plot(freq3, label='Resultado: 3', color=cores[2])
plt.plot(freq4, label='Resultado: 4', color=cores[3])
plt.plot(freq5, label='Resultado: 5', color=cores[4])
plt.plot(freq6, label='Resultado: 6', color=cores[5])
plt.legend(bbox_to_anchor=(1.2, 1), loc='upper center', ncol=1)

plt.xlabel('Linha do tempo de observações')
plt.ylabel('Frequência')
plt.savefig('filename.png', dpi=500, bbox_inches='tight')
