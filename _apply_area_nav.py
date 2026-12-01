import os, re, json

ROOT='.'
LABELS={'ko':'상권·타깃 마케팅 리포트','en':'Area marketing report','ja':'商圏・ターゲットレポート','zh':'商圈·目标报告'}

def lang_of(path):
    p=path.replace('\\','/')
    if p.startswith('en/'): return 'en'
    if p.startswith('ja/'): return 'ja'
    if p.startswith('zh/'): return 'zh'
    return 'ko'

changed=[]; skipped=[]
for base,dirs,files in os.walk(ROOT):
    if any(x in base for x in ('/.git','assets','node_modules','_tmp','data')): continue
    for f in files:
        if not f.endswith('.html'): continue
        path=os.path.join(base,f)
        rel=os.path.relpath(path,ROOT)
        try:
            s=open(path,encoding='utf-8').read()
        except Exception:
            continue
        if 'data-nav-key="geo"' not in s: continue
        if 'data-nav-key="area"' in s: skipped.append(rel); continue
        lg=lang_of(rel)
        anchor='<a href="area-marketing.html" data-nav-key="area">%s</a>'%LABELS[lg]
        new=[]; last=0; n=0
        for m in re.finditer(r'<a href="(?:\.\./)?geo\.html"[^>]*data-nav-key="geo"[^>]*>.*?</a>', s, re.S):
            j=m.end()
            new.append(s[last:j]); new.append(anchor); last=j; n+=1
        if n==0: continue
        new.append(s[last:])
        open(path,'w',encoding='utf-8').write(''.join(new))
        changed.append((rel,n))
print('changed',len(changed),'skipped',len(skipped))
from collections import Counter
print(Counter(lang_of(p) for p,_ in changed))
