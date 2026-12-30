import sys; sys.path.insert(0, '.')
from estilo import *
fig, _ = nueva_figura("Ben Sulayem, sobre Catar y Abu Dabi", "Lo que contó el presidente de la FIA a The National (28 dic 2026)", ejes=False)
fig.text(0.05, 0.70, "«Si no venís, lo entiendo, tendré que dar\nla superlicencia al piloto reserva o al de F2»",
         fontsize=40, color=TXT, fontweight="semibold", va="top", linespacing=1.35)
fig.text(0.05, 0.47, "«Y de repente todo cambia. Nadie quiere perder su puesto»",
         fontsize=30, color=AMARILLO, fontweight="semibold", va="top")
items = [("22", "cartas personales a los pilotos"), ("2", "GP de Oriente Medio cancelados\nantes, por la guerra de Irán"), ("Imola", "era el plan B para el final")]
for i,(n,t) in enumerate(items):
    x = 0.05 + i*0.31
    fig.text(x, 0.33, n, fontsize=46, color=AZUL, fontweight="bold", va="top")
    fig.text(x, 0.215, t, fontsize=17, color=GRIS, va="top", linespacing=1.35)
cerrar(fig, "fia_3012.png", fuente="The National vía RaceFans (traducción propia)")
