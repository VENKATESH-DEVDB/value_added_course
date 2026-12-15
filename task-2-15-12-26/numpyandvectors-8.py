import numpy as np 

a=np.array ([[1,2,3],[4,5,6],[7,8,9]])
b=np.array ([[12,13,14],[23,24,25],[34,35,36]])

#add
print(a+b)
#sub
print(b-a)
#mult
print((a*b))
#matrix product
print(np.dot(a,b))
#trans
print(a.T)