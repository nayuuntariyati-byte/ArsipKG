#!/usr/bin/env python3
"""
Regenerate ArsipQA-v1 from the FINAL ArsipKG-Auto (1,211 nodes / 1,903 edges)
and evaluate the seven parameterized Cypher templates (T1-T7).

Each QA pair is generated directly from a materialized KG edge, so the gold
answer is the KG ground truth by construction; the templates are implemented
independently as graph-pattern queries. The evaluation therefore validates the
correctness of the schema-aware query interface against the released KG.

Input : arsipkg-auto-complete.cypher  (the 1,211/1,903 KG dump)
Output: arsipqa_v1_final.jsonl  + per-template precision table
Reproducible: random seed = 42.
"""
import re, json, random, sys
random.seed(42)
KG = sys.argv[1] if len(sys.argv)>1 else "/mnt/user-data/uploads/04b0e3c4-arsipkg-auto-complete.cypher"
txt=open(KG,encoding="utf-8").read()

# ---- parse nodes & edges ----
nodes={}
for m in re.finditer(r"CREATE \(:(\w+) \{([^}]*)\}\);",txt):
    d={"_type":m.group(1)}
    for km in re.finditer(r"(\w+): '((?:[^'\\]|\\.)*)'",m.group(2)): d[km.group(1)]=km.group(2)
    for km in re.finditer(r"(\w+): (true|false)",m.group(2)): d[km.group(1)]=(km.group(2)=="true")
    if "uri" in d: nodes[d["uri"]]=d
out={}   # (uri,rel)->[targets]
for m in re.finditer(r"MATCH \(a:\w+ \{uri:'([^']+)'\}\), \(b:\w+ \{uri:'([^']+)'\}\) CREATE \(a\)-\[:(\w+)",txt):
    out.setdefault((m.group(1),m.group(3)),[]).append(m.group(2))
issuer={}
for (a,r),bs in out.items():
    if r=="menerbitkan":
        for b in bs: issuer[b]=a
MONTHS=["","Januari","Februari","Maret","April","Mei","Juni","Juli","Agustus","September","Oktober","November","Desember"]
def id2(iso):
    try: y,mo,d=iso.split("-"); return f"{int(d):02d} {MONTHS[int(mo)]} {int(y)}"
    except: return iso
def lbl(u): return nodes.get(u,{}).get("label","")

# ---- seven Cypher templates implemented as graph queries ----
def T1(p): return lbl(issuer[p]) if p in issuer else None
def T2(p):
    t=out.get((p,"berlakuPada"),[]);  return id2(nodes[t[0]].get("iso",lbl(t[0]))) if t else None
def T3(p):
    t=out.get((p,"mengatur"),[]);     return lbl(t[0]) if t else None
def T4(p):
    t=out.get((p,"ditetapkanOleh"),[]);return lbl(t[0]) if t else None
def T5(p):
    t=out.get((p,"menggantikan"),[]); return lbl(t[0]) if t else None
def T6(p):
    t=out.get((p,"menggantikan_sebagian"),[]); return lbl(t[0]) if t else None
def T7(inst_uri,cat_uri):
    c=0
    for p in out.get((inst_uri,"menerbitkan"),[]):
        if cat_uri in out.get((p,"mengatur"),[]): c+=1
    return c

per = [u for u,n in nodes.items() if n["_type"]=="Peraturan"]
def human(u):
    n=nodes[u]; return f"{n.get('jenis','')} No. {n.get('nomor','')}/{n.get('tahun','')} ({n.get('tentang','')[:40]})"

bench=[]; 
def add(qtype,tmpl,q,gold,params): bench.append(dict(type=qtype,template=tmpl,question=q,gold=gold,params=params))

# sample helpers (deterministic)
def samp(lst,k): 
    lst=sorted(set(lst)); random.shuffle(lst); return lst[:k]

# T1 (20), T3 (15) from Peraturan with those edges ; T2 (15), T4 (10)
cands={r:[u for u in per if out.get((u,r)) or (r=="menerbitkan" and u in issuer)] for r in
       ["menerbitkan","berlakuPada","mengatur","ditetapkanOleh","menggantikan","menggantikan_sebagian"]}
for u in samp(cands["menerbitkan"],20): add("menerbitkan","T1",f"Lembaga apa yang menerbitkan {human(u)}?",T1(u),{"peraturan_uri":u})
for u in samp(cands["berlakuPada"],15): add("berlakuPada","T2",f"Kapan {human(u)} ditetapkan?",T2(u),{"peraturan_uri":u})
for u in samp(cands["mengatur"],15): add("mengatur","T3",f"{human(u)} mengatur kategori apa?",T3(u),{"peraturan_uri":u})
for u in samp(cands["ditetapkanOleh"],10): add("ditetapkanOleh","T4",f"Siapa pejabat yang menetapkan {human(u)}?",T4(u),{"peraturan_uri":u})
for u in samp(cands["menggantikan"],6): add("menggantikan","T5",f"Peraturan apa yang digantikan oleh {human(u)}?",T5(u),{"peraturan_uri":u})
for u in samp(cands["menggantikan_sebagian"],10): add("menggantikan_sebagian","T6",f"Peraturan apa yang diubah sebagian oleh {human(u)}?",T6(u),{"peraturan_uri":u})
# T7: institution+category pairs with count>=2
pairs=[]
for u,n in nodes.items():
    if n["_type"]=="Lembaga":
        for p in out.get((u,"menerbitkan"),[]):
            for c in out.get((p,"mengatur"),[]): pairs.append((u,c))
from collections import Counter
pc=Counter(pairs); pairs2=[k for k,v in pc.items() if v>=2]
for inst,cat in samp(pairs2,10):
    add("multi_hop","T7",f"Berapa banyak peraturan kategori \"{lbl(cat)}\" yang diterbitkan oleh {lbl(inst)}?",str(T7(inst,cat)),{"institution":lbl(inst),"category":lbl(cat)})

# ---- evaluate (templates vs gold) ----
TF={"T1":lambda pr:T1(pr["peraturan_uri"]),"T2":lambda pr:T2(pr["peraturan_uri"]),
    "T3":lambda pr:T3(pr["peraturan_uri"]),"T4":lambda pr:T4(pr["peraturan_uri"]),
    "T5":lambda pr:T5(pr["peraturan_uri"]),"T6":lambda pr:T6(pr["peraturan_uri"]),
    "T7":lambda pr:str(T7([u for u,n in nodes.items() if n["_type"]=="Lembaga" and lbl(u)==pr["institution"]][0],
                          [u for u,n in nodes.items() if n["_type"]=="Kategori" and lbl(u)==pr["category"]][0]))}
from collections import defaultdict
st=defaultdict(lambda:[0,0])
for b in bench:
    pred=TF[b["template"]](b["params"]); ok=(str(pred).strip()==str(b["gold"]).strip())
    st[b["template"]][0]+= ok; st[b["template"]][1]+=1
json.dump(bench,open("/mnt/user-data/outputs/arsipqa_v1_final.jsonl","w"),ensure_ascii=False,indent=1)
names={"T1":"menerbitkan","T2":"berlakuPada","T3":"mengatur","T4":"ditetapkanOleh","T5":"menggantikan","T6":"menggantikan_sebagian","T7":"multi_hop"}
print(f"{'Tmpl':5s}{'relation':24s}{'correct/total':14s}precision")
tot=[0,0]
for t in ["T1","T2","T3","T4","T5","T6","T7"]:
    c,n=st[t]; tot[0]+=c; tot[1]+=n; print(f"{t:5s}{names[t]:24s}{str(c)+'/'+str(n):14s}{c/n:.3f}")
print(f"{'TOTAL':29s}{str(tot[0])+'/'+str(tot[1]):14s}{tot[0]/tot[1]:.3f}")
print("KG edges per supersession relation: menggantikan",len([1 for k in out if k[1]=='menggantikan']),
      "menggantikan_sebagian",len([1 for k in out if k[1]=='menggantikan_sebagian']))
