import numpy as np

def matrix2d(angle_deg: float) -> np.ndarray:  #Voy a definir una función matrix2d que recibe un ángulo en grados (tipo número real) y devuelve una matriz de rotación de Numpy
   
    rad = np.deg2rad(angle_deg)
    return np.array([
        [np.cos(rad), -np.sin(rad)],
        [np.sin(rad),  np.cos(rad)]
    ], dtype=float)

matrix = matrix2d(90)
p_init = np.array([[1.0], [2.0]])

result = matrix @ p_init
print(result)
