"""Gráfica: % de duelos de clasificación ganados por Alonso contra cada compañero (2001-2026).
Datos: F1DB (cálculo propio), contrastado con BigDataF1. 9 dic 2026.
Uso: cd graficas && python alonso_vs_companeros.py"""
import sys; sys.path.insert(0, ".")
from estilo import *
D = [("Marques", "2001", 12, 1), ("Yoong", "2001", 3, 0), ("Trulli", "2003-04", 15, 16), ("Villeneuve", "2004", 2, 1),
     ("Fisichella", "2005-06", 26, 11), ("Hamilton", "2007", 8, 9), ("Piquet Jr.", "2008-09", 27, 1), ("Grosjean", "2009", 7, 0),
     ("Massa", "2010-13", 58, 19), ("Räikkönen", "2014", 16, 3), ("Button", "2015-16", 25, 13), ("Vandoorne", "2017-18", 37, 3),
     ("Ocon", "2021-22", 23, 21), ("Stroll", "2023-26", 83, 10)]
fig, ax = nueva_figura("Alonso contra sus 14 compañeros: solo dos le ganan a una vuelta",
                       "% de duelos de clasificación ganados por Alonso (2001-2026). Por debajo del 50 %: Trulli y Hamilton. Total: 342-108")
ax.set_position([0.205, 0.14, 0.70, 0.67])
n = len(D); ys = list(range(n))[::-1]
for y, (nm, yr, a, t) in zip(ys, D):
    p = 100 * a / (a + t); pr = int(p + 0.5)
    ax.barh(y, p, height=0.66, color=AMARILLO)
    if p < 50:
        ax.text(p - 1.2, y, f"{pr} %", va="center", ha="right", fontsize=15, color=BG, fontweight="semibold")
        ax.text(51.5, y, f"({a}-{t})", va="center", fontsize=15, color=TXT)
    else:
        ax.text(p + 1.2, y, f"{pr} %  ({a}-{t})", va="center", fontsize=15, color=TXT)
    ax.text(-1.5, y, nm, va="center", ha="right", fontsize=17, color=TXT, fontweight="semibold")
for y, (nm, yr, a, t) in zip(ys, D):
    ax.annotate(yr, xy=(0, y), xytext=(-150, 0), textcoords="offset points", va="center", ha="left", fontsize=13, color=GRIS)
ax.axvline(50, color=GRIS, ls="--", lw=1.2)
ax.set_xlim(0, 112); ax.set_ylim(-0.6, n - 0.2)
ax.set_xticks([0, 25, 50, 75, 100]); ax.set_xticklabels(["0 %", "25 %", "50 %", "75 %", "100 %"], fontsize=13)
ax.set_yticks([]); ax.spines["left"].set_visible(False)
cerrar(fig, "cola/alonso_vs_companeros.png", fuente="F1DB (cálculo propio), contrastado con BigDataF1")
