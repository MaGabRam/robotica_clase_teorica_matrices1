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




print("\n T:")
print(T)


def Rx(angle_deg):
    theta = np.deg2rad(angle_deg)
    return np.array([[1, 0, 0, 0],
                     [0, np.cos(theta), -np.sin(theta), 0],
                     [0, np.sin(theta),  np.cos(theta), 0],
                     [0, 0, 0, 1]])


Rox= Rx(90)
print("\n Rox:")
print(Rox)


mTR = T @ Rox

print (mTR)