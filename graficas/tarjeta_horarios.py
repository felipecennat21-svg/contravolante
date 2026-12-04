"""Tarjeta de horarios de un fin de semana, en hora peninsular. Edita SESIONES y TITULO."""
from estilo import *

TITULO = "Abu Dabi 2026: así es el fin de semana"
SUB = "Última carrera de la temporada · horario peninsular (Madrid)"
SESIONES = [  # (día, sesión, hora Madrid, destacada)
    ("Viernes", "Libres 1", "10:30", False),
    ("Viernes", "Libres 2", "14:00", False),
    ("Sábado", "Libres 3", "11:30", False),
    ("Sábado", "Clasificación", "15:00", True),
    ("Domingo", "Carrera · 58 vueltas", "14:00", True),
]

fig, _ = nueva_figura(TITULO, SUB, ejes=False)
y0, paso = 0.70, 0.105
for i, (dia, ses, hora, dest) in enumerate(SESIONES):
    y = y0 - i * paso
    col = AMARILLO if dest else TXT
    fig.patches.append(plt.Rectangle((0.05, y - 0.045), 0.90, 0.09, transform=fig.transFigure,
                                     fc=SURF, ec=(AMARILLO if dest else LINEA), lw=2 if dest else 1))
    fig.text(0.075, y, dia.upper(), fontsize=18, color=GRIS, va="center", fontweight="semibold")
    fig.text(0.24, y, ses, fontsize=28, color=col, va="center", fontweight="semibold" if dest else "normal")
    fig.text(0.92, y, hora, fontsize=34, color=col, va="center", ha="right", fontweight="semibold")
cerrar(fig, "tarjeta_horarios.png", fuente="Formula1.com y The Race (hora local +4, convertida)")
