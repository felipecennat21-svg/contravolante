"""Telemetría estilo Contravolante con FastF1 (se ejecuta en GitHub Actions).

Uso:
    python graficas/telemetria.py --anio 2026 --gp "Abu Dhabi" --sesion Q --piloto ALO [--rival auto]

Sesiones: FP1, FP2, FP3, SQ, S, Q, R (y tests con --test N --dia D).
Rival 'auto': en clasificación, el de la pole; en carrera, el ganador; en libres, el más rápido.
Salida: graficas/salida/<anio>-<gp>-<sesion>/ con traza.png, sectores.png, punta.png,
mapa.png, ritmo.png (solo carrera/sprint) y datos.json con las cifras para redactar los tweets.
Fuente de los datos: F1 Live Timing vía FastF1. Las cifras oficiales (posiciones, puntos) se
contrastan siempre con formula1.com antes de publicar.
"""
import argparse, json, os, re, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estilo import *  # noqa: F401,F403  (BG, TXT, GRIS, AMARILLO, AZUL, LINEA, nueva_figura, cerrar)
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
import fastf1

FUENTE = "F1 Live Timing vía FastF1"
NOMBRE_SES = {"FP1": "Libres 1", "FP2": "Libres 2", "FP3": "Libres 3", "Q": "Clasificación",
              "SQ": "Clasificación Sprint", "S": "Sprint", "R": "Carrera"}


def seg(td):
    return None if td is None or str(td) == "NaT" else round(td.total_seconds(), 3)


def fmt_vuelta(s):
    m, r = divmod(s, 60)
    return f"{int(m)}:{r:06.3f}"


def coma(x, dec=3):
    return f"{x:.{dec}f}".replace(".", ",")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--anio", type=int, required=True)
    p.add_argument("--gp", default="")
    p.add_argument("--sesion", default="Q")
    p.add_argument("--piloto", default="ALO")
    p.add_argument("--rival", default="auto")
    p.add_argument("--test", type=int, default=0, help="número de test de pretemporada (1, 2...)")
    p.add_argument("--dia", type=int, default=1, help="día del test")
    a = p.parse_args()

    os.makedirs("cache_fastf1", exist_ok=True)
    fastf1.Cache.enable_cache("cache_fastf1")
    if a.test:
        ses = fastf1.get_testing_session(a.anio, a.test, a.dia)
        etiqueta = f"Test {a.test} · día {a.dia}"
        clave = f"{a.anio}-test{a.test}-dia{a.dia}"
    else:
        ses = fastf1.get_session(a.anio, a.gp, a.sesion)
        etiqueta = NOMBRE_SES.get(a.sesion.upper(), a.sesion)
        clave = f"{a.anio}-{re.sub(r'[^a-z0-9]+', '-', ses.event['EventName'].lower()).strip('-')}-{a.sesion.lower()}"
    ses.load(laps=True, telemetry=True, weather=False, messages=False)
    gp = ses.event["EventName"]
    out = os.path.join("graficas", "salida", clave)
    os.makedirs(out, exist_ok=True)

    laps = ses.laps
    piloto = a.piloto.upper()
    rival = a.rival.upper()
    es_carrera = (not a.test) and a.sesion.upper() in ("R", "S")
    if rival == "AUTO":
        res = ses.results.sort_values("Position") if len(ses.results) else None
        if res is not None and res["Position"].notna().any() and not a.test and a.sesion.upper() in ("Q", "SQ", "R", "S"):
            rival = res.iloc[0]["Abbreviation"]
        else:
            rival = laps.pick_quicklaps().pick_fastest()["Driver"]
        if rival == piloto:  # si el protagonista es el mejor, contra el segundo
            orden = laps.groupby("Driver")["LapTime"].min().sort_values()
            rival = [d for d in orden.index if d != piloto][0]

    vp = laps.pick_drivers(piloto).pick_fastest()
    vr = laps.pick_drivers(rival).pick_fastest()
    if vp is None or vr is None or str(vp["LapTime"]) == "NaT":
        sys.exit(f"Sin vuelta válida para {piloto} o {rival}")
    tp, tr = vp.get_car_data().add_distance(), vr.get_car_data().add_distance()
    t_p, t_r = seg(vp["LapTime"]), seg(vr["LapTime"])
    gap = round(t_p - t_r, 3)
    try:
        curvas = ses.get_circuit_info().corners
    except Exception:
        curvas = None

    datos = {"gp": gp, "anio": a.anio, "sesion": etiqueta, "piloto": piloto, "rival": rival,
             "vuelta_piloto": fmt_vuelta(t_p), "vuelta_rival": fmt_vuelta(t_r), "diferencia_s": gap,
             "fuente": FUENTE}

    # 1) Traza de velocidad
    fig, ax = nueva_figura(f"{piloto} contra {rival}: {coma(abs(gap))} s {'perdidos' if gap > 0 else 'ganados'} en una vuelta",
                           f"{gp} {a.anio} · {etiqueta} · mejor vuelta de cada uno ({fmt_vuelta(t_p)} y {fmt_vuelta(t_r)})")
    ax.plot(tr["Distance"], tr["Speed"], color=AZUL, lw=2.2, label=rival)
    ax.plot(tp["Distance"], tp["Speed"], color=AMARILLO, lw=2.6, label=piloto)
    ax.set_ylim(0, max(tp["Speed"].max(), tr["Speed"].max()) * 1.12)
    ax.set_xlim(0, max(tp["Distance"].max(), tr["Distance"].max()))
    ax.set_xlabel("Distancia (m)", fontsize=15); ax.set_ylabel("Velocidad (km/h)", fontsize=15)
    ax.tick_params(labelsize=13); ax.grid(axis="y", color=LINEA)
    if curvas is not None:
        ytop = ax.get_ylim()[1] * 0.97
        for _, c in curvas.iterrows():
            ax.axvline(c["Distance"], color=LINEA, lw=0.8, zorder=0)
            ax.text(c["Distance"], ytop, f"{int(c['Number'])}{c['Letter'] or ''}", color=GRIS, fontsize=11, ha="center", va="top")
    ax.legend(loc="lower right", frameon=False, fontsize=15, labelcolor=TXT)
    cerrar(fig, os.path.join(out, "traza.png"), FUENTE)

    # 2) Sectores
    sp = [seg(vp[f"Sector{i}Time"]) for i in (1, 2, 3)]
    sr = [seg(vr[f"Sector{i}Time"]) for i in (1, 2, 3)]
    if None not in sp and None not in sr:
        d = [round(x - y, 3) for x, y in zip(sp, sr)]
        datos["sectores_diferencia_s"] = d
        fig, ax = nueva_figura(f"Dónde se va la vuelta de {piloto}",
                               f"Diferencia con {rival} por sector en su mejor vuelta (s; positivo = {piloto} más lento)")
        cols = [AMARILLO if x <= 0 else AZUL for x in d]
        ax.bar(["Sector 1", "Sector 2", "Sector 3"], d, color=cols, width=0.55)
        ax.axhline(0, color=GRIS, lw=1)
        lim = max(abs(x) for x in d) * 1.3 or 0.1
        ax.set_ylim(min(0, min(d)) * 1.3 - lim * 0.05, max(0, max(d)) * 1.3 + lim * 0.05)
        for i, x in enumerate(d):
            ax.text(i, x + (lim * 0.03 if x >= 0 else -lim * 0.03), f"{'+' if x > 0 else ''}{coma(x)} s",
                    ha="center", va="bottom" if x >= 0 else "top", fontsize=20, color=TXT, fontweight="semibold")
        ax.grid(axis="x", visible=False); ax.grid(axis="y", color=LINEA); ax.tick_params(labelsize=16)
        cerrar(fig, os.path.join(out, "sectores.png"), FUENTE)

    # 3) Velocidad punta (speed trap) de toda la parrilla
    st = laps.groupby("Driver")["SpeedST"].max().dropna().sort_values(ascending=False)
    if len(st):
        datos["punta_kmh"] = {k: round(float(v), 1) for k, v in st.items()}
        fig, ax = nueva_figura("Velocidad punta en el speed trap",
                               f"{gp} {a.anio} · {etiqueta} · máximo de cada piloto (km/h)")
        y = np.arange(len(st))[::-1]
        ax.barh(y, st.values, color=[AMARILLO if d == piloto else AZUL for d in st.index], height=0.7)
        ax.set_yticks(y); ax.set_yticklabels(st.index, fontsize=12)
        ax.set_xlim(0, st.max() * 1.08)
        for yy, v in zip(y, st.values):
            ax.text(v + st.max() * 0.005, yy, f"{v:.0f}", va="center", fontsize=11, color=TXT)
        ax.tick_params(axis="x", labelsize=12)
        cerrar(fig, os.path.join(out, "punta.png"), FUENTE)

    # 4) Mapa: quién es más rápido en cada minisector
    try:
        tel_p, tel_r = vp.get_telemetry(), vr.get_telemetry()
        n = 25
        L = min(tel_p["Distance"].max(), tel_r["Distance"].max())
        bordes = np.linspace(0, L, n + 1)
        gana = []
        for i in range(n):
            mp = tel_p[(tel_p["Distance"] >= bordes[i]) & (tel_p["Distance"] < bordes[i + 1])]["Speed"].mean()
            mr = tel_r[(tel_r["Distance"] >= bordes[i]) & (tel_r["Distance"] < bordes[i + 1])]["Speed"].mean()
            gana.append(1 if mp >= mr else 0)
        idx = np.clip(np.searchsorted(bordes, tel_p["Distance"].values, side="right") - 1, 0, n - 1)
        pts = np.array([tel_p["X"].values, tel_p["Y"].values]).T.reshape(-1, 1, 2)
        segs = np.concatenate([pts[:-1], pts[1:]], axis=1)
        colores = [AMARILLO if gana[i] else AZUL for i in idx[:-1]]
        datos["minisectores_ganados"] = {piloto: int(sum(gana)), rival: int(n - sum(gana)), "total": n}
        fig, _ = nueva_figura(f"Dónde es más rápido cada uno: {piloto} contra {rival}",
                              f"{gp} {a.anio} · {etiqueta} · {n} minisectores, velocidad media en su mejor vuelta",
                              ejes=False)
        ax = fig.add_axes([0.05, 0.13, 0.9, 0.68]); ax.axis("off"); ax.set_aspect("equal")
        ax.add_collection(LineCollection(segs, colors=colores, linewidths=7, capstyle="round"))
        ax.autoscale()
        fig.text(0.05, 0.80, f"■ {piloto} más rápido ({sum(gana)})", color=AMARILLO, fontsize=18)
        fig.text(0.30, 0.80, f"■ {rival} más rápido ({n - sum(gana)})", color=AZUL, fontsize=18)
        cerrar(fig, os.path.join(out, "mapa.png"), FUENTE)
    except Exception as e:  # sin posición GPS no hay mapa
        datos["mapa_error"] = str(e)

    # 5) Velocidad mínima en cada curva (para la frase de 'curvas lentas / rápidas')
    if curvas is not None:
        filas = []
        for _, c in curvas.iterrows():
            w = lambda t: t[(t["Distance"] > c["Distance"] - 80) & (t["Distance"] < c["Distance"] + 80)]["Speed"].min()
            vp_c, vr_c = w(tp), w(tr)
            if np.isfinite(vp_c) and np.isfinite(vr_c):
                filas.append({"curva": f"{int(c['Number'])}{c['Letter'] or ''}", "min_piloto": round(float(vp_c)),
                              "min_rival": round(float(vr_c)), "dif": round(float(vp_c - vr_c))})
        datos["curvas"] = filas

    # 6) Ritmo de carrera (vueltas limpias, sin boxes ni neutralizaciones)
    if es_carrera:
        def limpias(d):
            l = laps.pick_drivers(d).pick_wo_box().pick_track_status("1")
            l = l[l["LapTime"].notna()]
            return l["LapNumber"].values, l["LapTime"].dt.total_seconds().values
        xp, yp = limpias(piloto); xr, yr = limpias(rival)
        if len(yp) > 3 and len(yr) > 3:
            datos["ritmo_mediana_s"] = {piloto: round(float(np.median(yp)), 3), rival: round(float(np.median(yr)), 3)}
            fig, ax = nueva_figura(f"Ritmo de carrera: {piloto} contra {rival}",
                                   f"{gp} {a.anio} · vueltas limpias (sin paradas ni coche de seguridad), en segundos")
            ax.plot(xr, yr, "o-", color=AZUL, ms=4, lw=1.5, label=rival)
            ax.plot(xp, yp, "o-", color=AMARILLO, ms=4, lw=1.8, label=piloto)
            lo, hi = np.percentile(np.r_[yp, yr], [1, 97])
            ax.set_ylim(lo - 0.5, hi + 0.5)  # línea de tiempos: aquí el eje no parte de cero a propósito
            ax.set_xlabel("Vuelta", fontsize=15); ax.grid(axis="y", color=LINEA)
            ax.legend(frameon=False, fontsize=15, labelcolor=TXT); ax.tick_params(labelsize=13)
            cerrar(fig, os.path.join(out, "ritmo.png"), FUENTE)

    with open(os.path.join(out, "datos.json"), "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=1)
    print(json.dumps(datos, ensure_ascii=False)[:3000])
    print("SALIDA:", out)


if __name__ == "__main__":
    main()
