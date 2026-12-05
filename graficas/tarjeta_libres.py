"""Gráfica de unos libres: top 10 por diferencia al mejor + Alonso resaltado.
Uso: python tarjeta_libres.py  (edita DATOS). Barras = diferencia en segundos (0 = mejor)."""
from estilo import *

SESION = "Libres 3"
TITULO = "Libres 3 en Abu Dabi: Norris repite y Alonso queda 19.º"
SUB = "Diferencia con el mejor tiempo (s) · mejor: Norris, 1:24.902"
DATOS = [  # (pos, piloto, diferencia s)
    (1, "Norris", 0.000), (2, "Russell", 0.160), (3, "Piastri", 0.202),
    (4, "Verstappen", 0.253), (5, "Antonelli", 0.394), (6, "Hadjar", 0.442),
    (7, "Hamilton", 0.463), (8, "Leclerc", 0.570), (9, "Lindblad", 0.729),
    (10, "Bortoleto", 0.844), (19, "Alonso", 2.182),
]
fig, ax = nueva_figura(TITULO, SUB)
n = len(DATOS)
for i, (pos, nom, gap) in enumerate(DATOS):
    y = n - 1 - i
    col = AMARILLO if nom == "Alonso" else AZUL
    ax.barh(y, max(gap, 0.012), color=col, height=0.62)
    ax.text(-0.04, y, f"{pos}. {nom}", ha="right", va="center", fontsize=17,
            color=AMARILLO if nom == "Alonso" else TXT,
            fontweight="semibold" if nom == "Alonso" else "normal")
    ax.text(gap + 0.04, y, "mejor" if gap == 0 else f"+{gap:.3f}".replace(".", ","),
            va="center", fontsize=16, color=col)
ax.set_xlim(0, 2.6); ax.set_ylim(-0.6, n - 0.4)
ax.set_yticks([]); ax.set_xlabel("segundos respecto al mejor tiempo", fontsize=14)
ax.spines["left"].set_visible(False)
ax.set_position([0.20, 0.14, 0.75, 0.64])
ax.set_xticks([0,0.5,1,1.5,2,2.5]); ax.set_xticklabels(['0','0,5','1','1,5','2','2,5'])
cerrar(fig, "libres.png", fuente="Formula1.com (resultados oficiales de la sesión)")
