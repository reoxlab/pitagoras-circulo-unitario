"""Modelo «pitagoras-circulo-unitario»: Pitágoras en el círculo.

Punto P=(cos θ, sin θ) sobre un círculo de radio 1 m: los catetos
del triángulo rectángulo son cos θ y sin θ, la hipotenusa mide 1 m
y cos²θ+sin²θ=1 es el teorema de Pitágoras. Al escalar por c se
recupera a²+b²=c². Todo medido con NumPy, sin copiar cifras ajenas.
"""
import math

import numpy as np

RADIO = 1.0  # m
ANGULO_EJEMPLO = math.degrees(math.acos(0.6))  # 53,13°, cos=0,60


def punto(theta_grados):
    """Punto del círculo unitario en el ángulo dado.

    Parámetros: theta_grados en grados. Devuelve (x, y) en m,
    es decir (cos θ, sin θ) con radio 1 m.
    """
    th = math.radians(theta_grados)
    return RADIO * math.cos(th), RADIO * math.sin(th)


def suma_cuadrados(theta_grados):
    """cos²θ+sin²θ en el ángulo dado.

    Parámetros: theta_grados en grados. Devuelve la suma, que
    debe valer 1 (hipotenusa al cuadrado, en m²).
    """
    x, y = punto(theta_grados)
    return x * x + y * y


def barrido(n=36001):
    """Error máximo de la identidad en una vuelta completa.

    Parámetros: n ángulos equiespaciados entre 0° y 360°.
    Devuelve el máximo de |cos²θ+sin²θ−1| medido.
    """
    th = np.linspace(0.0, 2.0 * math.pi, n)
    return float(np.max(np.abs(np.cos(th) ** 2 + np.sin(th) ** 2 - 1.0)))


def escalado(c):
    """Triángulo del ejemplo escalado a hipotenusa c.

    Parámetros: c hipotenusa en m. Devuelve (a, b, a²+b², c²)
    con a=c·cos θ y b=c·sin θ para θ=53,13° (cos 0,60, sin 0,80).
    """
    x, y = punto(ANGULO_EJEMPLO)
    a, b = c * x, c * y
    return a, b, a * a + b * b, c * c


def resumen():
    """Cifras que se muestran en el vídeo, todas medidas.

    Sin parámetros. Devuelve dict con ángulo de ejemplo, catetos,
    cuadrados, error del barrido y escalados c=5 m y c=10 m.
    """
    x, y = punto(ANGULO_EJEMPLO)
    return {
        "angulo": ANGULO_EJEMPLO,
        "cos": x, "sin": y,
        "cos2": x * x, "sin2": y * y,
        "error_max": barrido(),
        "c5": escalado(5.0),
        "c10": escalado(10.0),
    }


if __name__ == "__main__":
    print(resumen())
