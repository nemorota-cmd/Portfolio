#!/usr/bin/env python3
"""Writes _reel/showreel_premiere.xml (Final Cut Pro 7 XML) from the CUTS in make_reel.py.
Premiere Pro: File > Import > showreel_premiere.xml. Clips point to the original files in media/."""
import os, json, subprocess, importlib.util
from xml.sax.saxutils import escape
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'make_reel.py')).read().split('# ---- render')[0]
g = {'os': os, '__file__': os.path.join(HERE, 'make_reel.py')}; exec(src, g)
F, FOCUS, FIT, W, H, FPS, BPM = g['F'], g['FOCUS'], g['FIT'], g['W'], g['H'], g['FPS'], g['BPM']
TL = g['timeline']()
MAC = '/Users/rota/Documents/nemo-rota-website/media/'
def probe(p):
    o = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
        'stream=width,height,r_frame_rate,nb_frames:format=duration', '-of', 'json', p], capture_output=True, text=True).stdout)
    s = o['streams'][0]; n, d = map(int, s['r_frame_rate'].split('/'))
    return s['width'], s['height'], n / d, float(o['format']['duration'])
def rate(fps):
    tb = round(fps); ntsc = 'TRUE' if abs(fps - tb) > 0.01 else 'FALSE'
    return f'<rate><timebase>{tb}</timebase><ntsc>{ntsc}</ntsc></rate>', tb
files, items, markers = {}, [], []
for i, (k, ss, start, nf, name) in enumerate(TL):
    rel = F[k]; w, h, fps, dur = probe(os.path.join(ROOT, 'media', rel))
    r, tb = rate(fps)
    fid = 'file-' + k
    if fid not in files:
        files[fid] = f'''<file id="{fid}"><name>{escape(os.path.basename(rel))}</name><pathurl>file://localhost{escape(MAC + rel).replace(' ', '%20')}</pathurl>{r}<duration>{int(dur*tb)}</duration><media><video><samplecharacteristics><width>{w}</width><height>{h}</height></samplecharacteristics></video></media></file>'''
        fx = files[fid]
    else:
        fx = f'<file id="{fid}"/>'
    sc = H / h if k in FIT else max(W / w, H / h)
    fxk, fyk = FOCUS.get(k, (.5, .5))
    ox = 0 if k in FIT else (0.5 - fxk) * (w * sc - W) / W
    oy = 0 if k in FIT else (0.5 - fyk) * (h * sc - H) / H
    end = start + nf
    cin = round(ss * tb); cout = cin + round(nf / FPS * tb)
    items.append(f'''<clipitem id="clip-{i}"><name>{escape(name)} — {escape(k)}</name><duration>{int(dur*tb)}</duration>{r}<start>{start}</start><end>{end}</end><in>{cin}</in><out>{cout}</out>{fx}
<filter><effect><name>Basic Motion</name><effectid>basic</effectid><effectcategory>motion</effectcategory><effecttype>motion</effecttype><mediatype>video</mediatype>
<parameter><parameterid>scale</parameterid><name>Scale</name><valuemin>0</valuemin><valuemax>1000</valuemax><value>{sc*100:.2f}</value></parameter>
<parameter><parameterid>center</parameterid><name>Center</name><value><horiz>{ox:.4f}</horiz><vert>{oy:.4f}</vert></value></parameter>
</effect></filter></clipitem>''')
    if not markers or markers[-1][1] != name: markers.append((start, name))
total = TL[-1][2] + TL[-1][3]
beat = 60 / BPM
bars = [(round(n * 4 * beat * FPS), f'Bar {n+1} · {BPM} BPM') for n in range(int(total / FPS / beat / 4) + 1)]
mk = ''.join(f'<marker><name>{escape(n)}</name><comment></comment><in>{s}</in><out>-1</out></marker>' for s, n in sorted(markers + bars))
xml = f'''<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE xmeml>
<xmeml version="4"><sequence id="seq"><name>Némo Rota — Showreel intro</name><duration>{total}</duration><rate><timebase>{FPS}</timebase><ntsc>FALSE</ntsc></rate>
{mk}
<media><video><format><samplecharacteristics><width>{W}</width><height>{H}</height><pixelaspectratio>square</pixelaspectratio><rate><timebase>{FPS}</timebase><ntsc>FALSE</ntsc></rate></samplecharacteristics></format>
<track>{''.join(items)}</track></video></media></sequence></xmeml>
'''
out = os.path.join(HERE, 'showreel_premiere.xml'); open(out, 'w').write(xml)
print('written', out, len(items), 'clips', total, 'frames')
