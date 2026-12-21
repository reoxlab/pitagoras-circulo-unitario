"""Tests del modelo pitagoras-circulo-unitario."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import modelo


def test_punto_en_el_circulo():
    """El punto dista 1 m del origen en cualquier ángulo."""
    for ang in (0, 30, 53.13, 90, 200, 359):
        x, y = modelo.punto(ang)
        assert abs(math.hypot(x, y) - 1.0) < 1e-12


def test_identidad():
    """cos²θ+sin²θ vale 1 en el barrido completo."""
    assert modelo.barrido() < 1e-15


def test_ejemplo_345():
    """θ=53,13° da cos 0,60, sin 0,80 y cuadrados 0,36/0,64."""
    r = modelo.resumen()
    assert abs(r["cos"] - 0.6) < 1e-12
    assert abs(r["sin"] - 0.8) < 1e-12
    assert abs(r["cos2"] + r["sin2"] - 1.0) < 1e-12


def test_escalado():
    """Escalar por 5 y 10 da 3-4-5 y 6-8-10 exactos."""
    a, b, suma, c2 = modelo.escalado(5.0)
    assert abs(a - 3) < 1e-9 and abs(b - 4) < 1e-9
    assert abs(suma - 25) < 1e-9 and c2 == 25
    a, b, suma, c2 = modelo.escalado(10.0)
    assert abs(a - 6) < 1e-9 and abs(b - 8) < 1e-9
    assert abs(suma - 100) < 1e-9 and c2 == 100


def test_suma_en_ejes():
    """En 0° y 90° un cateto vale 1 m y el otro 0."""
    assert abs(modelo.suma_cuadrados(0) - 1.0) < 1e-12
    assert abs(modelo.suma_cuadrados(90) - 1.0) < 1e-12
