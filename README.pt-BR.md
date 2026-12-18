<p align="center"><img src="assets/demo.gif" alt="ARA 2022 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 2022 logo" width="120"></p>

# ARA 2022 — Laboratório de Drones de Inspeção de Infraestrutura

**Voos de inspeção de pontes e torres planejados vão a vão — fotos, tempo de voo e vai/não-vai, localmente.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara2022/actions/workflows/ci.yml/badge.svg)

## O que faz

ARA 2022 planeja missões de drone de inspeção sobre vãos de pontes e torres: a partir de vão, altura, defeitos conhecidos, vento e bateria, calcula o número de fotos (grade fixa de sobreposição), minutos de voo, reserva de bateria e um índice de prontidão com veredito vai / cautela / não-vai por estrutura.

- Dashboard escuro premium com metáfora visual própria, números grandes e filtro/ordenação por índice
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline, gráfico SVG do próprio código

## Interface

![ARA 2022](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Só biblioteca padrão. (Python)

```bash
./bin/ara2022 demo
./bin/ara2022 plan exemplo/missions.json
./bin/ara2022 grafico assets/grafico.svg
./bin/ara2022 serve   # http://127.0.0.1:20220
make check
```

## Demo determinística

```text
ARA 2022 — Infrastructure Inspection Drone Lab (demo, 2026-12-18)
- North Span         score   69.6  watch    photos    40.0  flight (min)    14.0  go
- East Tower         score   45.8  alert    photos    29.0  flight (min)    13.7  go
- South Approach     score   85.1  good     photos    18.0  flight (min)     6.1  go
- West Cable Stay    score   20.9  critical photos    51.0  flight (min)    22.2  caution: check wind and reserve
- Old Viaduct        score    0.0  critical photos    16.0  flight (min)    14.1  no-go: wind or battery reserve
5 items · avg score 44.3 · 3 alerts · worst Old Viaduct
```

## Entrada de exemplo

[`exemplo/missions.json`](exemplo/missions.json) — Dados fictícios e fixos (data de referência 2026-12-18), totalmente offline. Formato de entrada: `{"items": [{{"name": "...", ...}}]}` — veja o arquivo para os campos exatos.

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | verificação de saúde: `{"ok":true,"agente":"ara2022","porta":20220}` |
| GET | `/api/demo` | resumo da demo determinística |
| POST | `/api/plan` | avalia seus próprios itens `{"items":[...]}` |

## Testes

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Isto é um caderno local de planejamento com números que você fornece. Não substitui as regras da autoridade de aviação, autorização de espaço aéreo, o julgamento de um piloto licenciado nem a inspeção de um engenheiro estrutural. Nunca voe sobre pessoas ou tráfego sem as permissões exigidas.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
