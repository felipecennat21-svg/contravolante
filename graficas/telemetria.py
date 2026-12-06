"""Telemetría estilo Contravolante (se ejecuta en GitHub Actions).

Datos: OpenF1 (api.openf1.org, histórico gratis y sin cuenta) y curvas del circuito de la API de
MultiViewer (la misma que usa FastF1). FastF1 3.10 pide cuenta de F1 para el live timing, por eso
no se usa aquí.

Uso:
    python graficas/telemetria.py --anio 2026 --gp "Abu Dhabi" --sesion Q --piloto ALO [--rival auto]

--gp: país o circuito tal como lo nombra OpenF1 (p. ej. "Abu Dhabi", "Bahrain", "Australia",
"Spain", "Monaco"); también vale el nombre del circuito ("Yas Marina", "Sakhir").
Sesiones: FP1, FP2, FP3, SQ, S, Q, R y T1, T2, T3 (días de test).
Rival 'auto': en clasificación, el de la pole; en carrera/sprint, el ganador; en libres y test,
el de la vuelta más rápida.
Salida: graficas/salida/<anio>-<gp>-<sesion>/ con traza.png, sectores.png, punta.png, mapa.png,
ritmo.png (carrera/sprint) y datos.json con las cifras para redactar los tweets.
Las cifras oficiales (posiciones, puntos) se contrastan siempre con formula1.com antes de publicar.
"""
import argparse, json, os, re, sys, time
from datetime import datetime, timedelta
import numpy as np
import requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estilo import *  # noqa: F401,F403  (BG, TXT, GRIS, AMARILLO, AZUL, LINEA, nueva_figura, cerrar)
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection

API = "https://api.openf1.org/v1/"
FUENTE = "OpenF1 (F1 Live Timing)"
SES = {"FP1": "Practice 1", "FP2": "Practice 2", "FP3": "Practice 3", "Q": "Qualifying",
       "SQ": "Sprint Qualifying", "S": "Sprint", "R": "Race",
       "T1": "Day 1", "T2": "Day 2", "T3": "Day 3"}
NOMBRE_SES = {"FP1": "Libres 1", "FP2": "Libres 2", "FP3": "Libres 3", "Q": "Clasificación",
              "SQ": "Clasificación Sprint", "S": "Sprint", "R": "Carrera",
              "T1": "Test · día 1", "T2": "Test · día 2", "T3": "Test · día 3"}


def get(endpoint, **params):
    q = "&".join(f"{k}={v}" for k, v in params.items())
    for intento in range(5):
        r = requests.get(API + endpoint + "?" + q, timeout=60)
        if r.status_code == 200:
            return r.json()
        time.sleep(2 + 3 * intento)
    raise RuntimeError(f"OpenF1 {endpoint} {params}: HTTP {r.status_code} {r.text[:200]}")


def fecha(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def fmt_vuelta(s):
    m, r = divmod(s, 60)
    return f"{int(m)}:{r:06.3f}"


def coma(x, dec=3):
    return f"{x:.{dec}f}".replace(".", ",")


def buscar_sesion(anio, gp, sesion):
    nombre = SES[sesion]
    todas = get("sessions", year=anio)
    gpl = gp.lower()
    try:
        mk = {m["meeting_key"] for m in get("meetings", year=anio) if any(
            gpl in str(m.get(k, "")).lower() for k in ("meeting_name", "meeting_official_name", "country_name", "location"))}
    except Exception:
        mk = set()
    cand = [s for s in todas if s["session_name"] == nombre and (s.get("meeting_key") in mk or any(
        gpl in str(s.get(k, "")).lower() for k in ("country_name", "location", "circuit_short_name")))]
    if not cand:
        nombres = sorted({f"{s['country_name']} / {s['location']} / {s['circuit_short_name']}" for s in todas})
        sys.exit(f"No encuentro {nombre} de '{gp}' en {anio}. Opciones: {nombres}")
    return cand[-1]


def vuelta_rapida(session_key, num):
    laps = [l for l in get("laps", session_key=session_key, driver_number=num)
            if l.get("lap_duration") and not l.get("is_pit_out_lap")]
    if not laps:
        return None, []
    return min(laps, key=lambda l: l["lap_duration"]), laps


def telemetria(session_key, num, lap):
    t0 = fecha(lap["date_start"])
    t1 = t0 + timedelta(seconds=lap["lap_duration"])
    a, b = (t0 - timedelta(seconds=1)).isoformat().replace("+00:00", ""), (t1 + timedelta(seconds=1)).isoformat().replace("+00:00", "")
    car = get("car_data", session_key=session_key, driver_number=num, **{"date>": a, "date<": b})
    loc = get("location", session_key=session_key, driver_number=num, **{"date>": a, "date<": b})
    car = [c for c in car if t0 <= fecha(c["date"]) <= t1]
    loc = [c for c in loc if t0 <= fecha(c["date"]) <= t1 and (c["x"] or c["y"])]
    tc = np.array([(fecha(c["date"]) - t0).total_seconds() for c in car])
    v = np.array([c["speed"] for c in car], dtype=float)
    dist = np.concatenate([[0], np.cumsum(np.diff(tc) * (v[1:] + v[:-1]) / 2 / 3.6)])
    tl = np.array([(fecha(c["date"]) - t0).total_seconds() for c in loc])
    x = np.array([c["x"] for c in loc], dtype=float)
    y = np.array([c["y"] for c in loc], dtype=float)
    dl = np.interp(tl, tc, dist)  # distancia en cada punto de posición
    vl = np.interp(tl, tc, v)
    return {"t": tc, "v": v, "d": dist, "x": x, "y": y, "dl": dl, "vl": vl}


def curvas_circuito(circuit_key, anio, tel):
    try:
        r = requests.get(f"https://api.multiviewer.app/api/v1/circuits/{circuit_key}/{anio}",
                         headers={"User-Agent": "contravolante"}, timeout=30)
        cs = r.json().get("corners", [])
    except Exception:
        return []
    out = []
    for c in cs:
        px, py = c["trackPosition"]["x"], c["trackPosition"]["y"]
        i = int(np.argmin((tel["x"] - px) ** 2 + (tel["y"] - py) ** 2))
        d = float(tel["dl"][i])
        if d < 0.05 * tel["dl"].max() and c["number"] > len(cs) / 2:  # última curva pegada a la meta
            d = float(tel["dl"].max())
        out.append({"n": f"{c['number']}{c.get('letter') or ''}", "d": d})
    return sorted(out, key=lambda c: c["d"])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--anio", type=int, required=True)
    p.add_argument("--gp", required=True)
    p.add_argument("--sesion", default="Q")
    p.add_argument("--piloto", default="ALO")
    p.add_argument("--rival", default="auto")
    a = p.parse_args()
    sesion = a.sesion.upper()
    s = buscar_sesion(a.anio, a.gp, sesion)
    sk = s["session_key"]
    gp = f"GP de {a.gp}" if sesion not in ("T1", "T2", "T3") else f"Test de {a.gp}"
    etiqueta = NOMBRE_SES[sesion]
    clave = f"{a.anio}-{re.sub(r'[^a-z0-9]+', '-', s['location'].lower()).strip('-')}-{sesion.lower()}"
    out = os.path.join("graficas", "salida", clave)
    os.makedirs(out, exist_ok=True)

    pilotos = {d["name_acronym"]: d["driver_number"] for d in get("drivers", session_key=sk)}
    piloto, rival = a.piloto.upper(), a.rival.upper()
    if piloto not in pilotos:
        sys.exit(f"{piloto} no está en la sesión: {sorted(pilotos)}")
    num_a_cod = {v: k for k, v in pilotos.items()}

    mejores = {}
    todas_vueltas = {}
    for cod, num in pilotos.items():
        best, laps = vuelta_rapida(sk, num)
        todas_vueltas[cod] = laps
        if best:
            mejores[cod] = best
        time.sleep(0.4)
    if rival == "AUTO":
        rival = None
        if sesion in ("Q", "SQ", "R", "S"):
            try:
                res = [r for r in get("session_result", session_key=sk) if r.get("position") == 1]
                rival = num_a_cod.get(res[0]["driver_number"]) if res else None
            except Exception:
                rival = None
        if not rival:
            rival = min(mejores, key=lambda c: mejores[c]["lap_duration"])
        if rival == piloto:
            rival = sorted((c for c in mejores if c != piloto), key=lambda c: mejores[c]["lap_duration"])[0]

    vp, vr = mejores[piloto], mejores[rival]
    tp = telemetria(sk, pilotos[piloto], vp)
    tr = telemetria(sk, pilotos[rival], vr)
    L = (tp["d"].max() + tr["d"].max()) / 2  # misma longitud de vuelta para los dos (la integración deriva unos metros)
    for t in (tp, tr):
        f = L / t["d"].max()
        t["d"] = t["d"] * f
        t["dl"] = t["dl"] * f
    t_p, t_r = vp["lap_duration"], vr["lap_duration"]
    gap = round(t_p - t_r, 3)
    curvas = curvas_circuito(s["circuit_key"], a.anio, tp)
    datos = {"gp": gp, "anio": a.anio, "sesion": etiqueta, "session_key": sk, "piloto": piloto, "rival": rival,
             "vuelta_piloto": fmt_vuelta(t_p), "vuelta_rival": fmt_vuelta(t_r), "diferencia_s": gap,
             "fuente": FUENTE}

    # 1) Traza de velocidad
    fig, ax = nueva_figura(f"{piloto} contra {rival}: {coma(abs(gap))} s {'perdidos' if gap > 0 else 'ganados'} en una vuelta",
                           f"{gp} {a.anio} · {etiqueta} · mejor vuelta de cada uno ({fmt_vuelta(t_p)} y {fmt_vuelta(t_r)})")
    ax.plot(tr["d"], tr["v"], color=AZUL, lw=2.2, label=rival)
    ax.plot(tp["d"], tp["v"], color=AMARILLO, lw=2.6, label=piloto)
    ax.set_ylim(0, max(tp["v"].max(), tr["v"].max()) * 1.12)
    ax.set_xlim(0, max(tp["d"].max(), tr["d"].max()))
    ax.set_xlabel("Distancia (m)", fontsize=15); ax.set_ylabel("Velocidad (km/h)", fontsize=15)
    ax.tick_params(labelsize=13); ax.grid(axis="y", color=LINEA)
    ytop = ax.get_ylim()[1] * 0.97
    for c in curvas:
        ax.axvline(c["d"], color=LINEA, lw=0.8, zorder=0)
        ax.text(c["d"], ytop, c["n"], color=GRIS, fontsize=11, ha="center", va="top")
    ax.legend(loc="lower right", frameon=False, fontsize=15, labelcolor=TXT)
    cerrar(fig, os.path.join(out, "traza.png"), FUENTE)

    # 2) Sectores
    sp = [vp.get(f"duration_sector_{i}") for i in (1, 2, 3)]
    sr = [vr.get(f"duration_sector_{i}") for i in (1, 2, 3)]
    if None not in sp and None not in sr:
        d = [round(x - y, 3) for x, y in zip(sp, sr)]
        datos["sectores_piloto_s"], datos["sectores_rival_s"], datos["sectores_diferencia_s"] = sp, sr, d
        fig, ax = nueva_figura(f"Dónde se va la vuelta de {piloto}",
                               f"Diferencia con {rival} por sector en su mejor vuelta (s; positivo = {piloto} más lento)")
        ax.bar(["Sector 1", "Sector 2", "Sector 3"], d, color=[AMARILLO if x <= 0 else AZUL for x in d], width=0.55)
        ax.axhline(0, color=GRIS, lw=1)
        lim = max(abs(x) for x in d) * 1.3 or 0.1
        ax.set_ylim(min(0, min(d)) * 1.3 - lim * 0.05, max(0, max(d)) * 1.3 + lim * 0.05)
        for i, x in enumerate(d):
            ax.text(i, x + (lim * 0.03 if x >= 0 else -lim * 0.03), f"{'+' if x > 0 else ''}{coma(x)} s",
                    ha="center", va="bottom" if x >= 0 else "top", fontsize=20, color=TXT, fontweight="semibold")
        ax.grid(axis="x", visible=False); ax.grid(axis="y", color=LINEA); ax.tick_params(labelsize=16)
        cerrar(fig, os.path.join(out, "sectores.png"), FUENTE)

    # 3) Velocidad punta (speed trap) de toda la parrilla
    st = {c: max((l.get("st_speed") or 0) for l in ls) for c, ls in todas_vueltas.items() if ls}
    st = dict(sorted(((c, v) for c, v in st.items() if v > 0), key=lambda kv: -kv[1]))
    if st:
        datos["punta_kmh"] = st
        fig, ax = nueva_figura("Velocidad punta en el speed trap",
                               f"{gp} {a.anio} · {etiqueta} · máximo de cada piloto (km/h)")
        y = np.arange(len(st))[::-1]
        vals = list(st.values())
        ax.barh(y, vals, color=[AMARILLO if c == piloto else AZUL for c in st], height=0.7)
        ax.set_yticks(y); ax.set_yticklabels(list(st), fontsize=12)
        ax.set_xlim(0, max(vals) * 1.08)
        for yy, v in zip(y, vals):
            ax.text(v + max(vals) * 0.005, yy, f"{v:.0f}", va="center", fontsize=11, color=TXT)
        ax.tick_params(axis="x", labelsize=12)
        cerrar(fig, os.path.join(out, "punta.png"), FUENTE)

    # 4) Mapa: quién es más rápido en cada minisector
    if len(tp["x"]) > 50 and len(tr["x"]) > 50:
        n = 25
        L = min(tp["d"].max(), tr["d"].max())
        bordes = np.linspace(0, L, n + 1)
        gana = []
        for i in range(n):
            m1 = (tp["d"] >= bordes[i]) & (tp["d"] < bordes[i + 1])
            m2 = (tr["d"] >= bordes[i]) & (tr["d"] < bordes[i + 1])
            gana.append(1 if tp["v"][m1].mean() >= tr["v"][m2].mean() else 0)
        idx = np.clip(np.searchsorted(bordes, tp["dl"], side="right") - 1, 0, n - 1)
        xy = np.c_[tp["x"], tp["y"]] - np.c_[tp["x"], tp["y"]].mean(0)
        rot = np.linalg.eigh(np.cov(xy.T))[1][:, ::-1]  # eje largo del circuito en horizontal
        if np.linalg.det(rot) < 0:
            rot[:, 1] *= -1  # girar sin reflejar
        pts = (xy @ rot).reshape(-1, 1, 2)
        segs = np.concatenate([pts[:-1], pts[1:]], axis=1)
        datos["minisectores_ganados"] = {piloto: int(sum(gana)), rival: int(n - sum(gana)), "total": n}
        fig, _ = nueva_figura(f"Dónde es más rápido cada uno: {piloto} contra {rival}",
                              f"{gp} {a.anio} · {etiqueta} · {n} minisectores, velocidad media en su mejor vuelta", ejes=False)
        ax = fig.add_axes([0.05, 0.10, 0.9, 0.66]); ax.axis("off"); ax.set_aspect("equal")
        ax.add_collection(LineCollection(segs, colors=[AMARILLO if gana[i] else AZUL for i in idx[:-1]],
                                         linewidths=7, capstyle="round"))
        ax.autoscale()
        from matplotlib.patches import Rectangle
        for x0, col, txt in ((0.05, AMARILLO, f"{piloto} más rápido ({sum(gana)})"), (0.32, AZUL, f"{rival} más rápido ({n - sum(gana)})")):
            fig.patches.append(Rectangle((x0, 0.779), 0.016, 0.026, transform=fig.transFigure, color=col))
            fig.text(x0 + 0.024, 0.78, txt, color=col, fontsize=18)
        cerrar(fig, os.path.join(out, "mapa.png"), FUENTE)

    # 5) Velocidad mínima en cada curva
    filas = []
    for c in curvas:
        w = lambda t: t["v"][(t["d"] > c["d"] - 80) & (t["d"] < c["d"] + 80)]
        a1, a2 = w(tp), w(tr)
        if len(a1) and len(a2):
            filas.append({"curva": c["n"], "min_piloto": int(a1.min()), "min_rival": int(a2.min()), "dif": int(a1.min() - a2.min())})
    datos["curvas"] = filas

    # 6) Ritmo de carrera (sin vueltas de salida de boxes ni vueltas 30 % más lentas que la mediana)
    if sesion in ("R", "S"):
        def limpias(cod):
            ls = [l for l in todas_vueltas.get(cod, []) if l.get("lap_duration") and l["lap_number"] > 1]
            if not ls:
                return np.array([]), np.array([])
            med = np.median([l["lap_duration"] for l in ls])
            ls = [l for l in ls if l["lap_duration"] < med * 1.07]
            return np.array([l["lap_number"] for l in ls]), np.array([l["lap_duration"] for l in ls])
        xp, yp = limpias(piloto); xr, yr = limpias(rival)
        if len(yp) > 3 and len(yr) > 3:
            datos["ritmo_mediana_s"] = {piloto: round(float(np.median(yp)), 3), rival: round(float(np.median(yr)), 3)}
            fig, ax = nueva_figura(f"Ritmo de carrera: {piloto} contra {rival}",
                                   f"{gp} {a.anio} · vueltas limpias (fuera la 1.ª, entradas a boxes y neutralizaciones), en segundos")
            ax.plot(xr, yr, "o-", color=AZUL, ms=4, lw=1.5, label=rival)
            ax.plot(xp, yp, "o-", color=AMARILLO, ms=4, lw=1.8, label=piloto)
            lo, hi = np.r_[yp, yr].min(), np.r_[yp, yr].max()
            ax.set_ylim(lo - 0.3, hi + 0.3)  # serie de tiempos: el eje no parte de cero a propósito
            ax.set_xlabel("Vuelta", fontsize=15); ax.grid(axis="y", color=LINEA)
            ax.legend(frameon=False, fontsize=15, labelcolor=TXT); ax.tick_params(labelsize=13)
            cerrar(fig, os.path.join(out, "ritmo.png"), FUENTE)

    with open(os.path.join(out, "datos.json"), "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=1)
    print(json.dumps(datos, ensure_ascii=False)[:3000])
    print("SALIDA:", out)


if __name__ == "__main__":
    main()
