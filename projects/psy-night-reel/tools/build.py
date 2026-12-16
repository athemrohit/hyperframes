import json, re
ROOT='/home/user/hyperframes/projects/psy-night-reel/'
T='/tmp/claude-0/s/663400296177/scratchpad/tpl/'
m=json.load(open(ROOT+'assets/layers/manifest.json'))
def pos(v): return f"left: {v['x']}px; top: {v['y']}px; width: {v['w']}px; height: {v['h']}px"
sh=m['shared']
WAVES='<svg viewBox="0 0 76 64" width="76" height="64"><g fill="none" stroke="#fbe7cf" stroke-width="5" stroke-linecap="round"><path class="%s-wv" d="M6 14 C16 4, 26 24, 38 14 S60 4, 70 14"/><path class="%s-wv" d="M6 32 C16 22, 26 42, 38 32 S60 22, 70 32"/><path class="%s-wv" d="M6 50 C16 40, 26 60, 38 50 S60 40, 70 50"/></g></svg>'
PSI='<svg viewBox="0 0 60 60" width="60" height="60"><rect x="2" y="2" width="56" height="56" rx="8" fill="#fbe7cf"/><text x="30" y="44" text-anchor="middle" font-family="EB Garamond, serif" font-size="40" font-weight="700" fill="#5a0d0b">Ψ</text></svg>'
STAR='<svg id="maya-star" viewBox="0 0 96 96" data-layout-ignore><g fill="none" stroke="#fbe7cf" stroke-width="2.4"><path d="M48 6 C50 36, 60 46, 90 48 C60 50, 50 60, 48 90 C46 60, 36 50, 6 48 C36 46, 46 36, 48 6 Z" fill="rgba(251,231,207,0.08)"/></g><circle cx="48" cy="48" r="3" fill="#fbe7cf"/></svg>'
cfg={
 'maya':dict(ALT="Maya Magic, DJ and producer",ITSIZE=31,IN='false',RISE=420,FRONTAT='0',PSCALE='1.06',
   LTR_AT='0.45 + (i < 4 ? i * 0.07 : 0.32 + (i - 4) * 0.07)',
   LTR_FROM='{ y: -160, x: 0, rotation: rot, scale: 1.35, opacity: 0 }',
   INFO='''
        <div class="maya-row maya-kick">DJ / PRODUCER</div>
        <div id="maya-line"></div>
        <div class="maya-it">Psychedelic Grooves,</div>
        <div class="maya-it">Organic Beats,</div>
        <div class="maya-it">Festival Energy</div>
        <div id="maya-small-wrap">
          <div class="maya-small">Electronic Music</div>
          <div class="maya-small">&amp; Ecstatic Journeys</div>
        </div>''',
   ICON=WAVES%('maya','maya','maya'),
   ICONTW='tl.fromTo(".maya-wv", { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: 0.45, ease: "power3.out", stagger: 0.1 }, 3.5);\n      tl.to(".maya-wv", { x: 8, duration: 0.5, ease: "sine.inOut", stagger: 0.08, yoyo: true, repeat: 3 }, 4.2);',
   STAR=STAR,
   STARTW='tl.fromTo("#maya-star", { scale: 0, rotation: -180, opacity: 0 }, { scale: 1, rotation: 0, opacity: 1, duration: 0.7, ease: "back.out(1.6)" }, 1.25);\n      tl.to("#maya-star", { rotation: 90, duration: 5.2, ease: "none" }, 1.95);\n      tl.to("#maya-star", { scale: 1.35, duration: 0.18, ease: "power2.out", yoyo: true, repeat: 1 }, 4.3);',
   BEAT='4.3', BEATNOTE='a dance step. Maya sways, the title ripples with her, the star flashes.',
   BEATTW='tl.to($("person"), { rotation: -2.2, x: -10, duration: 0.3, ease: "power2.out", transformOrigin: "50% 100%" }, B);\n      tl.to($("person"), { rotation: 0, x: 0, duration: 0.6, ease: "back.out(1.8)" }, B + 0.3);',
   PEAK='', PEAKTW='',
   SQ2='<div id="maya-sq2" class="maya-sq" style="left: 72px; top: 1760px"></div>'),
 'psilo':dict(ALT="Psilosimon pointing at the camera",ITSIZE=28,IN='true',RISE=260,FRONTAT='0.05',PSCALE='0.78',
   LTR_AT='0.55 + i * 0.06',
   LTR_FROM='{ y: 120, x: 0, rotation: rot * 0.6, scale: 0.2, opacity: 0 }',
   INFO='''
        <div class="psilo-row psilo-kick">01</div>
        <div class="psilo-row psilo-kick big">PSILOSIMON</div>
        <div class="psilo-row psilo-sub">Live Experience</div>
        <div id="psilo-line"></div>
        <div class="psilo-it">Psychedelic Beats,</div>
        <div class="psilo-it">Global Grooves,</div>
        <div class="psilo-it">Conscious Vibes</div>
        <div id="psilo-small-wrap">
          <div class="psilo-small">Electronic Music Artist</div>
          <div class="psilo-small">&amp; Multidimensional Creator</div>
        </div>''',
   ICON=PSI,
   ICONTW='tl.fromTo($("icon"), { scale: 0, rotation: 120 }, { scale: 1, rotation: 0, duration: 0.6, ease: "back.out(1.7)" }, 3.5);',
   STAR='', STARTW='',
   BEAT='3.9', BEATNOTE='the point. Psilosimon jabs toward the viewer and the title jolts on the same frame.',
   BEATTW='tl.to($("person"), { scale: 1.09, duration: 0.16, ease: "power3.out" }, B);\n      tl.to($("person"), { scale: 1, duration: 0.7, ease: "back.out(1.6)" }, B + 0.16);\n      tl.to($("icon"), { rotation: 360, duration: 0.9, ease: "power3.inOut" }, B);',
   PEAK='<img id="psilo-peak" class="psilo-img" src="assets/layers/psilo-peak.png" alt="" style="%s" />'%pos(m['psilo']['psilo-peak']),
   PEAKTW='tl.fromTo($("peak"), { x: 160, opacity: 0 }, { x: 0, opacity: 1, duration: 0.7, ease: "power3.out" }, 0.25);\n      tl.fromTo($("peak"), { y: 0 }, { y: -30, duration: 6, ease: "none" }, 0.8);',
   SQ2=''),
}
src=open(T+'artist.html').read()
for P,c in cfg.items():
    mm=m[P]
    letters=sorted([k for k in mm if re.match(P+r'-t\d+',k)])
    L=''.join(f'\n          <div id="{k}" class="{P}-ltr" style="{pos(mm[k])}"><img src="assets/layers/{k}.png" alt="" /></div>' for k in letters)
    out=src.replace('%%LETTERS%%',L)
    rep=dict(c, P=P, SCAPE=pos(mm[P+'-scape']), PERSON=pos(mm[P+'-person']), GROUND=pos(mm[P+'-ground']), IGNIS=pos(sh['logo-ignis']), STERLING=pos(sh['logo-sterling']))
    # placeholders inside other placeholders first
    for k in ('INFO','ICON','PEAK','STAR','SQ2','PEAKTW','ICONTW','STARTW','BEATTW'):
        out=out.replace('%%'+k+'%%',str(rep[k]))
    for k,v in rep.items(): out=out.replace('%%'+k+'%%',str(v))
    assert '%%' not in out, out[:0]
    open(ROOT+f'compositions/{P}.html','w').write(out)
# index
idx=open(T+'index.html').read()
paths=open('/tmp/claude-0/s/663400296177/scratchpad/contours.txt').read().split('\n')
idx=idx.replace('%%CONTOURS_A%%',''.join(f'<path d="{d}"/>' for d in paths[::2]))
idx=idx.replace('%%CONTOURS_B%%',''.join(f'<path d="{d}" transform="translate(0,35)"/>' for d in paths[1::2]))
import random
r=random.Random(11)
motes=''.join(f'<div class="mote" style="left:{r.randint(20,1060)}px;top:{r.randint(300,1900)}px;width:{(s:=r.choice([3,4,5,6,8]))}px;height:{s}px;opacity:0"></div>' for _ in range(34))
idx=idx.replace('%%DUST%%',motes)
open(ROOT+'index.html','w').write(idx)
print('built')
