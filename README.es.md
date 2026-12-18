<p align="center"><img src="assets/demo.gif" alt="ARA 2022 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 2022 logo" width="120"></p>

# ARA 2022 — Laboratorio de Drones de Inspección de Infraestructura

**Vuelos de inspección de puentes y torres planificados vano a vano — fotos, tiempo de vuelo y va/no-va, localmente.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara2022/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 2022 planifica misiones de dron de inspección sobre vanos de puentes y torres: a partir de vano, altura, defectos conocidos, viento y batería, calcula el número de fotos (cuadrícula fija de solape), minutos de vuelo, reserva de batería y un índice de preparación con veredicto va / cautela / no-va por estructura.

- Panel oscuro premium con metáfora visual propia, números grandes y filtro/orden por índice
- Interfaz trilingüe EN (por defecto) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión, gráfico SVG del propio código

## Interfaz

![ARA 2022](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Solo biblioteca estándar. (Python)

```bash
./bin/ara2022 demo
./bin/ara2022 plan exemplo/missions.json
./bin/ara2022 grafico assets/grafico.svg
./bin/ara2022 serve   # http://127.0.0.1:20220
make check
```

## Demo determinista

```text
ARA 2022 — Infrastructure Inspection Drone Lab (demo, 2026-12-18)
- North Span         score   69.6  watch    photos    40.0  flight (min)    14.0  go
- East Tower         score   45.8  alert    photos    29.0  flight (min)    13.7  go
- South Approach     score   85.1  good     photos    18.0  flight (min)     6.1  go
- West Cable Stay    score   20.9  critical photos    51.0  flight (min)    22.2  caution: check wind and reserve
- Old Viaduct        score    0.0  critical photos    16.0  flight (min)    14.1  no-go: wind or battery reserve
5 items · avg score 44.3 · 3 alerts · worst Old Viaduct
```

## Entrada de ejemplo

[`exemplo/missions.json`](exemplo/missions.json) — Datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión. Formato de entrada: `{"items": [{{"name": "...", ...}}]}` — vea el archivo para los campos exactos.

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | verificación de salud: `{"ok":true,"agente":"ara2022","porta":20220}` |
| GET | `/api/demo` | resumen de la demo determinista |
| POST | `/api/plan` | evalúa sus propios elementos `{"items":[...]}` |

## Pruebas

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidad

Se ejecuta solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Sus datos nunca salen de su máquina. La interfaz es trilingüe (EN por defecto, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Esto es un cuaderno local de planificación con números que usted aporta. No sustituye las normas de la autoridad de aviación, la autorización de espacio aéreo, el criterio de un piloto licenciado ni la inspección de un ingeniero estructural. Nunca vuele sobre personas o tráfico sin los permisos exigidos.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
