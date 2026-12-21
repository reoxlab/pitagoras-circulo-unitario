"""Render Reox Lab «pitagoras-circulo-unitario» (45,0 s, 1080×1920).

Esqueleto §2.3: gancho, referencia, cambio de ángulo, código
breve, bucle, contraste de escala medido, veredicto, tarjeta
final. Logo v2, español, coma decimal, Canon de Pachelbel techno
(MD5 slug %10=5). Punto girando en el círculo de radio 1 m.
"""
import math
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

import modelo

ANCHO, ALTO, FPS, DURACION = 1080, 1920, 30, 45.0
CARBON = (19, 19, 21); VINO = (128, 0, 30); DORADO = (204, 167, 87)
BLANCO = (245, 242, 238); GRIS = (175, 170, 162); PANEL = (30, 28, 34)
CIAN = (110, 210, 220); ROSA = (240, 140, 170); VERDE = (130, 220, 160)
RAIZ = Path(__file__).resolve().parent
SALIDA = RAIZ / "pitagoras-circulo-unitario-9x16-v100.mp4"
PORTADA = RAIZ / "pitagoras-circulo-unitario-portada.png"
MUSICA = Path.home() / "musica-clasica-sintetizada/techno/pachelbel-canon-techno-45s.mp3"
RES = modelo.resumen()
_cache = {}


def fuente(tam, peso="Bold"):
    """Montserrat del tamaño/peso pedidos, con caché.

    Parámetros: tam px y peso. Devuelve ImageFont reutilizable.
    """
    clave = (tam, peso)
    if clave not in _cache:
        ruta = Path.home() / ".fonts" / "Montserrat-Variable.ttf"
        if not ruta.exists():
            ruta = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
        f = ImageFont.truetype(str(ruta), tam)
        try:
            f.set_variation_by_name(peso)
        except Exception:
            pass
        _cache[clave] = f
    return _cache[clave]


def coma(valor, decimales=2):
    """Formatea con coma decimal de marca.

    Parámetros: valor y decimales. Devuelve texto, p. ej. «0,60».
    """
    return f"{valor:.{decimales}f}".replace(".", ",")


def texto(d, xy, cadena, tam, color=BLANCO, peso="Bold", ancla="ma"):
    """Escribe una línea con fuente de marca.

    Parámetros: dibujo, posición, cadena, tamaño, color, peso y
    ancla PIL. Sin retorno.
    """
    d.text(xy, cadena, font=fuente(tam, peso), anchor=ancla, fill=color)


def cargar_logo(tam=112):
    """Logo v2 circuito dorado recortado en círculo.

    Parámetros: lado px. Devuelve RGBA; sin archivo, nodo dorado.
    """
    ruta = RAIZ / "assets" / "logo-v2.png"
    salida = Image.new("RGBA", (tam, tam), (0, 0, 0, 0))
    if ruta.exists():
        logo = Image.open(ruta).convert("RGB").resize((tam, tam))
        mascara = Image.new("L", (tam, tam), 0)
        ImageDraw.Draw(mascara).ellipse([2, 2, tam - 2, tam - 2], fill=255)
        salida.paste(logo, (0, 0), mascara)
        return salida
    d = ImageDraw.Draw(salida)
    d.ellipse([4, 4, tam - 4, tam - 4], outline=DORADO, width=8)
    return salida


LOGO = cargar_logo()


def fondo():
    """Fondo carbón con resplandor vino alto. Devuelve RGB 9:16."""
    img = Image.new("RGB", (ANCHO, ALTO), CARBON)
    d = ImageDraw.Draw(img, "RGBA")
    for r in range(640, 0, -40):
        alfa = int(48 * (1 - r / 640))
        d.ellipse([ANCHO / 2 - r, -r * 0.72, ANCHO / 2 + r, r * 0.72], fill=VINO + (alfa,))
    return img


FONDO = fondo()


def cabecera(img, d):
    """Logo v2, REOX LAB y pastilla de herramienta.

    Parámetros: imagen y dibujo. Sin retorno.
    """
    img.paste(LOGO, (52, 40), LOGO)
    texto(d, (188, 62), "REOX LAB", 58, BLANCO, "ExtraBold", "la")
    texto(d, (190, 128), "Ciencia y tecnología sin humo", 30, GRIS, "SemiBold", "la")
    d.rounded_rectangle([52, 178, 560, 236], 29, fill=VINO)
    texto(d, (306, 192), "Simulado con Python / NumPy", 31, BLANCO, "SemiBold")


def fase_en(t):
    """Fase del esqueleto §2.3 en el instante t (segundos).

    Devuelve gancho/referencia/cambio/codigo/bucle/contraste/
    veredicto/tarjeta.
    """
    for limite, nombre in [(3, "gancho"), (10, "referencia"), (20, "cambio"),
                           (24, "codigo"), (27, "bucle"), (36, "contraste"),
                           (42, "veredicto"), (45.1, "tarjeta")]:
        if t < limite:
            return nombre
    return "tarjeta"


def angulo_en(t):
    """Ángulo del punto en t: una vuelta cada 12 s, en grados.

    Parámetros: t en segundos. Devuelve grados entre 0 y 360.
    """
    return (30.0 + t * 30.0) % 360.0


def circulo_y_triangulo(d, theta, escala=1.0, etiqueta_hip="1 m"):
    """Círculo, triángulo rectángulo y catetos cos x / sin x.

    Parámetros: dibujo, theta en grados, escala visual del radio
    y etiqueta de la hipotenusa. Sin retorno. El punto gira y los
    catetos se reparten, pero la hipotenusa no cambia.
    """
    cx, cy, r = 540, 950, 360 * escala
    x, y = modelo.punto(theta)
    px, py = cx + r * x, cy - r * y
    d.line([cx - r - 40, cy, cx + r + 40, cy], fill=(70, 66, 70), width=3)
    d.line([cx, cy - r - 40, cx, cy + r + 40], fill=(70, 66, 70), width=3)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=GRIS, width=5)
    d.polygon([(cx, cy), (px, cy), (px, py)], fill=(128, 0, 30, 110))
    d.line([cx, cy, px, cy], fill=CIAN, width=10)
    d.line([px, cy, px, py], fill=ROSA, width=10)
    d.line([cx, cy, px, py], fill=DORADO, width=10)
    # Marca de ángulo recto en la esquina (px, cy)
    s = 34 if x >= 0 else -34
    s2 = -34 if y >= 0 else 34
    d.line([px - s, cy, px - s, cy + s2, px, cy + s2], fill=BLANCO, width=4)
    d.ellipse([px - 17, py - 17, px + 17, py + 17], fill=DORADO, outline=BLANCO, width=4)
    texto(d, ((cx + px) / 2, cy + (26 if y >= 0 else -78)), "cos x", 46, CIAN, "ExtraBold")
    texto(d, (px + (64 if x >= 0 else -64), (cy + py) / 2 - 28), "sin x", 46, ROSA, "ExtraBold")
    texto(d, ((cx + px) / 2 - 70, (cy + py) / 2 - 70), etiqueta_hip, 48, DORADO, "ExtraBold")
    texto(d, (cx + 58, cy - 64), "x", 44, BLANCO, "ExtraBold")


def barras_cuadrados(d, theta):
    """Barras apiladas cos²x + sin²x que siempre suman 1.

    Parámetros: dibujo y theta en grados. Sin retorno. Una cifra
    por plano: la suma total a la derecha de la barra.
    """
    x, y = modelo.punto(theta)
    x0, x1, y0, alto = 140, 800, 1370, 56
    d.rounded_rectangle([x0, y0, x0 + (x1 - x0) * x * x, y0 + alto], 12, fill=CIAN)
    d.rounded_rectangle([x0 + (x1 - x0) * x * x, y0, x1, y0 + alto], 12, fill=ROSA)
    texto(d, (x0, y0 + alto + 14), "cos²x", 36, CIAN, "ExtraBold", "la")
    texto(d, (x1, y0 + alto + 14), "sin²x", 36, ROSA, "ExtraBold", "ra")
    texto(d, (880, y0 - 6), "= 1", 56, DORADO, "ExtraBold", "la")


def panel(d):
    """Panel grande del experimento. Parámetro: dibujo."""
    d.rounded_rectangle([44, 500, 1036, 1460], 36, fill=PANEL, outline=(70, 62, 58), width=3)


def codigo_breve(d):
    """Fragmento clave de código a mitad del vídeo.

    Parámetros: dibujo. Sin retorno. Cuatro líneas grandes.
    """
    d.rounded_rectangle([92, 1120, 988, 1396], 24, fill=(16, 15, 20), outline=DORADO, width=3)
    lineas = ["x, y = cos(th), sin(th)  # m",
              "suma = x*x + y*y",
              "print(suma)  # 1,00 en 36 001 ángulos",
              "print(3*3 + 4*4)  # 25 = 5²"]
    for i, linea in enumerate(lineas):
        texto(d, (128, 1152 + i * 58), linea, 36, VERDE if i >= 2 else BLANCO, "SemiBold", "la")


def tarjeta(d):
    """Tarjeta final de suscripción, solo al final.

    Parámetros: dibujo. Sin retorno.
    """
    d.rounded_rectangle([110, 640, 970, 1240], 44, fill=VINO, outline=DORADO, width=5)
    texto(d, (540, 760), "REOX LAB", 92, BLANCO, "ExtraBold")
    texto(d, (540, 900), "Ciencia y tecnología", 56, BLANCO)
    texto(d, (540, 972), "sin humo", 56, DORADO)
    texto(d, (540, 1100), "@reoxlab", 64, BLANCO, "ExtraBold")
    texto(d, (540, 1330), "Suscríbete para la siguiente simulación", 38, GRIS, "SemiBold")


def fotograma(t):
    """Compone el fotograma completo en el instante t.

    Parámetros: t en segundos. Devuelve imagen RGB 1080×1920.
    """
    img = FONDO.copy(); d = ImageDraw.Draw(img, "RGBA")
    cabecera(img, d)
    fase = fase_en(t)
    theta = angulo_en(t)
    if fase == "gancho":
        texto(d, (540, 272), "¿Pitágoras vive", 76, BLANCO, "ExtraBold")
        texto(d, (540, 358), "en un círculo?", 76, DORADO, "ExtraBold")
        panel(d); circulo_y_triangulo(d, theta); barras_cuadrados(d, theta)
        texto(d, (540, 1520), "Promesa: girar el punto y medir", 48, BLANCO)
        texto(d, (540, 1592), "si la suma se mueve… o no", 48, CIAN)
    elif fase == "referencia":
        texto(d, (540, 272), "Radio 1 m: el punto es", 62, BLANCO, "ExtraBold")
        texto(d, (540, 352), "(cos x, sin x)", 66, DORADO, "ExtraBold")
        panel(d); circulo_y_triangulo(d, theta); barras_cuadrados(d, theta)
        texto(d, (540, 1520), "catetos cos x y sin x", 52, CIAN)
        texto(d, (540, 1600), "hipotenusa: el radio, 1 m", 42, GRIS, "SemiBold")
    elif fase == "cambio":
        texto(d, (540, 272), "Gira x: los catetos", 68, BLANCO, "ExtraBold")
        texto(d, (540, 352), "se reparten…", 68, DORADO, "ExtraBold")
        panel(d); circulo_y_triangulo(d, theta); barras_cuadrados(d, theta)
        texto(d, (540, 1520), "cos²x + sin²x = 1,00", 58, CIAN, "ExtraBold")
        texto(d, (540, 1604), "en cada ángulo, sin excepción", 42, GRIS, "SemiBold")
    elif fase == "codigo":
        texto(d, (540, 272), "Así se midió", 72, BLANCO, "ExtraBold")
        panel(d); circulo_y_triangulo(d, RES["angulo"], escala=0.62)
        codigo_breve(d)
        texto(d, (540, 1520), "Código completo en el repo", 42, GRIS, "SemiBold")
    elif fase == "bucle":
        texto(d, (540, 272), "¿Y si el radio", 76, BLANCO, "ExtraBold")
        texto(d, (540, 358), "no es 1 m?", 76, DORADO, "ExtraBold")
        panel(d); circulo_y_triangulo(d, theta); barras_cuadrados(d, theta)
        texto(d, (540, 1520), "Escalemos el triángulo…", 50, CIAN)
    elif fase == "contraste":
        if t < 30:
            texto(d, (540, 272), "x = 53,13°: 0,60 y 0,80", 62, BLANCO, "ExtraBold")
            panel(d); circulo_y_triangulo(d, RES["angulo"]); barras_cuadrados(d, RES["angulo"])
            texto(d, (540, 1506), "0,36 + 0,64 = 1,00", 72, DORADO, "ExtraBold")
            texto(d, (540, 1606), "los cuadrados de los catetos", 44, CIAN)
        elif t < 33:
            texto(d, (540, 272), "Escala ×5: 3-4-5", 72, BLANCO, "ExtraBold")
            panel(d); circulo_y_triangulo(d, RES["angulo"], etiqueta_hip="5 m")
            texto(d, (540, 1506), "9 + 16 = 25", 80, DORADO, "ExtraBold")
            texto(d, (540, 1606), "a² + b² = c², el de siempre", 44, CIAN)
        else:
            texto(d, (540, 272), "Escala ×10: 6-8-10", 72, BLANCO, "ExtraBold")
            panel(d); circulo_y_triangulo(d, RES["angulo"], etiqueta_hip="10 m")
            texto(d, (540, 1506), "36 + 64 = 100", 80, DORADO, "ExtraBold")
            texto(d, (540, 1606), "error en 36 001 ángulos: 2×10^-16", 42, CIAN)
    elif fase == "veredicto":
        texto(d, (540, 272), "La identidad es Pitágoras", 62, BLANCO, "ExtraBold")
        panel(d); circulo_y_triangulo(d, theta); barras_cuadrados(d, theta)
        texto(d, (540, 1506), "cos²x + sin²x = 1", 66, DORADO, "ExtraBold")
        texto(d, (540, 1606), "y al escalar: a² + b² = c²", 46, CIAN)
    else:
        tarjeta(d)
    if fase != "tarjeta":
        texto(d, (540, 1788), "Música clásica de dominio público, sintetizada en código", 29, GRIS, "SemiBold")
    return img


def main():
    """Renderiza 45,0 s y la portada t=30 s con ffmpeg.

    Sin parámetros. Sin retorno; escribe MP4 y PNG junto al script.
    """
    total = int(DURACION * FPS)
    cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{ANCHO}x{ALTO}", "-r", str(FPS), "-i", "-",
           "-i", str(MUSICA), "-t", "45.0", "-c:v", "libx264",
           "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium",
           "-c:a", "aac", "-b:a", "192k", "-shortest", str(SALIDA)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(total):
        proc.stdin.write(fotograma(i / FPS).tobytes())
    proc.stdin.close(); proc.wait()
    fotograma(30.0).save(PORTADA)
    print(SALIDA, PORTADA)


if __name__ == "__main__":
    main()
