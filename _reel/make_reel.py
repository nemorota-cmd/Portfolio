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
 'perp': 'perplexity/perplexity-v01-loop.mp4', 'numoda': 'numoda/numoda-v02-loop.mp4', 'layers': 'layer/layer-v02-loop.mp4',
}
# (clip, start s, duration s, project name) — every cut matches the next by shape, subject or motion
CUTS = [
 ('exp',      8.0, 2.0, 'Experimentation'),                 # fire, rider →
 ('fire',     0.4, 1.0, 'The Martinez Brothers Impressions'),# → fireworks
 ('archer',   2.2, 1.2, 'Under Armour Bouncy Tee'),          # dark silhouette →
 ('micro',    0.9, 1.1, 'Under Armour HeatGear'),            # → dark silhouette at the microscope → face in a round lens
 ('tape',     0.6, 1.1, 'Nike × Piel Esposito'),             # circle → ring
 ('disc',     0.8, 1.0, 'Traxx'),                            # ring → disc
 ('way',      1.0, 1.0, 'Way TV'),                           # disc → oval
 ('dn8b',     0.0, 1.0, 'Nike DN8'),                         # oval on white → shoe on white
 ('salomon',  0.8, 1.1, 'Salomon'),                          # shoe → shoe
 ('velo',     0.3, 1.0, 'Under Armour Velociti'),            # shoe → shoe
 ('salglow',  1.0, 0.9, 'Salomon'),                          # red-lit shoe →
 ('halored',  1.45, 0.65, 'Under Armour Halo'),              # → red glowing shoe
 ('flag',     0.8, 1.1, 'Nike DN8'),                         # red → red cloth
 ('pink',     8.3, 1.2, 'Complex × Blackpink'),              # cloth → fur
 ('forest',   0.9, 1.0, 'Under Armour Halo'),                # running →
 ('desert',   1.3, 0.9, 'Under Armour Halo'),                # → running, same direction
 ('velorun',  1.6, 0.8, 'Under Armour Velociti'),            # → feet
 ('perp',     1.2, 1.0, 'Perplexity Orchestrate Greatness'), # → runner in the tunnel
 ('football', 1.0, 1.1, 'Under Armour Halo'),                # → body in motion
 ('rain',     4.5, 1.2, 'The Martinez Brothers Impressions'),# → body in motion
 ('numoda',   0.55, 0.8, 'NuModa'),
 ('cnike',    8.3, 1.0, 'Complex × Nike'),                   # glass box →
 ('labglass', 1.4, 0.9, 'Under Armour ColdGear'),            # → glassware
 ('lab',      0.0, 0.8, 'Under Armour ColdGear'),            # lab under ceiling lights →
 ('lights',   0.9, 0.9, 'Under Armour HeatGear'),            # → same lights switching on
 ('tee',      1.2, 1.1, 'Under Armour HeatGear'),            # hands →
 ('expblue',  2.2, 1.3, 'Experimentation'),                  # falling body
 ('exp',     20.6, 2.0, 'Experimentation'),                  # white horse, fade out
]
FIT = {'tape', 'disc'}   # black-background clips: shown whole on black instead of cropped
W, H, FPS = 1920, 1080, 25
tmp = os.path.join(ROOT, '_reel', 'seg'); os.makedirs(tmp, exist_ok=True)
out = os.path.join(ROOT, '_reel', 'out'); os.makedirs(out, exist_ok=True)
def run(a): subprocess.run(a, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
lst = []
# where the subject is when a clip is cropped to 16:9: (x, y) from 0 (left/top) to 1 (right/bottom), .5 = centre
FOCUS = {'rain': (.5, .02), 'fire': (.5, .03), 'flag': (.5, .2), 'football': (.5, .3), 'numoda': (.5, .4), 'dn8': (.5, .55)}   # where to keep the frame when cropping tall clips (0 = top, .5 = centre, 1 = bottom)
for i, (k, ss, d, _) in enumerate(CUTS):
    o = os.path.join(tmp, f'{i:02d}.mp4')
    # wide clips fill the frame; tall clips sit centred on black
    # every clip fills the 16:9 frame (scaled up and cropped)
    fx, fy = FOCUS.get(k, (.5, .5))
    if k in FIT:
        vf = f"scale=-2:{H}:flags=lanczos,pad={W}:{H}:(ow-iw)/2:0:black,setsar=1,fps={FPS},format=yuv420p"
    else:
        vf = (f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}:(iw-{W})*{fx}:(ih-{H})*{fy},"
              f"setsar=1,fps={FPS},format=yuv420p")
    run(['ffmpeg', '-y', '-ss', str(ss), '-i', M(F[k]), '-t', str(d), '-an', '-vf', vf,
         '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', o])
    lst.append(f"file '{o}'")
    print(f'{i+1}/{len(CUTS)}', k, flush=True)
open(os.path.join(tmp, 'list.txt'), 'w').write('\n'.join(lst))
total = sum(c[2] for c in CUTS)
full = os.path.join(tmp, 'full.mp4')
run(['ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', os.path.join(tmp, 'list.txt'),
     '-vf', f'fade=in:0:12,fade=out:st={total-0.8:.2f}:d=0.8', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', full])
run(['ffmpeg', '-y', '-i', full, '-c:v', 'libx264', '-preset', 'medium', '-crf', '24', '-maxrate', '6M', '-bufsize', '12M',
     '-pix_fmt', 'yuv420p', '-movflags', '+faststart', os.path.join(out, 'showreel.mp4')])
run(['ffmpeg', '-y', '-i', full, '-vf', 'scale=1280:720', '-c:v', 'libx264', '-preset', 'medium', '-crf', '26', '-maxrate', '2.5M', '-bufsize', '5M',
     '-pix_fmt', 'yuv420p', '-movflags', '+faststart', os.path.join(out, 'showreel-720.mp4')])
run(['ffmpeg', '-y', '-ss', '0.6', '-i', full, '-frames:v', '1', '-vf', 'scale=1280:-2', '-q:v', '5', os.path.join(out, 'showreel-poster.jpg')])
# cue list for the on-screen project names
t = 0; cues = []
for k, ss, d, name in CUTS:
    if not cues or cues[-1][1] != name: cues.append([round(t, 2), name])
    t += d
import json; open(os.path.join(out, 'cues.json'), 'w').write(json.dumps(cues, ensure_ascii=False))
print('done', round(total, 1), 's')
# contact sheet: the middle frame of every cut, to check the framing
for i, (k, ss, d, _) in enumerate(CUTS):
    run(['ffmpeg', '-y', '-ss', f'{d/2:.2f}', '-i', os.path.join(tmp, f'{i:02d}.mp4'), '-frames:v', '1', '-vf', 'scale=320:-2', os.path.join(tmp, f'm{i:02d}.jpg')])
cols = 7; rows = -(-len(CUTS) // cols)
run(['ffmpeg', '-y', '-framerate', '1', '-i', os.path.join(tmp, 'm%02d.jpg'), '-vf', f'tile={cols}x{rows}:padding=4', '-frames:v', '1', os.path.join(out, 'cuts.jpg')])
print('sheet ok')
