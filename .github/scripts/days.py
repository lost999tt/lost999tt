"""Animate eight unique sign holders showing today's date (YYYYMMDD, UTC+8). No external dependencies."""
from pathlib import Path
from datetime import datetime, timedelta, timezone
import json

ROOT = Path(__file__).resolve().parents[2]
TODAY = datetime.now(timezone(timedelta(hours=8))).date()
ACTORS = json.loads(Path(__file__).with_name('characters.json').read_text(encoding='utf-8'))
FONT = [
 '1c3663636363361c','0c1c3c0c0c0c0c3f','3e6303030e38707f','3e63031e0363633e','070f1b33637f0303',
 '7e60607e0303633e','1e30607e6363633e','7f6303060c181818','3e63633e6363633e','3e6363633f03063e'
]

def draw(d):
    digits = d.strftime('%Y%m%d')
    width = len(digits) * 47
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{width*2}" height="216" viewBox="0 0 {width} 108" shape-rendering="crispEdges">',
        f'<title>{d.strftime("%Y-%m-%d")}</title>'
    ]
    for i, n in enumerate(digits):
        x, y, png = ACTORS[i % len(ACTORS)]
        parts.append(f'<g transform="translate({1+i*47} 5)"><g><animateTransform attributeName="transform" type="translate" values="0 0;0 -1;0 -2;0 -3;0 -2;0 -1;0 0;0 0;0 0;0 0;0 0;0 0" dur="2.6s" begin="-{(8-i%8)*0.16:.2f}s" calcMode="discrete" repeatCount="indefinite"/>')
        parts.append(f'<image width="45" height="100" style="image-rendering:pixelated" xlink:href="data:image/png;base64,{png}"/>')
        path = []
        for row, bits in enumerate(bytes.fromhex(FONT[int(n)])):
            for col in range(7):
                if bits & (64 >> col):
                    path.append(f'M{x+col*2} {y+row*2}h2v2h-2z')
        parts.append('<path fill="#101018" d="' + ''.join(path) + '"/></g></g>')
    return ''.join(parts) + '</svg>\n'

if __name__ == '__main__':
    (ROOT / 'assets/days.svg').write_text(draw(TODAY), encoding='utf-8')
