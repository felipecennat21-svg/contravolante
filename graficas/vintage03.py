import sys; sys.path.insert(0, "/home/claude/repo/graficas")
from estilo import *
from matplotlib.patches import Polygon, FancyArrowPatch, Rectangle

fig, _ = nueva_figura("El doble difusor de 2009, en un esquema", "Vista lateral de la trasera del fondo plano (no a escala). El aire acelerado bajo el coche es carga aerodinámica", ejes=False)

def panel(x0, titulo, sub, doble):
    ax = fig.add_axes([x0, 0.17, 0.43, 0.58]); ax.set_xlim(0, 10); ax.set_ylim(0, 7); ax.axis("off")
    ax.text(0, 6.75, titulo, fontsize=21, fontweight="semibold", color=AMARILLO if doble else TXT, va="top")
    ax.text(0, 6.15, sub, fontsize=14, color=GRIS, va="top")
    # suelo de la pista
    ax.plot([0, 10], [0.6, 0.6], color=LINEA, lw=3)
    ax.text(9.9, 0.25, "pista", fontsize=12, color=GRIS, ha="right")
    # fondo plano (plano de referencia) y plano escalonado
    ax.add_patch(Rectangle((0, 1.2), 5.2, 0.35, fc="#3a424d", ec="none"))
    ax.text(0.2, 1.65, "fondo plano", fontsize=12.5, color=GRIS)
    # caja de cambios / carrocería encima
    ax.add_patch(Rectangle((0, 2.5), 6.6, 1.3, fc=SURF, ec=LINEA))
    ax.text(0.2, 3.05, "caja de cambios y carrocería", fontsize=12.5, color=GRIS)
    # difusor principal: rampa
    ax.add_patch(Polygon([[5.2, 1.2], [5.2, 1.55], [8.4, 2.35], [8.4, 2.0]], fc=AZUL, ec="none"))
    ax.text(7.0, 1.25, "difusor\nprincipal", fontsize=12.5, color=AZUL, ha="center", va="top")
    # flujo bajo
    ax.add_patch(FancyArrowPatch((0.3, 0.9), (8.8, 1.55), connectionstyle="arc3,rad=-0.08", arrowstyle="-|>", mutation_scale=18, color=TXT, lw=2))
    if doble:
        # agujero en el plano escalonado y segundo piso
        ax.add_patch(Rectangle((4.6, 1.55), 0.6, 0.95, fc=BG, ec=AMARILLO, lw=1.5, ls="--"))
        ax.add_patch(Polygon([[5.2, 2.25], [5.2, 2.5], [8.6, 3.5], [8.6, 3.15]], fc=AMARILLO, ec="none"))
        ax.add_patch(FancyArrowPatch((2.0, 1.0), (4.9, 2.05), connectionstyle="arc3,rad=0.25", arrowstyle="-|>", mutation_scale=16, color=AMARILLO, lw=2))
        ax.add_patch(FancyArrowPatch((4.9, 2.05), (9.0, 3.45), connectionstyle="arc3,rad=-0.05", arrowstyle="-|>", mutation_scale=18, color=AMARILLO, lw=2.2))
        ax.text(3.0, 5.35, "1 · hueco legal en la zona del escalón", fontsize=13.5, color=AMARILLO)
        ax.text(3.0, 4.85, "2 · segundo difusor, encima del principal", fontsize=13.5, color=AMARILLO)
        ax.text(3.0, 4.35, "3 · más aire extraído = más carga atrás", fontsize=13.5, color=AMARILLO)
    else:
        ax.text(3.0, 5.35, "Un solo canal de salida, con la altura", fontsize=13.5, color=TXT)
        ax.text(3.0, 4.85, "limitada por el reglamento de 2009", fontsize=13.5, color=TXT)

panel(0.05, "Lo que esperaba la FIA", "Difusor de un piso, más pequeño que el de 2008", False)
panel(0.52, "Brawn, Toyota y Williams", "Un segundo piso por encima, alimentado por un hueco", True)
cerrar(fig, "/home/claude/repo/graficas/vintage/vintage03.png", fuente="Tribunal de Apelación FIA (14 abr 2009), Motorsport.com (Piola), Autosport")
