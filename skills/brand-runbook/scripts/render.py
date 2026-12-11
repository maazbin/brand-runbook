import json, sys, re, html
from pathlib import Path
p=Path(sys.argv[1]); b=json.loads((p/'brand.json').read_text(encoding='utf-8-sig')); c=b['colors']
editorial = b.get('creator_direction', {})
if not isinstance(editorial, dict) or not all(isinstance(v, str) for v in editorial.values()):
    raise ValueError('creator_direction must map named production choices to text')
if b['schema_version']!=1 or b['direction'] not in ('ltr','rtl'): raise ValueError('Invalid contract')
if not all(re.fullmatch(r'#[0-9a-fA-F]{6}',c[k]) for k in ('primary','background','accent','text')): raise ValueError('Invalid color')
if not re.fullmatch(r'[A-Za-z0-9 ,_-]+',b['font']): raise ValueError('Invalid font')
def lum(h):
 v=[int(h[i:i+2],16)/255 for i in (1,3,5)]; return sum(w*(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for w,x in zip((.2126,.7152,.0722),v))
a,z=sorted([lum(c['text']),lum(c['background'])])
if (z+.05)/(a+.05)<4.5: raise ValueError('Insufficient text contrast')
o=p/'brand-assets'; o.mkdir(exist_ok=True); esc=html.escape; name=esc(b['name']); tag=esc(b['tagline']); direction=b['direction']
(o/'logo.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><title>{name} concept mark</title><rect x="8" y="8" width="84" height="84" rx="24" fill="{c["primary"]}"/><path d="M25 50h16l9-18 12 36 8-18h7" fill="none" stroke="{c["background"]}" stroke-width="6" stroke-linecap="round"/></svg>',encoding='utf-8')
(o/'tokens.css').write_text(':root{'+''.join(f'--brand-{k}:{c[k]};' for k in ('primary','background','accent','text'))+f'--brand-font:{b["font"]};'+'}',encoding='utf-8')
(o/'preview.html').write_text(f'<!doctype html><html dir="{direction}"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><link rel="stylesheet" href="tokens.css"><style>body{{font-family:var(--brand-font);background:var(--brand-background);color:var(--brand-text);max-width:760px;margin:40px auto;padding:20px}}section{{border:1px solid #aaa;padding:32px;margin:20px 0}}img{{width:72px}}h1{{overflow-wrap:anywhere}}</style><h1>{name}</h1><img src="logo.svg" alt="Concept mark"><p>{tag}</p><section><h2>Social card</h2><h1>{tag}</h1><p>{name}</p></section><section><h2>Business card</h2><strong>{name}</strong><p>{tag}</p><p>Contact: [approved contact]</p></section><section><h2>Letterhead</h2><strong>{name}</strong><hr><p>[Your message]</p></section></html>',encoding='utf-8')
brief = f'# {b["name"]} creative brief\nAudience: {b["audience"]}\nVoice: {b["voice"]}\nTagline: {b["tagline"]}\nUse brand.json and brand-assets/logo.svg. Concept mark requires review.\n'
if editorial:
    brief += '\n## Creator direction\n\n'
    for choice, direction in editorial.items():
        brief += f'- **{choice}** — {direction}\n'
(p/'creative-brief.md').write_text(brief, encoding='utf-8')
(p/'brand-guidelines.md').write_text(f'# {b["name"]} guidelines\nVoice: {b["voice"]}\nTypography: {b["font"]}\nColors: {c}\nKeep contrast accessible; verify translations and logo originality before publication.\n',encoding='utf-8')
print(o)
