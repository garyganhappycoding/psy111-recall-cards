import re,json
L=[l.rstrip() for l in open('220d0b88.txt')]
L=[l.strip() for l in L if l.strip() and not l.startswith('PSY113 | ') and not re.match(r'^Page \d+$',l.strip())]
end=next(i for i,l in enumerate(L) if l.strip()=='Answer Key')
key={};topic_names=set()
for l in L[end:]:
    t=re.match(r'^\d+\.\s+([A-Z][^0-9]+)$',l)
    if t: topic_names.add(t.group(1).strip())
    for n,a in re.findall(r'(\d+)\.\s*([A-D])\b',l): key[int(n)]=a
Q=[];cur=None;exp=1;topic=None;tn=0
for l in L[:end]:
    m=re.match(r'^(\d+)\.\s+(.*)',l)
    if m and m.group(2).strip() in topic_names:
        topic=m.group(2).strip();cur=None;continue
    if m and int(m.group(1))==exp:
        cur={"n":exp,"topic":topic,"q":m.group(2),"opts":[]};Q.append(cur);exp+=1;continue
    if m and int(m.group(1))==tn+1 and not (cur and cur["opts"] and len(cur["opts"])<4):
        tn+=1;topic=m.group(2);cur=None;continue
    o=re.match(r'^([A-D])\.\s+(.*)',l)
    if o and cur: cur["opts"].append(o.group(2));continue
    if cur:
        if cur["opts"]: cur["opts"][-1]+=" "+l.strip()
        else: cur["q"]+=" "+l.strip()
for q in Q: q["a"]="ABCD".index(key[q["n"]])
print(len(Q),sum(len(q["opts"])==4 for q in Q),len(key));print(sorted(set(q["topic"] for q in Q),key=lambda t:[q["topic"] for q in Q].index(t)))
bad=[q for q in Q if len(q["opts"])!=4];print(bad[:3])
json.dump(Q,open('set1.json','w'),ensure_ascii=False,indent=0)
