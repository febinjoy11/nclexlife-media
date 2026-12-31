"""NCLEX.life "open loops" engine (v10).
A student asks, a nurse answers, and every answer opens the next question. One visual per line,
stakes hook on frame 0, a mid-video "pause, pick one" quiz with countdown, word captions with a
speaker tag, and a "send this to your study buddy" ending.

Script (JSON): id, palette, chip, keys[], lines[]: {spk: N|S, say, vis}
vis kinds:
  {"k":"big","t":[["TEXT","color"],...],"sub":"small line"}
  {"k":"row","title":"TITLE","label":"..","value":"..","c":"color"}   consecutive rows with same title stack
  {"k":"vs","left":["NAME","color"],"right":["NAME","color"],"side":"L|R","text":".."}  consecutive vs lines stack
  {"k":"quiz","q":"question","opts":["..",".."],"ans":1}   followed automatically by a 3 s countdown
  {"k":"reveal","why":"short line"}                       highlights the quiz answer
  {"k":"end","t":"SEND THIS","sub":"to your study buddy"}
Usage: python loopengine.py build script.json outdir | stills script.json outdir t1 t2 ...
"""
import sys, os, json, math, re, subprocess
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mixengine import (W, H, FPS, SR, F, PAL, WHITE, YEL, RED, ORG, BLUE, GRN, PINK, CYAN, col, make_bg, deco,
                       wrap, fit, text_img, card_img, speakable, pop, whoosh, chime, tone, El, draw_el, ease)

VOICE = {'N': ('af_heart', 1.10), 'S': ('am_michael', 1.08)}
SPK = {'N': ('NURSE', (60, 220, 200)), 'S': ('STUDENT', (120, 170, 255))}
_K = None
def tts(text, spk):
    global _K
    from kokoro_onnx import Kokoro
    if _K is None: _K = Kokoro('/home/claude/kokoro16.onnx', '/home/claude/voices.bin')
    v, sp = VOICE[spk]
    a, sr = _K.create(speakable(text), voice=v, speed=sp, lang='en-us')
    a = np.asarray(a, np.float32)
    nz = np.where(np.abs(a) > 0.01)[0]
    if len(nz): a = a[max(0, nz[0] - 300): nz[-1] + 900]
    return a

def tick(): return tone(1500, .06, .10, 40)

COUNT = 2.4  # quiz countdown seconds

def plan(C):
    segs = []; t = 0.0
    for i, ln in enumerate(C['lines']):
        a = tts(ln['say'], ln['spk'])
        s = dict(i=i, spk=ln['spk'], text=ln['say'], vis=ln['vis'], audio=a, start=t, dur=len(a) / SR)
        segs.append(s); t += s['dur'] + (.10 if i else .04)
        if ln['vis']['k'] == 'quiz':
            segs.append(dict(i=i, spk=None, text='', vis=dict(k='count'), audio=None, start=t, dur=COUNT, quiz=ln['vis']))
            t += COUNT + .05
    return segs, t + .6

def build_audio(segs, total, path):
    a = np.zeros(int(SR * (total + .3)), np.float32)
    def put(x, at, g=1.0):
        i = int(at * SR); j = min(len(a), i + len(x)); a[i:j] += g * x[:j - i]
    prev_k = None
    for s in segs:
        k = s['vis']['k']
        if s['audio'] is not None: put(s['audio'], s['start'])
        if k == 'count':
            for n in range(3): put(tick(), s['start'] + .15 + n * (COUNT - .3) / 3)
        elif k == 'reveal': put(chime(), max(0, s['start'] - .05), .9)
        elif k == 'end': put(chime(), max(0, s['start'] - .05), .6)
        elif k in ('row', 'vs'): put(pop(), max(0, s['start'] - .03))
        elif s['i'] > 0 and k != prev_k: put(whoosh(), max(0, s['start'] - .18))
        elif s['i'] > 0: put(pop(), max(0, s['start'] - .03), .7)
        prev_k = k
    a = a / max(1e-6, np.abs(a).max()) * .9
    sf.write(path, a, SR)

# ---------------- visuals ----------------
VTOP, VBOT = 300, 1250  # visual zone
def big_vis(v, tin, tout):
    els = []; lines = v['t']
    sizes = []
    for txt, c in lines:
        wl = wrap(txt, F(150), 960)
        sizes.append((wl, min(fit(l, 960, 150) for l in wl), c))
    tot = sum(s * 1.12 * len(wl) for wl, s, c in sizes) + (90 if v.get('sub') else 0)
    y = (VTOP + VBOT) / 2 - tot / 2 - 40
    for k, (wl, s, c) in enumerate(sizes):
        im = text_img(wl, s, col(c), glow=True, lh=1.05)
        els.append(El(im, W / 2, y + s * 1.12 * len(wl) / 2, tin + k * .12 if tin > 0 else 0, tout, 'pop' if tin > 0 else 'none'))
        y += s * 1.12 * len(wl)
    if v.get('sub'):
        sl = wrap(v['sub'], F(64, 'ExtraBold'), 940)
        els.append(El(text_img(sl, fit(max(sl, key=len), 940, 64, 'ExtraBold'), WHITE, wt='ExtraBold'), W / 2, y + 70, tin + .15 if tin > 0 else 0, tout, 'slideU' if tin > 0 else 'none'))
    return els

def rows_vis(group, tout):
    els = []; title = group[0][1]['title']; n = len(group)
    tin0 = group[0][0]
    rh = min(190, int((VBOT - VTOP - 130) / max(n, 1)))
    top = max(VTOP, (VTOP + VBOT) / 2 - (130 + n * rh) / 2 - 40)
    els.append(El(text_img([title], fit(title, 960, 84), YEL), W / 2, top + 50, tin0, tout, 'pop'))
    for k, (tin, v) in enumerate(group):
        c = col(v.get('c', 'cyan')); rw = 980
        im = card_img(rw, rh - 20, c, fill_a=50, r=26); d = ImageDraw.Draw(im)
        lab, val = v['label'], v.get('value', '')
        vs = fit(val, 470, 62, 'Black', 30) if val else 0
        lw = rw - 70 - (F(vs).getlength(val) + 40 if val else 0)
        ls = fit(lab, lw, 60, 'ExtraBold', 28)
        d.text((34, (rh - 20) / 2), lab, font=F(ls, 'ExtraBold'), fill=WHITE + (255,), anchor='lm')
        if val: d.text((rw - 34, (rh - 20) / 2), val, font=F(vs), fill=c + (255,), anchor='rm')
        els.append(El(im, W / 2, top + 130 + k * rh + rh / 2, tin, tout, 'slideL'))
    return els

def vs_vis(group, tout):
    els = []; v0 = group[0][1]; cw = 480; tin0 = group[0][0]
    built = {}
    for side, info, cx, anim in (('L', v0['left'], 50 + cw / 2, 'slideL'), ('R', v0['right'], W - 50 - cw / 2, 'slideR')):
        c = col(info[1]); items = [(t, v) for t, v in group if v['side'] == side]
        tin = items[0][0] if items else tout
        nm = wrap(info[0], F(78), cw - 50); ns = min(fit(l, cw - 50, 78) for l in nm)
        parts = [(text_img(nm, ns, c), 40 + ns * len(nm) * .6, tin)]; yy = 70 + ns * 1.15 * len(nm)
        for t, v in items:
            fs = 66; lines = wrap(v['text'], F(fs, 'ExtraBold'), cw - 56)
            while len(lines) > 3 and fs > 46: fs -= 4; lines = wrap(v['text'], F(fs, 'ExtraBold'), cw - 56)
            ti = text_img(lines, fs, WHITE, wt='ExtraBold', lh=1.08)
            parts.append((ti, yy + ti.height / 2, t)); yy += ti.height + 18
        built[side] = (c, cx, anim, tin, parts, yy)
    chh = max(max(b[5] for b in built.values()) + 40, 640)
    y0 = max(VTOP, (VTOP + VBOT) / 2 - chh / 2 - 40)
    for c, cx, anim, tin, parts, yy in built.values():
        els.append(El(card_img(cw, int(chh), c), cx, y0 + chh / 2, tin, tout, anim))
        for im, py, t0 in parts: els.append(El(im, cx, y0 + py, t0, tout, anim if t0 == tin else 'slideU'))
    return els

def quiz_card(q, opts, ans=None, reveal=False, dim=False):
    im = Image.new('RGBA', (W, VBOT - VTOP), (0, 0, 0, 0))
    ql = wrap(q, F(64, 'ExtraBold'), 960); qs = 64
    while len(ql) > 3 and qs > 46: qs -= 4; ql = wrap(q, F(qs, 'ExtraBold'), 960)
    qi = text_img(ql, qs, WHITE, wt='ExtraBold', lh=1.1); im.alpha_composite(qi, (int(W / 2 - qi.width / 2), 0))
    y = qi.height + 30; oh = min(150, int((VBOT - VTOP - y) / len(opts)))
    for k, o in enumerate(opts):
        good = reveal and k == ans; bad = reveal and k != ans
        c = GRN if good else ((90, 90, 120) if bad else CYAN)
        card = card_img(960, oh - 22, c, fill_a=90 if good else 40, r=28); d = ImageDraw.Draw(card)
        lt = 'ABCD'[k]
        d.ellipse((24, (oh - 22) / 2 - 38, 100, (oh - 22) / 2 + 38), fill=c + (255,))
        d.text((62, (oh - 22) / 2), lt, font=F(48), fill=(15, 10, 35, 255), anchor='mm')
        os_ = fit(o, 800, 58, 'ExtraBold', 32)
        d.text((130, (oh - 22) / 2), o + ('  ✓' if good else ''), font=F(os_, 'ExtraBold'), fill=(WHITE if not bad else (150, 150, 170)) + (255,), anchor='lm')
        im.alpha_composite(card, (60, int(y + k * oh)))
    return im

def ring(n, u):
    im = Image.new('RGBA', (200, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((10, 10, 190, 190), fill=(10, 8, 30, 160), outline=(255, 255, 255, 60), width=12)
    d.arc((10, 10, 190, 190), -90, -90 + 360 * (1 - u), fill=YEL + (255,), width=12)
    d.text((100, 100), str(n), font=F(100), fill=YEL + (255,), anchor='mm')
    return im

def build(C, segs, total):
    els = []; dyn = []  # dyn: (t0, t1, fn(t)->list[(img, x, y)])
    hdr = Image.new('RGBA', (W, 120), (0, 0, 0, 0)); hd = ImageDraw.Draw(hdr)
    hd.text((70, 60), 'nclex.life', font=F(46, 'ExtraBold'), fill=CYAN + (255,), anchor='lm')
    chip = C.get('chip', 'NCLEX'); bf = F(34, 'Black'); bw = bf.getlength(chip) + 50
    hd.rounded_rectangle((W - 70 - bw, 30, W - 70, 90), radius=30, fill=YEL + (255,))
    hd.text((W - 70 - bw / 2, 60), chip, font=bf, fill=(20, 12, 40, 255), anchor='mm')
    els.append(El(hdr, W / 2, 170, 0, total + 1, 'none'))
    # group consecutive segments by visual
    vsegs = [s for s in segs]
    i = 0; quiz = None
    while i < len(vsegs):
        s = vsegs[i]; v = s['vis']; k = v['k']
        # end time = start of next visual change
        j = i + 1
        if k in ('row', 'vs'):
            key = v.get('title') if k == 'row' else (tuple(v['left']), tuple(v['right']))
            while j < len(vsegs) and vsegs[j]['vis']['k'] == k and (vsegs[j]['vis'].get('title') if k == 'row' else (tuple(vsegs[j]['vis']['left']), tuple(vsegs[j]['vis']['right']))) == key: j += 1
        tout = vsegs[j]['start'] - .04 if j < len(vsegs) else total + 1
        tin = 0 if s['start'] < .05 else s['start'] - .04
        if k == 'big': els += big_vis(v, tin, tout)
        elif k == 'row': els += rows_vis([(0 if x['start'] < .05 else x['start'] - .04, x['vis']) for x in vsegs[i:j]], tout)
        elif k == 'vs': els += vs_vis([(0 if x['start'] < .05 else x['start'] - .04, x['vis']) for x in vsegs[i:j]], tout)
        elif k == 'quiz':
            quiz = v; card = quiz_card(v['q'], v['opts'])
            # quiz card stays through the countdown
            j2 = j + 1 if j < len(vsegs) and vsegs[j]['vis']['k'] == 'count' else j
            tout = vsegs[j2]['start'] - .04 if j2 < len(vsegs) else total + 1
            els.append(El(card, W / 2, VTOP + card.height / 2, tin, tout, 'pop' if tin else 'none'))
            j = j2
        elif k == 'count':
            pass
        elif k == 'reveal':
            card = quiz_card(quiz['q'], quiz['opts'], quiz['ans'], reveal=True)
            els.append(El(card, W / 2, VTOP + card.height / 2, tin, tout, 'none'))
            if v.get('why'):
                wl = wrap(v['why'], F(58, 'Black'), 940)
                els.append(El(text_img(wl, 58, YEL, lh=1.08), W / 2, 1265, tin + .2, tout, 'slideU'))
        elif k == 'end':
            bm = Image.new('RGBA', (300, 300), (0, 0, 0, 0)); bd = ImageDraw.Draw(bm)
            bd.polygon([(30, 150), (270, 40), (200, 270), (150, 180)], fill=YEL + (255,))  # paper plane
            bd.polygon([(150, 180), (270, 40), (130, 230)], fill=(220, 180, 40, 255))
            els.append(El(bm, W / 2, 560, tin, tout, 'pop'))
            els.append(El(text_img([v.get('t', 'SEND THIS')], fit(v.get('t', 'SEND THIS'), 960, 130), WHITE), W / 2, 820, tin + .1, tout, 'pop'))
            els.append(El(text_img([v.get('sub', 'to your study buddy')], 60, YEL, wt='ExtraBold'), W / 2, 940, tin + .2, tout, 'none'))
            if v.get('sub2'): els.append(El(text_img([v['sub2']], 48, (200, 200, 225), wt='Bold'), W / 2, 1030, tin + .3, tout, 'none'))
        i = j
    # countdown rings
    for s in segs:
        if s['vis']['k'] == 'count':
            dyn.append((s['start'], s['start'] + s['dur'], s['dur']))
    return els, dyn

def chunks(segs, keys):
    out = []
    for s in segs:
        if s['audio'] is None:
            out.append((s['start'], s['start'] + s['dur'], ['PAUSE.', 'PICK', 'ONE.'], None)); continue
        words = s['text'].replace('nclex dot life', 'nclex.life').split(); groups = []; cur = []
        for w in words:
            cur.append(w)
            if len(cur) >= 3 or w.endswith(('.', ',', ':', '?', '!')): groups.append(cur); cur = []
        if cur: groups.append(cur)
        n = sum(len(re.sub(r'\W', '', ' '.join(g))) + 2 for g in groups); t = s['start']
        for g in groups:
            d = s['dur'] * (len(re.sub(r'\W', '', ' '.join(g))) + 2) / n; out.append((t, t + d, g, s['spk'])); t += d
    return out

def cap_img(words, keys, spk):
    f = F(70, 'Black'); sp = f.getlength(' ')
    ws = [f.getlength(w) for w in words]; tw = sum(ws) + sp * (len(words) - 1)
    if tw > 980:
        f = F(int(70 * 980 / tw), 'Black'); sp = f.getlength(' '); ws = [f.getlength(w) for w in words]; tw = sum(ws) + sp * (len(words) - 1)
    im = Image.new('RGBA', (max(int(tw) + 40, 400), 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if spk:
        name, c = SPK[spk]; tf = F(36, 'Black'); tw2 = tf.getlength(name) + 44
        x0 = im.width / 2 - tw2 / 2
        d.rounded_rectangle((x0, 0, x0 + tw2, 56), radius=28, fill=c + (255,))
        d.text((im.width / 2, 28), name, font=tf, fill=(15, 10, 35, 255), anchor='mm')
    x = im.width / 2 - tw / 2
    for w, wl in zip(words, ws):
        clean = re.sub(r'[^\w%.–-]', '', w).lower().strip('.')
        c = YEL if (any(ch.isdigit() for ch in w) or clean in keys or w.isupper() and len(w) > 2) else WHITE
        d.text((x, 130), w, font=f, fill=c + (255,), anchor='lm', stroke_width=8, stroke_fill=(0, 0, 0, 255)); x += wl + sp
    return im

def render(C, outdir, stills=None):
    os.makedirs(outdir, exist_ok=True)
    segs, total = plan(C)
    if stills is None: build_audio(segs, total, f'{outdir}/{C["id"]}_audio.wav')
    els, dyn = build(C, segs, total)
    bg = make_bg(C.get('palette', 'purple')).convert('RGBA')
    keys = set(k.lower() for k in C.get('keys', []))
    caps = [(a, b, cap_img(g, keys, spk)) for a, b, g, spk in chunks(segs, keys)]
    accent = (120, 130, 255) if C.get('palette', 'purple') in ('purple', 'navy') else (60, 220, 220)
    def frame(t):
        im = bg.copy(); d = ImageDraw.Draw(im)
        deco(d, t, accent)
        d.rectangle((0, 0, int(W * min(1, t / total)), 12), fill=YEL + (255,))
        for e in els: draw_el(im, e, t)
        for t0, t1, dur in dyn:
            if t0 <= t < t1:
                u = (t - t0) / dur; n = 3 - min(2, int(u * 3)); r = ring(n, u)
                im.alpha_composite(r, (int(W / 2 - r.width / 2), 1190))
        for a, b, ci in caps:
            if a <= t < b: im.alpha_composite(ci, (int(W / 2 - ci.width / 2), 1405)); break
        return im.convert('RGB')
    if stills is not None:
        for t in stills: frame(float(t)).save(f'{outdir}/still_{t}.png')
        print('total', round(total, 1)); return
    nf = int(total * FPS)
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-i', f'{outdir}/{C["id"]}_audio.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p',
                          '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-shortest',
                          '-movflags', '+faststart', f'{outdir}/{C["id"]}.mp4'], stdin=subprocess.PIPE)
    for i in range(nf): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    frame(0.1).save(f'{outdir}/{C["id"]}_cover.jpg', quality=92)
    json.dump({'total': total}, open(f'{outdir}/{C["id"]}.json', 'w'))
    print(C['id'], round(total, 1))

if __name__ == '__main__':
    cmd, cfgp, out = sys.argv[1], sys.argv[2], sys.argv[3]
    C = json.load(open(cfgp))
    if cmd == 'build': render(C, out)
    else: render(C, out, stills=sys.argv[4:])
