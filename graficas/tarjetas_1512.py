import sys; sys.path.insert(0, "/home/claude/repo/graficas")
from estilo import *
from matplotlib.patches import FancyBboxPatch, Rectangle
import textwrap

# ---------- 1. Asaki ----------
fig, _ = nueva_figura("", None, ejes=False)
fig.text(0.05, 0.93, "HONDA · LA VOZ DE SU EXJEFE DE MOTOR", fontsize=17, color=AMARILLO, fontweight="semibold", va="top")
fig.text(0.05, 0.875, "«Siento incluso la posibilidad de que Honda\nse vea obligada a dejar la F1»", fontsize=36, fontweight="semibold", color=TXT, va="top", linespacing=1.15)
fig.text(0.05, 0.715, "Yasuaki Asaki, director del motor Honda campeón del mundo en 2021 · columna en web Sportiva (Japón), 15 dic 2026",
         fontsize=16, color=GRIS, va="top")
citas = [
 ("LA PENDIENTE", "«Este año la curva de crecimiento de Honda parecía casi plana. Con pendiente cero la distancia puede crecer, pero nunca alcanzas a Mercedes.»"),
 ("EL CONTRATO", "«Creo que en Aston Martin ya se discute en secreto qué hacer con Honda si 2027 vuelve a salir mal, incluida la rescisión del contrato.»"),
 ("EL PLAZO", "«Si 2027 tampoco da resultados, en 2028, el tercer año, el debate sobre el motor irá en serio. No queda mucho tiempo.»"),
]
y = 0.635
for et, c in citas:
    fig.patches.append(Rectangle((0.05, y-0.14), 0.005, 0.14, transform=fig.transFigure, color=AMARILLO))
    fig.text(0.068, y-0.005, et, fontsize=14, color=AMARILLO, fontweight="semibold", va="top")
    fig.text(0.068, y-0.04, textwrap.fill(c, 66), fontsize=17.5, color=TXT, va="top", linespacing=1.3)
    y -= 0.178
# datos a la derecha
x0 = 0.66
fig.patches.append(FancyBboxPatch((x0, 0.15), 0.29, 0.50, boxstyle="round,pad=0,rounding_size=0.012", transform=fig.transFigure, fc=SURF, ec=LINEA))
fig.text(x0+0.025, 0.625, "ASTON MARTIN-HONDA EN 2026", fontsize=14, color=GRIS, fontweight="semibold", va="top")
datos = [("10.º", "de 11 en constructores"), ("7", "puntos en 23 carreras"), ("8.º", "mejor puesto (Sepang)")]
yy = 0.565
for big, small in datos:
    fig.text(x0+0.025, yy, big, fontsize=46, color=AMARILLO, fontweight="semibold", va="top")
    fig.text(x0+0.125, yy-0.035, small, fontsize=17, color=TXT, va="top")
    yy -= 0.11
fig.text(x0+0.025, 0.17, "Es su opinión, no un anuncio:\nni Honda ni Aston Martin lo han dicho.", fontsize=14, color=GRIS, va="bottom", linespacing=1.3)
cerrar(fig, "/home/claude/repo/graficas/cola/asaki_honda_1512.png", fuente="web Sportiva (traducción propia del japonés) y Formula1.com")

# ---------- 2. Vasseur en números ----------
import numpy as np
fig, ax = nueva_figura("Vasseur en Ferrari: 4 años, 51 podios, 8 victorias y ningún título",
                       "Podios por temporada; encima, victorias, poles y puesto final en constructores")
anios = ["2023", "2024", "2025", "2026"]
podios = [9, 22, 7, 13]; vic = [1, 5, 0, 2]; poles = [6, 3, 1, 1]; pos = ["3.º", "2.º", "4.º", "2.º"]
x = np.arange(4)
cols = [AZUL, AMARILLO, AZUL, AZUL]
ax.bar(x, podios, width=0.56, color=cols, zorder=3)
ax.set_ylim(0, 33); ax.set_xlim(-0.6, 3.6)
ax.set_xticks(x); ax.set_xticklabels(anios, fontsize=22, color=TXT)
ax.set_yticks([]); ax.grid(False)
for s in ("left",): ax.spines[s].set_visible(False)
for i in x:
    ax.text(i, podios[i]-0.8, str(podios[i]), ha="center", va="top", fontsize=40, fontweight="semibold", color=BG, zorder=4)
    ax.text(i, podios[i]+1.0, f"{vic[i]} {'victoria' if vic[i]==1 else 'victorias'} · {poles[i]} {'pole' if poles[i]==1 else 'poles'}",
            ha="center", va="bottom", fontsize=17, color=TXT)
    ax.text(i, podios[i]+3.6, f"{pos[i]} en constructores", ha="center", va="bottom", fontsize=17, color=AMARILLO if pos[i]=="2.º" else GRIS, fontweight="semibold")
ax.text(3.55, 31.5, "Último título de constructores: 2008\nRelevo: Vigna, interino; el nuevo jefe,\nantes de Baréin (12-14 de marzo)", ha="right", va="top", fontsize=15, color=GRIS, linespacing=1.35)
cerrar(fig, "/home/claude/repo/graficas/cola/vasseur_numeros_1512.png", fuente="Formula1.com (14 dic 2026)")
