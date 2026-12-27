import math
import os

CHARTS = {
    "assets/stack.svg": {
        "title": "Technical Stack",
        "items": [
            ("Backend\n& APIs", 9),
            ("Frontend\n& UI", 8),
            ("Databases\n& ORMs", 8),
            ("Infra &\nContainers", 8),
            ("Linux &\nSystems", 9),
            ("Core\nLanguages", 8),
        ],
    },
    "assets/domains.svg": {
        "title": "Development Domains",
        "items": [
            ("Full-Stack\n& Delivery", 9),
            ("AI & Workflow\nAutomation", 7),
            ("System Design", 8),
            ("DevOps\n& CI/CD", 8),
            ("Networking\n& Security", 7),
            ("Problem Solving\n/ DSA", 8),
        ],
    },
}

W, H = 1000, 700
CX, CY, R = 500, 385, 210
LABEL_R = 278


def pt(angle_deg, radius):
    rad = math.radians(angle_deg)
    return CX + radius * math.cos(rad), CY + radius * math.sin(rad)


def build_svg(title, items):
    n = len(items)
    angles = [-90 + i * (360 / n) for i in range(n)]
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
        f'  <text x="{CX}" y="82" text-anchor="middle" font-family="JetBrains Mono, monospace" '
        f'font-size="34" font-weight="700" fill="#e6edf3">{title}</text>',
    ]

    # Grid rings (2, 4, 6, 8, 10)
    for ring in (0.2, 0.4, 0.6, 0.8, 1.0):
        pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in (pt(a, R * ring) for a in angles))
        parts.append(
            f'  <polygon points="{pts}" fill="none" stroke="#30363d" stroke-width="1.5"/>'
        )

    # Spokes
    for a in angles:
        x, y = pt(a, R)
        parts.append(
            f'  <line x1="{CX}" y1="{CY}" x2="{x:.1f}" y2="{y:.1f}" stroke="#30363d" stroke-width="1.5"/>'
        )

    # Data polygon
    data_pts = [pt(a, R * (val / 10)) for a, (_, val) in zip(angles, items)]
    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in data_pts)
    parts.append(
        f'  <polygon points="{poly}" fill="#39d353" fill-opacity="0.16" stroke="#39d353" stroke-width="4" stroke-linejoin="round"/>'
    )

    # Vertices, scores, and labels
    for (a, (label, val)), (x, y) in zip(zip(angles, items), data_pts):
        parts.append(f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="6.5" fill="#39d353"/>')
        sx, sy = pt(a, R * (val / 10) + 28)
        parts.append(
            f'  <text x="{sx:.1f}" y="{sy:.1f}" text-anchor="middle" dominant-baseline="central" '
            f'font-family="JetBrains Mono, monospace" font-size="18" font-weight="700" fill="#39d353">{val}</text>'
        )

        lx, ly = pt(a, LABEL_R)
        anchor = "middle"
        if math.cos(math.radians(a)) > 0.25:
            anchor = "start"
            lx += 14
        elif math.cos(math.radians(a)) < -0.25:
            anchor = "end"
            lx -= 14

        lines = label.split("\n")
        start_y = ly - (len(lines) - 1) * 12
        for i, line in enumerate(lines):
            parts.append(
                f'  <text x="{lx:.1f}" y="{start_y + i * 25:.1f}" text-anchor="{anchor}" '
                f'dominant-baseline="central" font-family="JetBrains Mono, monospace" '
                f'font-size="19" fill="#c9d1d9">{line.replace("&", "&amp;")}</text>'
            )

    parts.append("</svg>")
    return "\n".join(parts)


os.makedirs("assets", exist_ok=True)
for path, cfg in CHARTS.items():
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_svg(cfg["title"], cfg["items"]))
    print(f"Wrote {path}")
