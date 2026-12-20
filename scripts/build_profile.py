"""Build the profile's self-contained SVG artwork (Python standard library only)."""
from pathlib import Path
from html import escape
import base64
import math

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'
BG, PANEL, LINE, WHITE, MUTED, ACCENT = '#101212', '#171a19', '#303633', '#f2f0e8', '#a9b1a9', '#cbf572'

def text(x, y, content, size=16, color=WHITE, weight=400, extra=''):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" {extra}>{escape(content)}</text>'

def svg(w, h, title, body, defs=''):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title">
<title id="title">{escape(title)}</title>
<defs>{defs}</defs>
<style>text{{font-family:Arial,Helvetica,sans-serif}}.mono{{font-family:Consolas,'Liberation Mono',monospace}}.orbit{{transform-origin:940px 230px;animation:orbit 24s linear infinite}}.counter{{transform-origin:940px 230px;animation:orbit 36s linear infinite reverse}}.float{{animation:float 8s ease-in-out infinite}}@keyframes float{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-6px)}}}}.pulse{{animation:pulse 4s ease-in-out infinite}}.flow{{stroke-dasharray:6 20;animation:flow 5s linear infinite}}@keyframes orbit{{to{{transform:rotate(360deg)}}}}@keyframes pulse{{0%,100%{{opacity:.35}}50%{{opacity:1}}}}@keyframes flow{{to{{stroke-dashoffset:-104}}}}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<rect width="{w}" height="{h}" rx="16" fill="{BG}"/>{body}</svg>'''

def write(name, content):
    (ASSETS / name).write_text(content, encoding='utf-8')

photo = base64.b64encode((ASSETS/'portrait-cutout.png').read_bytes()).decode()
body = f'<path d="M40 78H1160M40 428H1160" stroke="{LINE}"/>'
body += text(40, 48, 'RK / ENGINEERING LOG', 15, ACCENT, 600, 'class="mono" letter-spacing="2"')
body += text(1160, 48, 'SIGNALS → MODELS → SOFTWARE', 13, MUTED, 400, 'class="mono" text-anchor="end"')
body += text(37, 186, 'RAHUL', 103, WHITE, 800, 'letter-spacing="-6"')
body += text(37, 282, 'KUMAR', 103, WHITE, 800, 'letter-spacing="-6"')
body += f'<rect x="442" y="210" width="10" height="65" fill="{ACCENT}" class="pulse"/>'
body += text(43, 327, 'From messy signals to useful systems.', 24, WHITE)
body += text(43, 366, 'MACHINE LEARNING  /  SPEECH  /  FULL STACK', 14, MUTED, 400, 'class="mono" letter-spacing="1"')
body += f'<path d="M650 105V395" stroke="{LINE}"/>'
# Transparent portrait cutout; CSS moves its frame without changing the image.
body += f'<circle cx="940" cy="230" r="168" fill="none" stroke="{LINE}" stroke-dasharray="2 9"/>'
body += f'<g class="orbit"><circle cx="940" cy="230" r="151" fill="none" stroke="{ACCENT}" stroke-width="1" stroke-dasharray="230 719"/><circle cx="1091" cy="230" r="5" fill="{ACCENT}"/></g>'
body += f'<g class="counter"><ellipse cx="940" cy="230" rx="181" ry="139" fill="none" stroke="#66715c" stroke-dasharray="80 40 2 30"/><circle cx="759" cy="230" r="3" fill="{WHITE}"/></g>'
body += f'<g clip-path="url(#portrait)"><g class="float"><image x="735" y="78" width="410" height="382" xlink:href="data:image/png;base64,{photo}"/></g><rect x="735" y="355" width="410" height="50" fill="url(#fade)"/></g>'
body += f'<path d="M760 112V95H777M1102 95H1119V112M760 355V372H777M1102 372H1119V355" fill="none" stroke="{ACCENT}" stroke-width="2"/>'
body += text(940, 408, 'HUMAN IN THE LOOP', 12, ACCENT, 400, 'class="mono" text-anchor="middle" letter-spacing="3"')
body += text(43, 469, '01 / ECE @ BIT MESRA', 14, WHITE, 400, 'class="mono"')
body += text(430, 469, '02 / I-SURE · ILLINOIS TECH', 14, WHITE, 400, 'class="mono"')
body += text(910, 469, '03 / BUILD. EVALUATE. ITERATE.', 12, ACCENT, 400, 'class="mono" text-anchor="middle"')
write('hero.svg', svg(1200, 505, 'Rahul Kumar — machine learning, speech and full-stack software. ECE at BIT Mesra. I-SURE at Illinois Tech.', body, '<clipPath id="portrait"><rect x="730" y="80" width="420" height="325" rx="4"/></clipPath><linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#101212" stop-opacity="0"/><stop offset="1" stop-color="#101212"/></linearGradient>'))

projects = [
 ('project-cardmaxxing.svg','01 / PRODUCT ENGINEERING','CardMaxxing','Recommendations with receipts.', ['Deterministic ranking. Transparent scoring.', 'Typed API, PostgreSQL and a React interface.'], 'TYPESCRIPT / REACT / POSTGRESQL','rank'),
 ('project-research.svg','02 / APPLIED RESEARCH','Signals in the noise.','Colorectal cancer · Illinois Tech', ['An eight-stage, multi-omics research pipeline.', 'HPA, TCGA, single-cell data and LINCS L1000.'], 'PYTHON / SCIKIT-LEARN / MULTI-OMICS','network'),
 ('project-speech.svg','03 / SPEECH & REPRESENTATION','Learning from voice.','Parkinson’s speech research', ['Frozen Wav2Vec2 and WavLM representations.', 'Recurrent heads, attention and SVM baselines.'], 'PYTORCH / TRANSFORMERS / AUDIO','wave'),
 ('project-hawa.svg','04 / HACKATHON BUILD','Hawa Check','A better window for outdoor sport.', ['Air-quality guidance for sports complexes.', 'Next.js interface with a recorded-data preview.'], 'NEXT.JS / AWS AMPLIFY / TYPESCRIPT','window'),
]
for filename, label, title, sub, lines, stack, motif in projects:
    b = f'<rect x=".5" y=".5" width="579" height="299" rx="16" fill="{PANEL}" stroke="{LINE}"/>'
    b += text(28, 38, label, 11, ACCENT, 400, 'class="mono" letter-spacing="1.2"')
    b += text(28, 92, title, 33, WHITE, 700, 'letter-spacing="-1"')
    b += text(28, 122, sub, 16, MUTED)
    b += text(28, 182, lines[0], 16, WHITE) + text(28, 208, lines[1], 16, WHITE)
    b += f'<path d="M28 238H552" stroke="{LINE}"/>'
    b += text(28, 272, stack, 10.5, MUTED, 400, 'class="mono" letter-spacing=".5"')
    b += text(548, 273, '↗', 24, ACCENT, 400, 'text-anchor="end"')
    if motif == 'rank':
        for i, width in enumerate([42,32,22]):
            b += f'<rect x="{539-width}" y="{54+i*14}" width="{width}" height="5" rx="2" fill="{ACCENT}" opacity="{.85-i*.2}"/>'
    elif motif == 'network':
        b += f'<path d="M498 60L540 79L505 100L498 60L540 55L540 79" stroke="{ACCENT}" fill="none" opacity=".6"/>'
        for x,y in [(498,60),(540,79),(505,100),(540,55)]: b += f'<circle cx="{x}" cy="{y}" r="3" fill="{ACCENT}"/>'
    elif motif == 'wave':
        for i in range(12):
            h=8+30*math.sin(i*.9)**2
            b+=f'<path d="M{494+i*4} {78-h/2}v{h}" stroke="{ACCENT}" stroke-width="2"/>'
    else:
        b += f'<circle cx="520" cy="78" r="23" fill="none" stroke="{ACCENT}" stroke-dasharray="90 55"/><path d="M493 78H548M520 51V105" stroke="{ACCENT}" opacity=".35"/>'
    write(filename, svg(580,300, f'{title} {sub}. {" ".join(lines)}', b))

# A looping signal trace connects the profile's research and software themes.
b=text(35, 43, 'THE LOOP', 12, ACCENT, 400, 'class="mono" letter-spacing="2"')
b+=text(35, 83, 'Question. Build. Measure. Repeat.', 31, WHITE, 700, 'letter-spacing="-.5"')
points=' '.join(f'{600+i*4},{66+math.sin(i*.2)*math.sin(i*.045)*24}' for i in range(135))
b+=f'<polyline points="{points}" fill="none" stroke="{LINE}" stroke-width="2"/><polyline points="{points}" fill="none" stroke="{ACCENT}" stroke-width="2" class="flow"/>'
write('signal.svg', svg(1200,120,'Question. Build. Measure. Repeat. Animated signal trace.',b))
print('Built six SVG assets; animations respect prefers-reduced-motion.')
