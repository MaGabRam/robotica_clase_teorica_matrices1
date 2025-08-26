import numpy as np


def Rx(angle_deg):
    theta = np.deg2rad(angle_deg)
    return np.array([[1, 0, 0, 0],
                     [0, np.cos(theta), -np.sin(theta), 0],
                     [0, np.sin(theta),  np.cos(theta), 0],
                     [0, 0, 0, 1]])

def Ry(angle_deg):
    theta = np.deg2rad(angle_deg)
    return np.array([[ np.cos(theta), 0, np.sin(theta), 0],
                     [0, 1, 0, 0],
                     [-np.sin(theta), 0, np.cos(theta), 0],
                     [0, 0, 0, 1]])

def Rz(angle_deg):
    theta = np.deg2rad(angle_deg)
    return np.array([[np.cos(theta), -np.sin(theta), 0, 0],
                     [np.sin(theta),  np.cos(theta), 0, 0],
                     [0, 0, 1, 0],
                     [0, 0, 0, 1]])


Pi = np.array([[4.0],
               [8.0],
               [12.0],
               [1.0]])


Rx_90 = Rx(90)
Pf_x = Rx_90 @ Pi


Ry_90 = Ry(90)
Pf_y = Ry_90 @ Pi


Rz_90 = Rz(90)
Pf_z = Rz_90 @ Pi


print("Posición inicial Pi:")
print(Pi)

print("\nRotación alrededor de X (90°):")
print(Pf_x)

print("\nRotación alrededor de Y (90°):")
print(Pf_y)

print("\nRotación alrededor de Z (90°):")
print(Pf_z)
