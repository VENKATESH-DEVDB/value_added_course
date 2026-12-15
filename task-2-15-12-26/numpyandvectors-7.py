import numpy as np 

three = np.array ([[70,45,50],[80,50,75],[90,85,87]])
print (three)

print(three[0])

print(three[1])

print(f"student A :{three[0].mean()}  Student B {three[1].mean()}  Student C {three[2].mean()}")

print(three.max())