import sys; sys.path.insert(0,'.')
sys.path.insert(0, "graficas")
from estilo import *
from matplotlib.patches import FancyBboxPatch, Rectangle, Polygon, FancyArrowPatch, Circle
import numpy as np
fig,_=nueva_figura("El arma secreta del Renault de Alonso","Amortiguador de masas, 2005-2006: un peso con muelles escondido en el morro",ejes=False)
ax=fig.add_axes([0.04,0.13,0.56,0.68]); ax.set_xlim(0,100); ax.set_ylim(0,60); ax.axis('off')
# suelo y piano
ax.plot([0,100],[8,8],color=LINEA,lw=2)
for i,x in enumerate(np.arange(8,36,4)):
    ax.add_patch(Rectangle((x,8),4,1.6,fc=("#c8102e" if i%2==0 else TXT),ec='none',alpha=.85))
ax.text(21,4.2,"piano: golpe hacia arriba",color=GRIS,fontsize=14,ha='center')
# morro (cuña)
ax.add_patch(Polygon([[4,20],[46,30],[70,44],[96,46],[96,16],[70,14],[4,17]],closed=True,fc=SURF,ec=GRIS,lw=2.2,joinstyle='round'))
# alerón delantero
ax.add_patch(Rectangle((2,11.5),40,2.2,fc=SURF,ec=GRIS,lw=2))
# rueda
ax.add_patch(Circle((84,12),9.5,fc=BG,ec="#5a6572",lw=3)); ax.add_patch(Circle((84,12),3,fc='none',ec=LINEA,lw=2))
# carcasa del amortiguador (vertical)
ax.add_patch(FancyBboxPatch((49,15.5),10,26,boxstyle="round,pad=0.3,rounding_size=1.2",fc=BG,ec=TXT,lw=2,ls=(0,(4,3))))
def muelle(y0,y1,x,n=6):
    ys=np.linspace(y0,y1,n*2+1); xs=[x+(2.6 if i%2 else -2.6) for i in range(len(ys))]; xs[0]=xs[-1]=x
    ax.plot(xs,ys,color=AZUL,lw=2.4)
ax.plot([49.6,58.4],[41,41],color=TXT,lw=2); ax.plot([49.6,58.4],[16,16],color=TXT,lw=2)
muelle(16,24.5,54); muelle(32.5,41,54)
ax.add_patch(FancyBboxPatch((49.8,24.6),8.4,7.8,boxstyle="round,pad=0.2,rounding_size=0.8",fc=AMARILLO,ec='none'))
ax.text(54,28.5,"5-10\nkg",color=BG,fontsize=13,fontweight='bold',ha='center',va='center',linespacing=1.0)
ax.add_patch(FancyArrowPatch((62,28.5),(62,36),arrowstyle='-|>',mutation_scale=20,color=AMARILLO,lw=2.6))
ax.add_patch(FancyArrowPatch((62,28.5),(62,21),arrowstyle='-|>',mutation_scale=20,color=AMARILLO,lw=2.6))
ax.text(4,44,"El peso oscila a contratiempo\ndel chasis y absorbe el rebote",color=TXT,fontsize=15,va='center')
ax.text(4,36.5,"Carcasa sellada, dos muelles\ny fluido de amortiguación",color=GRIS,fontsize=12.5,va='center')
ax.add_patch(FancyArrowPatch((21,12.5),(21,19),arrowstyle='-|>',mutation_scale=18,color=AZUL,lw=2.2))
ax.text(4,54,"MORRO DEL RENAULT (esquema, no a escala)",color=GRIS,fontsize=13)
ax.plot([36,48.5],[44,36],color=GRIS,lw=1.2,ls=':')
# columna derecha: datos
x=0.64
def bloque(y,num,lab,col=TXT):
    fig.text(x,y,num,fontsize=44,fontweight='semibold',color=col,va='top')
    fig.text(x,y-0.085,lab,fontsize=16,color=GRIS,va='top',linespacing=1.35)
bloque(0.80,"0,3 s","por vuelta perdía Renault sin él, según el equipo",AMARILLO)
bloque(0.60,"22 ago 2006","el Tribunal de Apelación de la FIA lo declara\nilegal (artículo 3.15: pieza aerodinámica móvil)")
bloque(0.38,"134-121","Alonso, bicampeón igualmente: 13 puntos\nsobre Schumacher; Renault gana por 5 puntos")
cerrar(fig,"vintage02.png",fuente="Tribunal de Apelación FIA, The Race, Autosport, Wikipedia")
