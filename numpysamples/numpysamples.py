import numpy as np

# a=np.array([1,2,3,4])

# print(type(a))
# print(a.shape)


# print(a[2])

# a[0]=100
# a[1]+=1000
# a[2]-=1000

# print(a)

# arreglo en 2 dimensiones

b = np.array([[1,2,3,4],[5,6,7,8]]) 
print(type(b))
print(b.shape)  
print(b)

print(b[1,1])

b[1,2]+=100

print(b)



a=np.zeros((4,5))
print(a)
print(a.shape)



b=np.ones((3,4))
print(b)

c=np.eye(4)
print(c)


d=np.full((5,5),8)
print(d)

e=np.random.random((3,3))
print(e)

f=np.random.choice([1,10],size=(3,4))
print(f)



g=np.random.randint(1,10,(3,4))
print(g)

submatrixg=g[0:2,1:3]
print(submatrixg)

g=np.random.randint(11,20,(5,4))
print(g)

submatrixg=g[0:2,1:3]
print(submatrixg)


submatrixg=g[3:5,1:3]
print(submatrixg)


a=np.array([[1,2],[3,4],[5,6]])
print(a)
print(a.shape)

filter=(a>2)
print(filter)

print(a[filter])


import numpy as np

import numpy as np

# 1. Crear un arreglo 7x7 con valores fijos del 0 al 100
arr = np.array([
    [10, 20, 30, 40, 50, 60, 70],
    [5, 15, 25, 35, 45, 55, 65],
    [0, 12, 24, 36, 48, 60, 72],
    [3, 13, 23, 33, 43, 53, 63],
    [7, 17, 27, 37, 47, 57, 67],
    [9, 19, 29, 39, 49, 59, 69],
    [2, 14, 26, 38, 50, 62, 74]
])
print("Matriz original:\n", arr)
print("Forma:", arr.shape)

# 2. Crear la máscara para valores entre 40 y 60
mask = (arr >= 40) & (arr <= 60)
print("\nMáscara booleana:\n", mask)

# 3. Aplicar la máscara para obtener los valores filtrados
filtrados = arr[mask]
print("\nValores filtrados (entre 40 y 60):\n", filtrados)


x=np.array([[1,2],[3,4]])
y=np.array([[10,20],[30,40]])
print(x)
print(y)
print(x.shape)
print(y.shape)

print(x+y)
print(np.add(x,y))

print(x*y)
print(np.dot(x,y))
g=np.random.randint(11,100,(3,4))
print(g)

print(np.sum(g,axis=0))
print(np.sum(g,axis=1))




print(np.sum(g))

print()

x=np.array([[1,2],[3,4]])
x=np.array([[10,20],[30,40]])

print(x)
print(x.T)

newmatrix=np.vstack((x,y))
print(newmatrix)
print(newmatrix.shape)

#newmatrix=np.hstack((x,y))
#print(newmatrix)
#print(newmatrix.shape)

c=np.concatenate((x,y),axis=0)
print(c)
print(c.shape)

