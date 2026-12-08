"""Gráfica del test de postemporada de Abu Dabi (8 dic 2026). Uso: python3 graficas/test_abudabi_2026.py (desde la raíz del repo)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estilo import *
from matplotlib.patches import FancyBboxPatch
rows = [  # pos, piloto, equipo, tiempo, vueltas
(1,"Isack Hadjar","Red Bull","1:24.870",113),(2,"Lando Norris","McLaren","1:25.452",73),
(3,"Frederik Vesti","Mercedes","1:25.476",122),(4,"Ayumu Iwasa","Red Bull","1:25.506",104),
(5,"Oscar Piastri","McLaren","1:25.568",75),(6,"Gabriele Mini","Alpine","1:25.787",115),
(7,"Freddie Slater","Audi","1:26.017",134),(8,"Rafael Câmara","Haas","1:26.101",107),
(9,"Alex Albon","Williams","1:26.197",69),(10,"Franco Colapinto","Alpine","1:26.261",117),
(22,"Lance Stroll","Aston Martin","1:27.632",47),(24,"Mari Boya","Aston Martin","1:28.437",122),
(26,"Jak Crawford","Aston Martin","1:29.406",86)]
def s(t): m,r=t.split(":"); return int(m)*60+float(r)
best=s(rows[0][3])
fig,_=nueva_figura("Boya debuta con 122 vueltas: 24.º de 27 en el test",
  "Test de Abu Dabi · 8 dic 2026 · diferencia con el mejor tiempo (Hadjar, 1:24.870) · top 10 y Aston Martin",ejes=False)
ax=fig.add_axes([0.05,0.15,0.90,0.66]); ax.axis("off")
n=len(rows); ys=[]; y=0
for i,r in enumerate(rows):
    if i==10: y+=0.9
    ys.append(y); y+=1
ymax=y
X0, X1 = 0.30, 0.86   # zona de barras (fracción del eje)
ax.set_xlim(0,1); ax.set_ylim(ymax-0.2,-0.9)
maxgap=5.6
# rejilla y escala
for g in range(0,6):
    x=X0+(X1-X0)*g/maxgap
    ax.plot([x,x],[-0.45,ymax-0.45],color=LINEA,lw=1,zorder=0)
    ax.text(x,-0.75,("0" if g==0 else f"+{g} s"),ha="center",va="center",fontsize=13,color=GRIS)
ax.text(0.965,-0.75,"vueltas",ha="right",va="center",fontsize=13,color=GRIS)
for (pos,pil,eq,t,v),yy in zip(rows,ys):
    am = eq=="Aston Martin"; c = AMARILLO if am else AZUL
    gap=s(t)-best
    if am:
        ax.add_patch(FancyBboxPatch((0.0,yy-0.46),1.0,0.92,boxstyle="round,pad=0,rounding_size=0.008",
            fc="#1d1a10",ec="none",zorder=0))
    ax.text(0.012,yy,f"{pos}.º",ha="left",va="center",fontsize=16,color=GRIS,fontweight="medium")
    ax.text(0.058,yy,pil,ha="left",va="center",fontsize=18,color=TXT,fontweight="semibold" if am else "regular")
    ax.text(0.205,yy,eq,ha="left",va="center",fontsize=14,color=(AMARILLO if am else GRIS))
    w=(X1-X0)*gap/maxgap
    ax.barh(yy,max(w,0.002),left=X0,height=0.62,color=c,alpha=1 if am else 0.85,zorder=2)
    lab = t if gap==0 else ("+"+f"{gap:.3f}".replace(".",","))+"  ·  "+t
    ax.text(X0+w+0.008,yy,lab,ha="left",va="center",fontsize=15,color=TXT,zorder=3)
    ax.text(0.965,yy,str(v),ha="right",va="center",fontsize=16,color=(AMARILLO if am else TXT),fontweight="medium")
ax.text(0.5,(ys[9]+ys[10])/2,"· · ·",ha="center",va="center",fontsize=16,color=GRIS)
fig.text(0.05,0.115,"Ojo: en un test los tiempos dicen poco (cada equipo con su programa, gomas y combustible).",
         fontsize=14,color=GRIS,style="italic")
cerrar(fig,os.path.join(os.path.dirname(os.path.abspath(__file__)),"cola","test_abudabi_2026.png"),fuente="Crash.net, RacingNews365 y Formula Scout")
