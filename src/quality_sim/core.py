
"""ARA 1234 core: expected-value simulation of factory quality scenarios."""
def _num(s, field):
    v = s.get(field)
    if not isinstance(v, (int, float)) or isinstance(v, bool):
        raise ValueError(f"field {field} must be a number")
    return float(v)
def simulate_scenario(raw, idx):
    if not isinstance(raw, dict) or not isinstance(raw.get("name"), str):
        raise ValueError("scenario needs a name")
    units = _num(raw, "unitsPerMonth"); defect = _num(raw, "defectRatePct")
    rework_share = _num(raw, "reworkSharePct"); rework_cost = _num(raw, "reworkCostPerUnit")
    scrap_cost = _num(raw, "scrapCostPerUnit"); inspection = _num(raw, "inspectionCostPerMonth")
    if units <= 0: raise ValueError("unitsPerMonth must be > 0")
    for f, v in [("defectRatePct", defect), ("reworkSharePct", rework_share)]:
        if not 0 <= v <= 100: raise ValueError(f"{f} must be 0..100")
    if min(rework_cost, scrap_cost, inspection) < 0: raise ValueError("costs must be >= 0")
    defects = units * defect / 100
    rework_units = defects * rework_share / 100
    scrap_units = defects - rework_units
    total = inspection + rework_units * rework_cost + scrap_units * scrap_cost
    good = units - scrap_units
    return {"id": f"S{idx+1}", "name": raw["name"], "defects": round(defects, 2),
            "reworkUnits": round(rework_units, 2), "scrapUnits": round(scrap_units, 2),
            "totalQualityCost": round(total, 2), "costPerGoodUnit": round(total / good, 4) if good else 0}
def simulate(data):
    arr = data if isinstance(data, list) else (data or {}).get("scenarios")
    if not isinstance(arr, list) or not arr:
        raise ValueError("input must be an array or {scenarios:[...]}")
    rows = [simulate_scenario(s, i) for i, s in enumerate(arr)]
    cheapest = min(r["totalQualityCost"] for r in rows)
    priciest = max(r["totalQualityCost"] for r in rows)
    items = []
    for r in sorted(rows, key=lambda x: x["totalQualityCost"]):
        # score = savings potential vs priciest (100 = cheapest)
        score = 100.0 if priciest == cheapest else round(100 * (priciest - r["totalQualityCost"]) / (priciest - cheapest), 2)
        band = "cheapest" if r["totalQualityCost"] == cheapest else ("expensive" if score < 35 else "mid")
        items.append({**r, "score": score, "band": band,
            "detail": f"defects {r['defects']}/mo · rework {r['reworkUnits']} · scrap {r['scrapUnits']} · total {r['totalQualityCost']} · per good unit {r['costPerGoodUnit']}"})
    base = rows[0]["totalQualityCost"]
    return {"agente": "ara1234",
            "summary": {"scenarios": len(rows), "cheapest": items[0]["name"],
                        "cheapestMonthlyCost": cheapest, "priciestMonthlyCost": priciest,
                        "savingVsFirst": round(base - cheapest, 2), "savingPerYear": round((base - cheapest) * 12, 2)},
            "items": items}
DEMO_INPUT = {'scenarios': [{'name': 'Current inspection', 'unitsPerMonth': 20000, 'defectRatePct': 4.5, 'reworkSharePct': 70, 'reworkCostPerUnit': 18, 'scrapCostPerUnit': 42, 'inspectionCostPerMonth': 6000}, {'name': 'Vision camera', 'unitsPerMonth': 20000, 'defectRatePct': 2.0, 'reworkSharePct': 60, 'reworkCostPerUnit': 18, 'scrapCostPerUnit': 42, 'inspectionCostPerMonth': 14000}, {'name': 'Process fix + sampling', 'unitsPerMonth': 20000, 'defectRatePct': 1.2, 'reworkSharePct': 50, 'reworkCostPerUnit': 16, 'scrapCostPerUnit': 42, 'inspectionCostPerMonth': 9000}, {'name': 'No inspection', 'unitsPerMonth': 20000, 'defectRatePct': 6.0, 'reworkSharePct': 40, 'reworkCostPerUnit': 22, 'scrapCostPerUnit': 55, 'inspectionCostPerMonth': 0}]}
def demo():
    return simulate(DEMO_INPUT)
def grafico_svg():
    items = demo()["items"]; h = 90 + len(items) * 52; rows = []
    for i, it in enumerate(items):
        y = 70 + i * 52; name = it["name"].replace("&", "&amp;").replace("<", "&lt;")
        rows.append(f'<text x="24" y="{y+16}" fill="#f4f1f8" font-size="14">{it["id"]} {name}</text>'
                    f'<rect x="24" y="{y+24}" width="520" height="14" rx="7" fill="#ffffff22"/>'
                    f'<rect x="24" y="{y+24}" width="{520*it["score"]/100:.1f}" height="14" rx="7" fill="#7c6cff"/>'
                    f'<text x="556" y="{y+36}" fill="#4db8ff" font-size="14" font-weight="bold">{it["score"]}</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="{h}" viewBox="0 0 640 {h}">\n'
            f'<rect width="640" height="{h}" fill="#0d0b26"/>\n'
            '<text x="24" y="40" fill="#ffffff" font-size="20" font-weight="bold">ARA 1234 · savings score per scenario</text>\n'
            + "\n".join(rows) + "\n</svg>\n")
