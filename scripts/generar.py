"""Genera plan/plan.json, plan/*.md y panel/index.html desde plan_fuente.py"""
import json, pathlib
from plan_fuente import R, E
root = pathlib.Path(__file__).resolve().parent.parent
plan, n, w = {"inicio": "2027-01-04", "etapas": []}, 0, 0
for i, (et, proy, sems) in enumerate(E, 1):
    out = {"n": i, "nombre": et, "proyecto": proy, "semanas": []}
    md = [f"# Etapa {i}: {et}\n\nProyecto: **{proy}**\n"]
    for st, dias in sems:
        w += 1; assert len(dias) == 6, st
        s = {"n": w, "tema": st, "dias": []}; md.append(f"\n## Semana {w}: {st}\n")
        for d in dias:
            n += 1; t, r, p = d.split("|"); nom, url = R[r]
            s["dias"].append({"id": f"d{n:03}", "t": t, "r": nom, "u": url, "p": p})
            md.append(f"- `d{n:03}` **{t}**. Clase: [{nom}]({url}). Práctica: {p}.")
        out["semanas"].append(s)
    plan["etapas"].append(out)
    (root/"plan"/f"etapa-{i}.md").write_text("\n".join(md)+"\n")
assert w == 42 and n == 252, (w, n)
js = json.dumps(plan, ensure_ascii=False)
# clases.json: una clase por línea; la clase N está en la línea N+1
filas = [{**d, "etapa": e["nombre"], "proyecto": e["proyecto"], "semana": s["n"], "tema": s["tema"]} for e in plan["etapas"] for s in e["semanas"] for d in s["dias"]]
(root/"panel/clases.json").write_text("[\n" + ",\n".join(json.dumps(f, ensure_ascii=False) for f in filas) + "\n]\n")
(root/"plan/plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1))
t = (root/"panel/plantilla.html")
if t.exists(): (root/"panel/index.html").write_text(t.read_text().replace("__PLAN__", js.replace("<", "\\u003c")))
print(n, "días,", w, "semanas; recursos sin usar:", [k for k in R if not any(f"|{k}|" in d for _,_,s in E for _,ds in s for d in ds)])
