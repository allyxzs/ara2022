"""Core logic for ARA 2022 — Infrastructure Inspection Drone Lab (standard library only)."""
import math

DEMO_ITEMS = [{'name': 'North Span', 'span_m': 420, 'height_m': 68, 'defects': 3, 'wind_kmh': 14, 'battery_min': 32}, {'name': 'East Tower', 'span_m': 260, 'height_m': 95, 'defects': 6, 'wind_kmh': 22, 'battery_min': 28}, {'name': 'South Approach', 'span_m': 180, 'height_m': 40, 'defects': 1, 'wind_kmh': 9, 'battery_min': 30}, {'name': 'West Cable Stay', 'span_m': 510, 'height_m': 110, 'defects': 9, 'wind_kmh': 31, 'battery_min': 35}, {'name': 'Old Viaduct', 'span_m': 150, 'height_m': 35, 'defects': 12, 'wind_kmh': 38, 'battery_min': 24}]

def clamp(v, lo=0.0, hi=100.0):
    return max(lo, min(hi, v))

def band(score):
    if score >= 80: return "good"
    if score >= 60: return "watch"
    if score >= 40: return "alert"
    return "critical"

def result(item, score, primary, secondary, note):
    score = round(clamp(score), 2)
    return {"name": str(item.get("name", "?")), "score": score, "band": band(score),
            "primary": primary, "secondary": secondary, "note": note}

def evaluate(items):
    """Plan inspection flights: photo grid, flight minutes, battery reserve."""
    out = []
    for it in items:
        span = float(it.get("span_m", 0)); height = float(it.get("height_m", 0))
        defects = float(it.get("defects", 0)); wind = float(it.get("wind_kmh", 0))
        battery = float(it.get("battery_min", 0))
        photos = math.ceil(span / 12) + math.ceil(height / 15) if span > 0 else 0
        flight = span / 45 + height / 30 + defects * 0.8
        reserve = battery - flight
        score = clamp(100 - wind * 1.1 - defects * 5 - max(0.0, 10 - reserve) * 3)
        if wind > 35 or reserve < 0:
            score = min(score, 35.0); note = "no-go: wind or battery reserve"
        elif wind > 25 or reserve < 6:
            note = "caution: check wind and reserve"
        else:
            note = "go"
        out.append(result(it, score, float(photos), round(flight, 2), note))
    return out

def summarize(results):
    count = len(results)
    avg = round(sum(r["score"] for r in results) / count, 2) if count else 0.0
    alerts = sum(1 for r in results if r["band"] in ("alert", "critical"))
    worst = min(results, key=lambda r: r["score"])["name"] if results else "-"
    return {"count": count, "avg_score": avg, "alerts": alerts, "worst": worst}

def payload(items):
    results = evaluate(items)
    return {"items": results, "summary": summarize(results)}

def demo_payload():
    return payload(DEMO_ITEMS)

def demo_text():
    p = demo_payload(); s = p["summary"]
    lines = [f"ARA 2022 — Infrastructure Inspection Drone Lab (demo, 2026-12-18)"]
    for r in p["items"]:
        lines.append(f"- {r['name']:<18} score {r['score']:6.1f}  {r['band']:<8} "
                     f"photos {r['primary']:7.1f}  flight (min) {r['secondary']:7.1f}  {r['note']}")
    lines.append(f"{s['count']} items · avg score {s['avg_score']:.1f} · {s['alerts']} alerts · worst {s['worst']}")
    return "\n".join(lines)

def grafico_svg(results=None):
    if results is None:
        results = demo_payload()["items"]
    height = 64 + len(results) * 44
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 {height}" font-family="sans-serif">',
             f'<rect width="720" height="{height}" fill="#0b1020"/>',
             f'<text x="24" y="34" fill="#e8eefc" font-size="19" font-weight="bold">ARA 2022 — score by item</text>']
    for i, r in enumerate(results):
        y = 56 + i * 44
        name = r["name"].replace("&", "&amp;").replace("<", "&lt;")
        width = max(0.0, min(100.0, r["score"])) * 4.2
        parts.append(f'<text x="24" y="{y + 16}" fill="#a8b6d4" font-size="14">{name}</text>')
        parts.append(f'<rect x="210" y="{y}" width="{width:.1f}" height="20" rx="6" fill="#38bdf8"/>')
        parts.append(f'<text x="{218 + width:.1f}" y="{y + 16}" fill="#e8eefc" font-size="14">{r["score"]:.1f}</text>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"
