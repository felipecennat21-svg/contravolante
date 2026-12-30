import sys; sys.path.insert(0, '.')
from estilo import *
# (piloto, puesto votación jefes, puesto Mundial) - F1.com 29 dic 2026 y clasificación final F1.com
d = [("Verstappen",1,2),("Antonelli",2,1),("Norris",3,4),("Hamilton",4,5),("Lawson",5,9),
     ("Russell",6,3),("Alonso",7,18),("Leclerc",8,6),("Hadjar",9,8),("Gasly",10,10)]
fig, ax = nueva_figura("Los jefes de equipo ponen a Alonso 7.º. El Mundial, 18.º",
    "Votación anual de los 11 jefes de equipo (F1.com, 29 dic) frente a la clasificación final de 2026", ejes=False)
ax = fig.add_axes([0.05, 0.12, 0.90, 0.68]); ax.axis("off")
ax.set_xlim(0, 10); ax.set_ylim(19.2, -0.4)
xl, xr = 3.2, 6.8
ax.text(xl, 0.25, "VOTO DE LOS JEFES", ha="center", fontsize=15, color=GRIS, fontweight="semibold")
ax.text(xr, 0.25, "MUNDIAL 2026", ha="center", fontsize=15, color=GRIS, fontweight="semibold")
for n,j,m in d:
    alo = n=="Alonso"
    c = AMARILLO if alo else "#4a5560"
    lw = 4 if alo else 2
    ax.plot([xl, xr], [j+0.9, m+0.9], color=c, lw=lw, zorder=3 if alo else 2, solid_capstyle="round")
    for x,p in ((xl,j),(xr,m)):
        ax.scatter([x],[p+0.9], s=150 if alo else 70, color=AMARILLO if alo else AZUL, zorder=4)
    col = AMARILLO if alo else TXT
    ax.text(xl-0.25, j+0.9, f"{j}.º  {n}", ha="right", va="center", fontsize=19 if alo else 16, color=col, fontweight="semibold" if alo else "normal")
    ax.text(xr+0.25, m+0.9, f"{m}.º  {n}", ha="left", va="center", fontsize=19 if alo else 16, color=col, fontweight="semibold" if alo else "normal")
ax.text(9.95, 12.3, "11 puestos", ha="right", fontsize=34, color=AMARILLO, fontweight="bold")
ax.text(9.95, 13.6, "de diferencia: el mayor salto\nentre voto y Mundial del top 10", ha="right", va="top", fontsize=15, color=GRIS, linespacing=1.4)
ax.text(9.95, 16.4, "7 puntos y 9 abandonos\nen 23 carreras", ha="right", va="top", fontsize=15, color=GRIS, linespacing=1.4)
cerrar(fig, "jefes_3012.png", fuente="Formula1.com")
