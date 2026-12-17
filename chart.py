"""Generate the README graphic from reducer output with no plotting packages."""
from pathlib import Path
from demo import run, sample


def chart():
    rows = []
    for job in (2, 3):
        for line in run(job, sample()).splitlines():
            name, *_, count = line.split("\t")
            rows.append((job, name, int(count)))
    body = ['<svg xmlns="http://www.w3.org/2000/svg" width="720" height="242" viewBox="0 0 720 242">',
            '<title>Counts by region in the fictional sample</title>',
            '<style>text{font:15px sans-serif;fill:#61748c}.heading{font-weight:bold;font-size:17px}</style>']
    for i, (job, label, count) in enumerate(rows):
        y = 65 + i * 36 + (10 if job == 3 else 0)
        color = "#12887b" if job == 2 else "#4784d4"
        body.append(f'<text x="12" y="{y}">{"State field" if job == 2 else "Coordinates"}</text>')
        body.append(f'<text x="152" y="{y}">{label}</text>')
        body.append(f'<rect x="280" y="{y-15}" width="{120*count}" height="19" rx="4" fill="{color}"/>')
        body.append(f'<text x="{292+120*count}" y="{y}">{count}</text>')
    body.extend(['<text class="heading" x="12" y="26">Daytime keyword matches · synthetic records</text>', '</svg>'])
    return "\n".join(body) + "\n"


if __name__ == "__main__":
    target = Path(__file__).parent / "docs" / "counts.svg"
    target.parent.mkdir(exist_ok=True)
    target.write_bytes(chart().encode())
