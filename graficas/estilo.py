"""Estilo común de las gráficas de Contravolante (1600x900, fondo oscuro, Fira Sans).

Uso:
    from estilo import *
    fig, ax = nueva_figura("Título", "Subtítulo")
    ...
    cerrar(fig, "salida.png", fuente="Formula1.com")
Reglas: ejes desde cero en barras, etiquetas directas, amarillo = Alonso/protagonista,
azul = resto, un solo mensaje por gráfica, pie con marca y fuente.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
import glob

BG, SURF, TXT, GRIS, AMARILLO, AZUL = "#0e1115", "#14181d", "#ece8df", "#9aa3ad", "#ffb81c", "#338ced"
LINEA = "#262c34"

for f in glob.glob("/usr/share/fonts/truetype/google-fonts/ofl/firasans/FiraSans-*.ttf"):
    fm.fontManager.addfont(f)
plt.rcParams.update({
    "font.family": "Fira Sans", "text.color": TXT, "axes.labelcolor": GRIS,
    "xtick.color": GRIS, "ytick.color": GRIS, "figure.facecolor": BG,
    "axes.facecolor": BG, "savefig.facecolor": BG, "axes.edgecolor": LINEA,
})

def nueva_figura(titulo, subtitulo=None, ejes=True):
    fig = plt.figure(figsize=(16, 9), dpi=100)
    fig.text(0.05, 0.925, titulo, fontsize=34, fontweight="semibold", color=TXT, va="top")
    if subtitulo:
        fig.text(0.05, 0.855, subtitulo, fontsize=19, color=GRIS, va="top")
    ax = fig.add_axes([0.05, 0.14, 0.90, 0.64]) if ejes else None
    if ax:
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        ax.grid(axis="x", color=LINEA, linewidth=1)
        ax.set_axisbelow(True)
    return fig, ax

def cerrar(fig, ruta, fuente="Formula1.com"):
    # Marca: rueda en C amarilla con flecha azul (como el logo de la web) y pie
    from matplotlib.patches import Wedge, Polygon
    m = fig.add_axes([0.045, 0.022, 0.03, 0.0533])
    m.set_xlim(-1.2, 1.2); m.set_ylim(-1.2, 1.2); m.axis("off")
    m.add_patch(Wedge((0, 0), 1.0, 38, 322, width=0.34, fc=AMARILLO, ec="none"))
    m.add_patch(Polygon([[0.62, 0.0], [0.05, 0.38], [0.05, -0.38]], fc=AZUL, ec="none"))
    fig.text(0.082, 0.047, "CONTRAVOLANTE", fontsize=15, fontweight="semibold",
             color=TXT, va="center")
    fig.text(0.95, 0.047, f"contravolante.vercel.app · Fuente: {fuente}",
             fontsize=13, color=GRIS, va="center", ha="right")
    fig.savefig(ruta, dpi=100)
    plt.close(fig)
