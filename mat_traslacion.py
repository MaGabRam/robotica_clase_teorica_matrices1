import numpy as np

Pi = np.array([[1.0],
               [1.0],
               [1.0],
               [1.0]])   


tt = np.array([3.0, 5.0, 7.0])


T = np.array([[1, 0, 0, tt[0]],
              [0, 1, 0, tt[1]],
              [0, 0, 1, tt[2]],
              [0, 0, 0, 1]])


Pf = T @ Pi


print("Pi:")
print(Pi)

print("\n T:")
print(T)

print("\n Pf:")
print(Pf)
