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

# Five-column bitmap alphabet. Chinese date glyphs use an 11-column grid.
PIX = dict(line.split() for line in '''T 1f040404040404
O 0e11111111110e
D 1e11111111111e
A 0e11111f111111
Y 11110a04040404
E 1f10101e10101f
R 1e11111e141211
M 111b1515111111
N 11191915131311
H 1111111f111111
0 0e11131519110e
1 040c040404040e
2 0e11010204081f
3 1e01010e01011e
4 02060a121f0202
5 1f101e0101110e
6 06101e1111110e
7 1f010204080808
8 0e11110e11110e
9 0e1111110f010e
/ 01010204081010
. 00000000000606
% 19190204081313
- 0000001f000000'''.splitlines())
CN = {
 '月':[0x1fe,0x102,0x102,0x1fe,0x102,0x102,0x1fe,0x102,0x102,0x202,0x406],
 '日':[0x1fc,0x104,0x104,0x104,0x104,0x1fc,0x104,0x104,0x104,0x104,0x1fc],
 '星':[0x1fc,0x104,0x1fc,0x104,0x1fc,0x120,0x3fe,0x420,0x1fc,0x020,0x7ff],
 '期':[0x240,0x7df,0x251,0x3d1,0x25f,0x3d1,0x251,0x7df,0x011,0x251,0x423],
 '一':[0]*5+[0x7ff], '二':[0,0,0x1fc]+[0]*5+[0x7ff],
 '三':[0,0x3fe,0,0,0,0x1fc,0,0,0,0x7ff],
 '四':[0,0x7ff,0x491,0x491,0x491,0x493,0x509,0x401,0x401,0x7ff],
 '五':[0,0x3fe,0x080,0x080,0x3fc,0x084,0x104,0x104,0x104,0x7ff],
 '六':[0x040,0x020,0,0x7ff,0,0x088,0x088,0x104,0x202,0x401]
}

def pixels(label,x,y,size,color='currentColor'):
    path=[]
    for c in label:
        if c==' ':
            x+=4*size
            continue
        w=11 if c in CN else 5
        rows=CN[c] if c in CN else bytes.fromhex(PIX[c])
        for r,row in enumerate(rows):
            for col in range(w):
                if row & (1 << (w-col-1)):
                    path.append(f'M{x+col*size} {y+r*size}h{size}v{size}h-{size}z')
        x+=(w+1)*size
    return f'<path fill="{color}" d="{"".join(path)}"/>'

def draw(d):
    digits=d.strftime('%Y%m%d')
    day=d.timetuple().tm_yday
    total=d.replace(month=12,day=31).timetuple().tm_yday
    weekday='一二三四五六日'[d.weekday()]
    parts=[f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="830" height="212" viewBox="0 0 830 212" shape-rendering="crispEdges">
    <title>Today · {d.isoformat()} · 星期{weekday} · {day}/{total}</title>
    <style>svg{{color:#775b99}}@media(prefers-color-scheme:dark){{svg{{color:#dec8ff}}}}</style>
    <defs>
      <path id="spark" d="M-1-7h2v4h2v2h4v2h-4v2H1v4h-2V3h-2V1h-4v-2h4v-2h2z"/>
      <path id="plus" d="M-1-4h2v3h3v2H1v3h-2V1h-3v-2h3z"/>
      <path id="dot" d="M-2-2h4v4h-4z"/>
    </defs>
    {pixels('TODAY',34,39,6,'#976abb')}
    {pixels('TODAY',31,35,6,'#fa8eb4')}
    <g transform="translate(218 40) scale(3)">
    <path fill="#d54e87" d="M1 1h4v1h1v1h1V2h1V1h4v1h1v5h-1v1h-1v1h-1v1H9v1H8v1H7v1H6v-1H5v-1H4v-1H3V9H2V8H1V7H0V2h1z"/>
    <path fill="#ff93b6" d="M1 1h4v1h1v1h1V2h1V1h4v5h-1v1h-1v1H9v1H8v1H7v1H6v-1H5V9H4V8H3V7H2V6H1z"/>
    <path fill="#ffe6f5" d="M2 2h2v1H3v1H2z"/></g>
    {pixels(d.strftime('%m'),32,101,2)}{pixels('月',59,97,2)}
    {pixels(d.strftime('%d'),89,101,2)}{pixels('日',115,97,2)}
    {pixels('星期'+weekday,184,97,2)}
    {pixels(f'DAY {day:03}/{total}',32,162,2)}
    {pixels(f'{day/total:.1%}',186,162,2)}
    {pixels('YEAR',397,180,2)}{pixels('MONTH',591,180,2)}{pixels('DAY',741,180,2)}''']
    for i in range(28):
        color=('#f488ae' if i<14 else '#b68ae0') if i<round(day/total*28) else '#e4dbf2'
        parts.append(f'<rect x="{32+i*8}" y="136" width="6" height="11" fill="{color}"/>')
    particles = {
        'spark': [(16,25),(276,84),(303,177),(391,22),(546,102),(684,27),(818,65),(688,188),(152,196)],
        'plus': [(95,15),(224,22),(14,125),(282,142),(332,27),(487,17),(584,26),(742,15),(820,159),(531,186),(362,196),(47,193)],
        'dot': [(29,12),(67,22),(172,11),(263,31),(14,77),(153,92),(20,183),(98,202),(240,193),(288,51),(295,112),(315,16),(428,11),(540,29),(629,12),(707,19),(797,32),(812,118),(800,196),(719,202),(568,176),(471,201),(324,190)]
    }
    for i,(kind,x,y) in enumerate((k,x,y) for k,points in particles.items() for x,y in points):
        color=['#f5ab42','#f97fa9','#ab82ef','#65c7da','#ec85c8'][i%5]
        duration=1.65+(i*7%13)*.11
        phase=(i*.618%1)*duration
        parts.append(f'<use xlink:href="#{kind}" x="{x}" y="{y}" fill="{color}"><animate attributeName="opacity" values=".08;.4;1;1;.32;.08;.08" keyTimes="0;.15;.24;.34;.51;.64;1" dur="{duration:.2f}s" begin="-{phase:.2f}s" repeatCount="indefinite"/></use>')
    for i, n in enumerate(digits):
        x, y, png = ACTORS[i % len(ACTORS)]
        left = 302+i*60 + 20*(i>=4) + 18*(i>=6)
        parts.append(f'<g transform="translate({left} 39) scale(1.25)" shape-rendering="crispEdges"><g><animateTransform attributeName="transform" type="translate" values="0 0;0 -1;0 -2;0 -3;0 -2;0 -1;0 0;0 0;0 0;0 0;0 0;0 0" dur="2.6s" begin="-{(8-i%8)*0.16:.2f}s" calcMode="discrete" repeatCount="indefinite"/>')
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
