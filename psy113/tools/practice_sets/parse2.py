import re,json
s=open('c5ccbc47.txt').read().replace('\f','\n').replace('​','')
L=[l.strip() for l in s.split('\n')]
Q=[];cur=None;exp=1
for l in L:
    if not l: 
        if cur: cur['buf'].append('')
        continue
    if re.match(r'^Topic \d+:',l) or l.startswith(('Paragraphs and','Framework, Gap','Arguments and','Inductive Logic and','Logical Fallacies','Professional Communication','Implications','Deductive Logic','Falsifiability','Clarity','Communication')) and cur is None: continue
    m=re.match(r'^Question (\d+)$',l) or re.match(r'^(\d{1,3})\.\s+(.*)$',l)
    if m and int(m.group(1))==exp:
        cur={'n':exp,'buf':[m.group(2)] if m.lastindex==2 else []};Q.append(cur);exp+=1;continue
    if cur: cur['buf'].append(l)
print(len(Q),exp)
out=[]
for q in Q:
    stem=[];opts=[]
    for l in q['buf']:
        o=re.match(r'^([A-D])\.\s*(.*)',l)
        if o and len(opts)==' ABCD'.index(o.group(1))-1: opts.append(o.group(2));continue
        if not l:
            continue
        if opts: opts[-1]+=' '+l
        else: stem.append(l)
    q2={'n':q['n'],'q':' '.join(stem),'opts':[re.sub(r'\s+',' ',x).strip() for x in opts]}
    out.append(q2)
bad=[(q['n'],len(q['opts'])) for q in out if len(q['opts'])!=4];print(bad)
json.dump(out,open('set2_raw.json','w'),ensure_ascii=False,indent=0)
