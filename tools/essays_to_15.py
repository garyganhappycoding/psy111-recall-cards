# PSY111 final: Section B = 2 essay questions x 15 marks (30 marks). Rescale each essay from 20 to 15:
# part marks become whole numbers summing to 15 (x0.75, largest remainder). Point "m" values stay as
# relative weights; the site scores a part as part marks x (ticked weight / total weight), in half marks.
import json, math
def alloc(weights,total):
    s=sum(weights);raw=[w/s*total for w in weights];got=[max(1,math.floor(r)) for r in raw]
    while sum(got)<total: i=max(range(len(raw)),key=lambda k:raw[k]-got[k]);got[i]+=1
    while sum(got)>total: i=max(range(len(raw)),key=lambda k:(got[k]-raw[k]) if got[k]>1 else -9);got[i]-=1
    return got
E=json.load(open("essays.json"))
for e in E:
    if e["total"]==15: continue
    for p,m in zip(e["parts"],alloc([p["marks"] for p in e["parts"]],15)): p["marks"]=m
    e["total"]=15
json.dump(E,open("essays.json","w"),ensure_ascii=False,indent=1)
for e in E[:4]: print(e["id"],[(p["label"],p["marks"]) for p in e["parts"]])
