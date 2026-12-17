# ARA 1234 · Simulador de Calidad de Fábrica

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![ARA 1234 Simulador de Calidad de Fábrica demo](assets/demo.gif)

<img src="assets/logo.svg" alt="ARA 1234 logo" width="96" align="left">

**Prueba escenarios de calidad de fábrica antes de gastar: defectos, retrabajo, desecho y coste por unidad buena, simulados localmente.**

ARA 1234 · Simulador de Calidad de Fábrica. Calcula una puntuación priorizada por elemento a partir del JSON que proporcionas, un resumen y el siguiente paso recomendado: Pilota el escenario más barato en una línea y compara las tasas reales de defectos con la simulación.
Everything runs on your machine: no account, no telemetry, no external
network, zero dependencies (Python standard library only).

<br clear="left">

![Rework cost simulator](assets/print.png)

## Qué hace

- Ranked score (0–100) and band per item, most important first.
- Summary indicators plus the top item and the recommended next step.
- **Página trilingüe** — complete interface in English (default), Portuguese
  and Spanish, visible EN/PT/ES selector, preference saved in
  `localStorage`; hero: rework cost simulator. Edit the JSON in the
  page and re-run the analysis locally.
- Deterministic offline demo with fixed fictional data (2026-12-17).

![Gráfico generado por el agente](assets/grafico.svg)

## Ejemplo real (demo determinista)

```console
$ ./bin/ara1234 demo
ARA 1234 Factory Quality Simulator — demo (fictional scenarios) (2026-12-17)
Scenarios: 4 · cheapest: Process fix + sampling at 15960.0/mo · priciest 50160.0/mo
Saving vs first scenario: 12720.0/mo (152640.0/year)
  S3  score 100.0  [cheapest]  Process fix + sampling — defects 240.0/mo · rework 120.0 · scrap 120.0 · total 15960.0 · per good unit 0.8028
  S2  score 73.45  [mid]  Vision camera — defects 400.0/mo · rework 240.0 · scrap 160.0 · total 25040.0 · per good unit 1.2621
  S1  score 62.81  [mid]  Current inspection — defects 900.0/mo · rework 630.0 · scrap 270.0 · total 28680.0 · per good unit 1.4536
  S4  score 0.0  [expensive]  No inspection — defects 1200.0/mo · rework 480.0 · scrap 720.0 · total 50160.0 · per good unit 2.6017
```

Analiza tu propio JSON (ver `exemplo/cenarios.json`):

```console
$ ./bin/ara1234 simulate exemplo/cenarios.json
$ ./bin/ara1234 simulate exemplo/cenarios.json --json
```

## Cómo ejecutarlo

```console
$ ./bin/ara1234 serve
# open http://127.0.0.1:12340
$ make check
```

## API local

- `GET /api/health` → `{"ok":true,"agente":"ara1234","porta":12340}`
- `GET /api/demo` → deterministic demo result as JSON
- `POST /api/simulate` → analyse a JSON body in the example format

## Pruebas

`make check` runs the test suite (including trilingual checks: EN/PT/ES
dictionaries with identical keys, selector + `localStorage`, the 3
READMEs linking to each other), verifies `assets/grafico.svg` byte for
byte against the `grafico` command, and runs the demo and the example.

## Privacidad

Local/private by design: binds only `127.0.0.1:12340`, no external
network, no CDN, no telemetry, no account. Your data never leaves the
machine.

## Límites honestos

Simulación determinista de valor esperado a partir de tus entradas — no es una previsión financiera ni asesoramiento de inversión; las tasas reales de defectos varían.

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
