import re,json
s=open('f71e9555.txt').read().replace('\f','\n')
s=re.sub(r'Critical Thinking Practice • Deductive and Inductive Arguments\s*Page \d+','',s)
blocks=re.split(r'\n\s*Question (\d+)([^\n]*)\n',s)
Q=[]
for i in range(1,len(blocks),3):
    n=int(blocks[i]);title=blocks[i+1].strip(' –-');body=blocks[i+2]
    body=body.split('Section B:')[0]
    lines=[l.strip() for l in body.split('\n') if l.strip()]
    stem=[];opts=[]
    for l in lines:
        m=re.match(r'^([A-D])\.\s+(.*)',l)
        if m: opts.append(m.group(2))
        elif opts: opts[-1]+=' '+l
        else: stem.append(l)
    stem=' \n'.join(stem).replace('• ','\n• ').strip()
    Q.append({"n":n,"title":title,"q":re.sub(r'\n\s*\n','\n',stem),"opts":opts})
sch=open('178f3013.txt').read().replace('\f','\n')
sch=re.sub(r'Answer Scheme • Deductive and Inductive Arguments\s*Page \d+','',sch)
ex={}
for m in re.finditer(r'\nQ(\d+) – ([A-D])([^\n]*)\n(.*?)(?=\nQ\d+ – [A-D]|\nSection B|\Z)',sch,re.S):
    ex[int(m.group(1))]=(m.group(2),(m.group(3).strip()+' '+' '.join(m.group(4).split())).strip())
for q in Q:
    a,w=ex[q['n']];q['a']="ABCD".index(a);q['why']=w
print(len(Q),[len(q['opts']) for q in Q]);print(json.dumps(Q[0],indent=1)[:1500]);print(Q[24])
json.dump(Q,open('set3.json','w'),ensure_ascii=False,indent=0)
