import json, sys
from pathlib import Path
from .core import demo, simulate, grafico_svg
def _print(r, as_json):
    if as_json: print(json.dumps(r, indent=2, ensure_ascii=False)); return
    s = r["summary"]
    print(f"Scenarios: {s['scenarios']} · cheapest: {s['cheapest']} at {s['cheapestMonthlyCost']}/mo · priciest {s['priciestMonthlyCost']}/mo")
    print(f"Saving vs first scenario: {s['savingVsFirst']}/mo ({s['savingPerYear']}/year)")
    for it in r["items"]:
        print(f"  {it['id']}  score {it['score']}  [{it['band']}]  {it['name']} — {it['detail']}")
def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    cmd = args[0] if args else "demo"
    try:
        if cmd in ("--version", "version"): print("ara1234 1.0.0")
        elif cmd in ("--help", "help"): print("Usage: ara1234 [demo|simulate <file.json> [--json]|grafico [path]|serve|--version]")
        elif cmd == "demo":
            print("ARA 1234 Factory Quality Simulator — demo (fictional scenarios) (2026-12-17)")
            _print(demo(), "--json" in args)
        elif cmd == "simulate":
            if len(args) < 2: print("simulate needs a JSON file", file=sys.stderr); return 2
            _print(simulate(json.loads(Path(args[1]).read_text(encoding="utf-8"))), "--json" in args)
        elif cmd == "grafico":
            if len(args) > 1: Path(args[1]).write_text(grafico_svg(), encoding="utf-8")
            else: sys.stdout.write(grafico_svg())
        elif cmd == "serve":
            from .server import serve; serve()
        else:
            print(f"unknown command: {cmd}", file=sys.stderr); return 2
    except (ValueError, OSError) as e:
        print(f"error: {e}", file=sys.stderr); return 1
    return 0
