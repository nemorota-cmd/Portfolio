#!/usr/bin/env python3
"""Builds media/intro/showreel.mp4 (1920x1080) + showreel-720.mp4 + poster from the site's own clips.
Edit the CUTS list (file, start second, duration) and run:  python3 _reel/make_reel.py"""
import subprocess, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M = lambda p: os.path.join(ROOT, 'media', p)
HG='under-armour-heatgear/instasave-website-'
F = {
 'exp': 'experimentation/experimentation-film.mp4', 'expblue': 'experimentation/experimentation-v01-loop.mp4',
 'fire': 'the-martinez-brothers-impressions/instasave-website-aqm15gbckibedkkcwkn1qzcfihsg-maczshk-jjijbpqlew7-ld8btvwb1ypckwvulbiw-cq7jlbirnsyhufbpgqxmgl-pf9jycasqc.mp4',
 'rain': 'the-martinez-brothers-impressions/instasave-website-aqnqenhvaq4660qtasbz2aikar1-bktoojxfn-rdifeydbkcu6e1ly-e5lqzuhha6hwhz5piv9k8bwouk-fylztdvxiw9utx7pxspfi.mp4',
 'archer': 'under-armour-bouncy-tee/instasave-website-aqmisvl7vffasokq4tohb11uhmhtjeze4t7zomz87wl3u2wqypfx6ptaw5rwgcuw5lc2fluiqq75oidu6elxol2lrhvcyvwplmuvpsi.mp4',
 'velorun': 'under-armour-velociti/instasave-website-aqp6mgspteriuzowxvrbjmyrakwh5lgxxwgjxj5dav-z5fe-yo9uk7rii7c8u5w2lx6-thfgg8iupilfvpqlfpholuyyvaubveeoega.mp4',
 'velo': 'under-armour-velociti/instasave-website-aqnrke2flt1kqgeq32w-1qdoxf11aqk2yuqk3r9obpseuztnk69qqovgazyifawg7xqyoootmf7t4muirt2sg0sgclvdi-oyyq52z6a.mp4',
 'micro': HG+'aqmol9mmfq3pwwtsdr190icpjaz3ovszonbkepvg7jynfehqdpthikapmbjd6mqzz4o3so4rto89waeixmeozuax0asegogwudifolg.mp4',
 'tee': HG+'aqncq0utskkuhh2-ljlhzivcggax8liwwbztu8xcslgcg-nqgsmx45uadhn8qhcnu9e60uv609uch7g3pvcotd33lqbc8omqptcn9l8.mp4',
 'lights': HG+'aqpcmdfe5elovviv-ac7zxtn0-yfaeljjsq-d6hb9jfnbo4ncb6t-zebyxrqqbetccl9xgd2as6eudftuxsdg9nnqgd8wul2x2xk9fs.mp4',
 'labglass': 'under-armour-coldgear/instasave-website-aqppcfgspabdjmutjy-wglxwkpgukjwjfrwggaifhe6emcfvmks6kgrrm1xohx2xwukmyvtblqx4ai2rkcgeckzqojjxhl2ipvwcvnq.mp4',
 'lab': 'under-armour-coldgear/instasave-website-aqppcfgspabdjmutjy-wglxwkpgukjwjfrwggaifhe6emcfvmks6kgrrm1xohx2xwukmyvtblqx4ai2rkcgeckzqojjxhl2ipvwcvnq.mp4',
 'fabric': 'under-armour-innovations-series/under-armour-innovations-series-v04-loop.mp4',
 'tape': 'nike-piel/nike-piel-nv01-loop.mp4',
 'disc': 'traxx/traxx-v04-loop.mp4', 'xlogo': 'traxx/traxx-v06-loop.mp4',
 'way': 'way-tv/way-tv-v01-loop.mp4', 'flower': 'circa/circa-v06-loop.mp4', 'phones': 'circa/circa-v04-loop.mp4',
 'dn8': 'nike-dn8/dn8-2025-full.mp4', 'dn8b': 'nike-dn8/dn8-2025-v02-loop.mp4', 'dn8red': 'nike-dn8/dn8-2025-v04-loop.mp4', 'flag': 'nike-dn8/dn8-2025-v06-loop.mp4',
 'salomon': 'salomon/salomon-nv02-loop.mp4', 'salglow': 'salomon/salomon-nv04-loop.mp4',
 'halored': 'under-armour-halo/under-armour-halo-nv04-loop.mp4', 'forest': 'under-armour-halo/under-armour-halo-nv02-loop.mp4',
 'desert': 'under-armour-halo/under-armour-halo-nv03-loop.mp4', 'football': 'under-armour-halo/under-armour-halo-nv06-loop.mp4',
 'pink': 'complex-blackpink/complex-blackpink-full.mp4', 'cnike': 'complex-nike/complex-nike-full.mp4',
 'perp': 'perplexity/perplexity-v01-loop.mp4',
 'pm': 'polymarket-conor/polymarket-conor-film.mp4', 'wil': 'wilson-endure/wilson-endure-film.mp4',
 'live': 'max-style/max-style-live-01-loop.mp4',
 **{k: 'under-armour-coldgear-new-gen/' + v for k, v in dict(ng01='01.mov', ng01b='01-2.mov', ng02='02.mov', ng02b='02-2.mov', ng03b='03-2.mov', ng04='04.mov', ng05='05.mov', ng06='06.mov').items()},
 'halo7': 'under-armour-halo/under-armour-halo-nv07-loop.mp4',
 'inno2': 'under-armour-innovations-series/under-armour-innovations-series-v02-loop.mp4',
 **{f'u{i}': f'unvrs/unvrs-v0{i}-loop.mp4' for i in range(1, 8)},
 **{f'm5_{i:02d}': f'max-style/max-style-o512-{i:02d}-loop.mp4' for i in range(1, 21)},
 **{f'm4_{i:02d}': f'max-style/max-style-o412-{i:02d}-loop.mp4' for i in range(1, 16)}, 'numoda': 'numoda/numoda-v02-loop.mp4', 'layers': 'layer/layer-v02-loop.mp4',
}
# Cut to the beat: "ecstacy" type beat, 160 BPM, 45 s taken from 0:19.555 (7 bars of build, the drop at 10.5 s, 23 bars of drop)
BPM, LENGTH = 160, 45.0
MUSIC, MUSIC_START = '_reel/music.mp3', 19.555
# (clip, start s in the source, length in BEATS, project name) — every cut matches the next by shape, subject or motion
CUTS = [
 # build · 7 bars · silhouettes, smoke, stares
 ('pm',      0.0, 4, 'Polymarket × Conor McGregor'),       # back to camera, dark →
 ('archer',  1.4, 4, 'Under Armour Bouncy Tee'),           # → silhouette with the bow
 ('ng01',    0.0, 4, 'Under Armour ColdGear New Gen'),                              # → player coming out of the smoke
 ('wil',    13.8, 4, 'Wilson Endure'),                     # → shadow on the white sheet
 ('exp',     8.0, 4, 'Experimentation'),                   # → rider in the fire
 ('ng02',    0.5, 4, 'Under Armour ColdGear New Gen'),                              # → hand in the snow
 ('wil',     3.0, 4, 'Wilson Endure'),                     # stare, eyes up … DROP
 # drop · the shout, data, circles
 ('ng06',    1.4, 2, 'Under Armour ColdGear New Gen'),                              # the shout on the drop
 ('wil',    25.0, 2, 'Wilson Endure'),                     # face in data boxes
 ('wil',    16.0, 2, 'Wilson Endure'),                     # court in data boxes
 ('m5_02',   1.0, 2, 'Max Styler - Stage Visual'),         # eye →
 ('micro',   1.3, 2, 'Under Armour HeatGear'),             # → face in a round lens
 ('tri_globe', 0, 2, 'UNVRS'),                             # → wireframe globe
 ('disc',    0.8, 2, 'Traxx'),                             # → disc
 ('tape',    0.6, 2, 'Nike × Piel Esposito'),              # → ring
 # MAX burst → ice and faces
 ('dn8red',  0.2, 1, 'Nike DN8'),                          # ring → twisting red spiral
 ('dn8',    10.2, 1, 'Nike DN8'),                          # → red streaks
 ('m5_10',   1.0, 1, 'Max Styler - Stage Visual'),
 ('m5_11',   1.0, 1, 'Max Styler - Stage Visual'),
 ('dn8',     7.6, 2, 'Nike DN8'),                          # red shoe flying on white
 ('ng03b',   0.3, 2, 'Under Armour ColdGear New Gen'),                              # ice shatters →
 ('ng05',    0.3, 2, 'Under Armour ColdGear New Gen'),                              # → face in the particles
 ('wil',    22.0, 2, 'Wilson Endure'),                     # → face close-up
 ('ng04',    0.3, 2, 'Under Armour ColdGear New Gen'),     # → face in the dark
 ('way',     1.0, 2, 'Way TV'),                            # oval logo
 # products
 ('tri_case',  0, 2, 'UNVRS'),                             # suitcase on a lit floor →
 ('dn8b',    0.0, 2, 'Nike DN8'),                          # → shoe on white
 ('salomon', 0.8, 2, 'Salomon'),
 ('velo',    0.3, 2, 'Under Armour Velociti'),
 ('salglow', 1.1, 1, 'Salomon'),                           # red-lit shoe →
 ('halored', 1.5, 1, 'Under Armour Halo'),                 # → red glowing shoe
 ('flag',    0.8, 2, 'Nike DN8'),                          # red cloth →
 ('halo7',   2.1, 2, 'Under Armour Halo'),                 # → red cleats on the turf
 ('pink',    8.3, 2, 'Complex × Blackpink'),
 # bodies in motion
 ('ng01b',   0.6, 2, 'Under Armour ColdGear New Gen'),                              # running in the rain →
 ('desert',  1.3, 2, 'Under Armour Halo'),                 # → runner, same direction
 ('forest',  0.9, 2, 'Under Armour Halo'),
 ('ng02b',   0.3, 2, 'Under Armour ColdGear New Gen'),                              # runner → thermal image
 ('wil',    20.0, 2, 'Wilson Endure'),                     # serve
 ('football',1.0, 2, 'Under Armour Halo'),                 # arm up
 ('perp',    1.2, 2, 'Perplexity Orchestrate Greatness'),
 ('rain',    4.5, 2, 'The Martinez Brothers Impressions'),
 # live, screens, labs
 ('live',    0.0, 2, 'Max Styler - Stage Visual'),
 ('tri_screen',0, 2, 'UNVRS'),                             # computer →
 ('phones',  9.0, 2, 'Circa'),                             # → phones
 ('cnike',   8.3, 2, 'Complex × Nike'),                    # glass box →
 ('inno2',   1.0, 2, 'Under Armour ColdGear'),             # → glass flask
 ('labglass',1.4, 2, 'Under Armour ColdGear'),             # → glassware
 ('lights',  0.9, 2, 'Under Armour HeatGear'),             # ceiling lights
 ('tee',     1.2, 2, 'Under Armour HeatGear'),             # hands
 # ending
 ('ng06',    0.0, 4, 'Under Armour ColdGear New Gen'),                              # UA logo on the field
 ('exp',    20.6, 8, 'Experimentation'),                   # white horse, fade out — 45 s
]
FIT = {'disc', 'tape'}   # black backgrounds: shown whole on black; everything else is cropped to 16:9
# UNVRS is vertical: three clips side by side fill the 16:9 frame instead of cropping one
TRI = {
 'tri_globe':  [('u5', 2.5), ('u1', 6.8), ('u7', 2.2)],   # globe · x-ray · wall of screens
 'tri_case':   [('u2', 0.0), ('u2', 7.4), ('u2', 15.0)],  # the suitcase, three states
 'tri_screen': [('u6', 5.0), ('u7', 4.4), ('u6', 7.5)],   # computer · screens · computer
}   # black-background clips: shown whole on black instead of cropped
W, H, FPS = 1920, 1080, 25
def timeline():
    """[(clip, source start s, first frame, number of frames, name)] — cuts snapped to the nearest frame of each beat, total = LENGTH"""
    beat = 60 / BPM; out = []; b = 0; total = round(LENGTH * FPS)
    for i, (k, ss, nb, name) in enumerate(CUTS):
        f0 = round(b * beat * FPS); b += nb
        f1 = total if i == len(CUTS) - 1 else round(b * beat * FPS)
        out.append((k, ss, f0, f1 - f0, name))
    return out
# where the subject is when a clip is cropped to 16:9: (x, y) from 0 (left/top) to 1 (right/bottom), .5 = centre
FOCUS = {'live': (.5, .72), 'u2': (.5, .62), 'u6': (.5, .45), 'u5': (.5, .45), 'rain': (.5, .02), 'fire': (.5, .03), 'flag': (.5, .2), 'football': (.5, .3), 'numoda': (.5, .4), 'dn8': (.5, .55)}   # where to keep the frame when cropping tall clips (0 = top, .5 = centre, 1 = bottom)
# ---- render (everything above is also read by make_premiere_xml.py) ----
tmp = os.path.join(ROOT, '_reel', 'seg'); os.makedirs(tmp, exist_ok=True)
out = os.path.join(ROOT, '_reel', 'out'); os.makedirs(out, exist_ok=True)
def run(a): subprocess.run(a, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
lst = []
TL = timeline()
for i, (k, ss, f0, nf, _) in enumerate(TL):
    o = os.path.join(tmp, f'{i:02d}.mp4')
    # wide clips fill the frame; tall clips sit centred on black
    # every clip fills the 16:9 frame (scaled up and cropped)
    fx, fy = FOCUS.get(k, (.5, .5))
    if k in FIT:
        vf = f"scale=-2:{H}:flags=lanczos,pad={W}:{H}:(ow-iw)/2:0:black,setsar=1,fps={FPS},format=yuv420p"
    else:
        vf = (f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}:(iw-{W})*{fx}:(ih-{H})*{fy},"
              f"setsar=1,fps={FPS},format=yuv420p")
    if k in TRI:
        ins = []
        for kk, s0 in TRI[k]: ins += ['-ss', str(s0), '-i', M(F[kk])]
        w3 = W // 3
        fc = ''.join(f'[{j}:v]scale=-2:{H}:flags=lanczos,crop={w3}:{H},setsar=1,fps={FPS}[p{j}];' for j in range(3))
        fc += f'[p0][p1][p2]hstack=3,pad={W}:{H}:(ow-iw)/2:0,format=yuv420p'
        run(['ffmpeg', '-y'] + ins + ['-frames:v', str(nf), '-an', '-filter_complex', fc,
             '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', o])
    else:
        run(['ffmpeg', '-y', '-ss', str(ss), '-i', M(F[k]), '-frames:v', str(nf), '-an', '-vf', vf,
             '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', o])
    lst.append(f"file '{o}'")
    print(f'{i+1}/{len(CUTS)}', k, flush=True)
open(os.path.join(tmp, 'list.txt'), 'w').write('\n'.join(lst))
total = LENGTH
full = os.path.join(tmp, 'full.mp4')
run(['ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', os.path.join(tmp, 'list.txt'),
     '-vf', f'fade=in:0:12,fade=out:st={total-1.5:.2f}:d=1.5', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', full])
AUD = ['-ss', str(MUSIC_START), '-t', str(LENGTH), '-i', os.path.join(ROOT, MUSIC)]
AF = ['-map', '0:v', '-map', '1:a', '-af', f'afade=out:st={LENGTH-1.5}:d=1.5', '-c:a', 'aac', '-b:a', '160k', '-shortest']
run(['ffmpeg', '-y', '-i', full] + AUD + AF + ['-frames:v', str(round(LENGTH * FPS)), '-c:v', 'libx264', '-preset', 'medium', '-crf', '24', '-maxrate', '6M', '-bufsize', '12M',
     '-pix_fmt', 'yuv420p', '-movflags', '+faststart', os.path.join(out, 'showreel.mp4')])
run(['ffmpeg', '-y', '-i', full] + AUD + AF + ['-frames:v', str(round(LENGTH * FPS)), '-vf', 'scale=1280:720', '-c:v', 'libx264', '-preset', 'medium', '-crf', '26', '-maxrate', '2.5M', '-bufsize', '5M',
     '-pix_fmt', 'yuv420p', '-movflags', '+faststart', os.path.join(out, 'showreel-720.mp4')])
run(['ffmpeg', '-y', '-ss', '0.6', '-i', full, '-frames:v', '1', '-vf', 'scale=1280:-2', '-q:v', '5', os.path.join(out, 'showreel-poster.jpg')])
# cue list for the on-screen project names
cues = []
for k, ss, f0, nf, name in TL:
    if not cues or cues[-1][1] != name: cues.append([round(f0 / FPS, 2), name])
import json; open(os.path.join(out, 'cues.json'), 'w').write(json.dumps(cues, ensure_ascii=False))
print('done', round(total, 1), 's')
# contact sheet: the middle frame of every cut, to check the framing
for i, (k, ss, f0, nf, _) in enumerate(TL):
    run(['ffmpeg', '-y', '-ss', f'{nf/2/FPS:.2f}', '-i', os.path.join(tmp, f'{i:02d}.mp4'), '-frames:v', '1', '-vf', 'scale=320:-2', os.path.join(tmp, f'm{i:02d}.jpg')])
cols = 7; rows = -(-len(TL) // cols)
run(['ffmpeg', '-y', '-framerate', '1', '-i', os.path.join(tmp, 'm%02d.jpg'), '-vf', f'tile={cols}x{rows}:padding=4', '-frames:v', '1', os.path.join(out, 'cuts.jpg')])
print('sheet ok')
