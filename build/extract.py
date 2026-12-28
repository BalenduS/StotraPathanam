import re, json
from indic_transliteration import sanscript as S
def body(fn):
    t=open(fn,encoding='utf-8',errors='replace').read()
    return t.split('\\begin{document}',1)[1]
def clean(s):
    s=re.sub(r'\\-[ \t]*\n','-\n',s); s=s.replace('\\-','').replace('\\,','')
    s=re.sub(r'##\s*or\s*##.*','',s)
    s=s.replace('{\\m+}','<GM>')
    return s
def verses_from(text, pat=r'\|\|\s*(\d+)\s*\|\|'):
    # split on markers, keep text before each marker
    out=[];last=0
    for m in re.finditer(pat,text):
        out.append((m.group(1),text[last:m.start()]));last=m.end()
    return out
def lines(chunk):
    ls=[l.strip() for l in chunk.split('\n')]
    ls=[l for l in ls if l and not l.startswith('%') and '##' not in l or (l and l.endswith('##') )]
    return ls
def dev(s):
    s=s.strip()
    d=S.transliterate(s,S.ITRANS,S.DEVANAGARI)
    return d.replace('<GM>','ꣳ').replace('<ग्ं>','ꣳ')
res={}
# Aditya Hrudayam: use stotrapATha section
b=body('ah.itx'); b=b.split('|| atha AdityahR^idayam ||')[1].split('iti AdityahR^idayaM mantram')[0]
b=clean(b)
av=[]
for n,ch in verses_from(b, r'\|\|\s*(\d+)\s*\|\|'):
    ls=[l.strip() for l in ch.split('\n') if l.strip() and 'phalashrutiH' not in l]
    av.append({'n':int(n),'it':ls})
res['aditya']=av
# Guru ashtakam (Shankara)
b=clean(body('gurvashtakam.itx'))
ga=[];cur=[]
blocks=b.split('##')
for blk in blocks:
    if re.search(r'tataH kiM tataH kim|guroraShTakaM',blk):
        ls=[l.strip() for l in blk.split('\n') if l.strip()]
        ga.append(ls)
res['guru']=[{'n':i+1,'it':v} for i,v in enumerate(ga)]
# Bhujangam
b=clean(body('subrabhujanga.itx'))
bv=[]
for blk in b.split('##'):
    if re.search(r'\|\|\s*\d+\s*\|\|',blk):
        ls=[l.strip() for l in blk.split('\n') if l.strip()]
        bv.append(ls)
res['bhujangam']=[{'n':i+1,'it':v} for i,v in enumerate(bv)]

# Shambhu Stuti (Rama-krita, Brahma Purana): use the plain text section after the annotated one
b=clean(body('shambhustutiH.itx'))
b=b.split('|| 12||',1)[1]
b=b.replace('dadAti sarva namAmi','dadAti sarvaM namAmi')
sv=[]
for n,ch in verses_from(b, r'\|\|\s*(\d+)\s*\|\|'):
    ls=[l.strip() for l in ch.split('\n') if l.strip() and not l.strip().startswith(('%','\\','#'))]
    sv.append({'n':int(n),'it':ls[-2:]})
seen={}
for v in sv:
    if not any(h in ' '.join(v['it']) for h in ('karatA','hU.N','haiM','meM ')) and v['n'] not in seen: seen[v['n']]=v
res['shambhu']=[seen[k] for k in range(1,13)]

# Subrahmanya Ashtakam (Karavalamba)
b=body('subrahmaNyAShTakamkarAvalambastotra.itx')
b=re.sub(r'##\s*var\s*##[^\n]*','',b)
b=clean(b)
b=b.replace('madhyave.adya','madhyavedya').replace('pIThanakaraM','pIThanagaraM')
b=b.split('\\endtitles ##',1)[1].split('|| iti')[0]
sa=[]
for n,ch in verses_from(b, r'\|\|\s*(\d+)\s*\|\|'):
    sa.append({'n':int(n),'it':[l.strip() for l in ch.split('\n') if l.strip()]})
tail=[l.strip() for l in b.rsplit('|| 8||',1)[1].split('\n') if l.strip()]
sa.append({'n':9,'it':tail})
res['subashtakam']=sa

# Ganesha Pancharatnam (Shankara)
b=body('ganesha5.itx')
b=b.split('gaNeshAya namaH ||',1)[1].split('iti shrIsha')[0]
b=re.sub(r'\s*\([^)]*\)','',b)
b=clean(b).replace('nidhIshwaraM','nidhIshvaraM').replace('gajeshwaraM','gajeshvaraM')
gv=[]
for n,ch in verses_from(b, r'\|\|\s*(\d+)\s*\|\|'):
    gv.append({'n':int(n),'it':[l.strip() for l in ch.split('\n') if l.strip()]})
res['ganesha']=gv

# Hanuman Chalisa (Awadhi)
b=body('hanuman40.itx').split('dohA',1)[1].split('AratI')[0]
b=b.replace('sa.nkaTa kaTai miTai saba pIrA ..','sa.nkaTa kaTai miTai saba pIrA .').replace('hanumAna chalIsA','hanumAna chAlIsA')
op,rest=b.split('chaupAI',1)
ch,cl=rest.split('dohA',1)
def pairs(t):
    ls=[l.strip() for l in t.split('\n') if l.strip() and not l.strip().startswith('#')]
    return [ls[i:i+2] for i in range(0,len(ls),2)]
res['hanuman']={'open':pairs(op),'chaupai':pairs(ch),'close':pairs(cl)}
# Durga Suktam (svara-less section)
b=body('durgAsUkta.itx').split('svararahita durgAsUktam')[1].split('|| iti durgAsUktam')[0]
b=clean(b.split('.. atha durgAsUktam ..',1)[1])
dv=[]
for n,chk in verses_from(b, r'\|\|\s*(\d+)\s*\|\|'):
    dv.append({'n':int(n),'it':[l.strip() for l in chk.split('\n') if l.strip()]})
tail=[l.strip() for l in b.rsplit('|| 7||',1)[1].split('\n') if l.strip()]
dv.append({'n':8,'it':tail})
res['durga']=dv
# Argala
b=body('argalaastotra.itx').split('mArkaNDeya uvAcha .',1)[1].split('.. iti shrI')[0]
b=clean(b)
av2=[]
for n,chk in verses_from(b, r'\.\.\s*(\d+)\s*\.\.'):
    av2.append({'n':int(n),'it':[l.strip() for l in chk.split('\n') if l.strip()]})
res['argala']=av2
# Vagdevi Stavah (Sringeri)
b=clean(body('vAgdevIstavaH.itx').split('\\endtitles ##',1)[1].split('|| iti')[0])
res['vagdevi']=[{'n':int(n),'it':[l.strip() for l in chk.split('\n') if l.strip()]} for n,chk in verses_from(b)]
json.dump(res,open('raw.json','w'),ensure_ascii=False,indent=1)
for k,v in res.items():
    print(k,len(v))
    if isinstance(v,list):
        for x in v[:2]+v[-2:]: print('  ',x['n'],x['it'])
