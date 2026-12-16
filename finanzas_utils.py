import numpy as np

def calcular_retorno(precio_final, precio_inicial):
    if precio_inicial <= 0:
        raise ValueError("El precio inicial debe ser mayor que cero")
    retorno = ((precio_final - precio_inicial) / precio_inicial) * 100
    return retorno


def calcular_volatilidad(precios):
    retornos = []
    for i in range(1, len(precios)):
        retorno = ((precios[i] - precios[i-1]) / precios[i-1]) * 100
        retornos.append(retorno)
    volatilidad = np.std(retornos, ddof=1)
    return volatilidad


def categorizar_volatilidad(volatilidad):
    if volatilidad < 1:
        return "Baja"
    elif volatilidad <= 2:
        return "Media"
    else:
        return "Alta"
    