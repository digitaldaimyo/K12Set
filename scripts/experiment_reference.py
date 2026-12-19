"""P6 planning reference: schedule a synthetic inventory; no training or data access."""
import hashlib
import json
from fractions import Fraction
from collections import Counter
from math import ceil

def canonical(x):
    return json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()

def hash_object(x):
    return hashlib.sha256(canonical(x)).hexdigest()

def insist(ok,msg):
    if not ok:raise ValueError(msg)

def count_parameters(n,d,v,l):
    return (v+l)*d+n*(12*d*d+4*d)+2*d

def checkpoint_updates(total,fractions):
    return sorted({int(Fraction(str(f))*total+Fraction(1,2)) for f in fractions})

def tensor(doc,context):
    text=doc["tokens"]
    insist(bool(text) and all(type(t) is int and t>=3 for t in text),"invalid synthetic text token")
    insist(len(text)+1<=context,"text exceeds context: no truncation")
    n=len(text)+1
    return {"input_ids":[1]+text+[0]*(context-n),"labels":text+[2]+[-100]*(context-n),
            "attention_mask":[1]*n+[0]*(context-n),"position_ids":list(range(context)),"active_labels":n}

def inventory(f):
    out=[]
    for d in sorted(f["documents"],key=lambda d:d["id"]):
        t=tensor(d,f["context_length"]);h=hash_object(t)
        for k in range(f["repeat_count"]):
            out.append({"id":f"{d['id']}.copy.{k:03d}","document_id":d["id"],"copy":k,"tensor_sha256":h,"active_labels":t["active_labels"]})
    return out

def difficulty(doc):
    vals=[x for x in doc["difficulty"] if x is not None]
    insist(vals and all(type(x) is int and 0<=x<=4 for x in vals),"invalid difficulty")
    return Fraction(sum(vals),len(vals))

def tie(seed,arm,occ):
    ns="grade_order" if arm in ("B","D") else arm
    return hash_object([seed,ns,occ["id"]])

def spiral_grade(grade,copy,repeat):
    insist(repeat%4==0,"spiral repeat count must divide into quarters")
    return min(12,grade+(0 if copy<repeat//2 else 1 if copy<3*repeat//4 else 2))

def readiness(doc,exposed,requirements):
    """Expose only owner-direct teaching in previous completed updates."""
    if doc["unmodeled_demands"]:return False,[]
    if not set(doc["demands"])<=exposed:return False,[]
    witnesses=[]
    substantive=set(doc["substantive_targets"]) | set(doc["owner_direct"])
    if not set(doc["substantive_targets"])-set(doc["owner_direct"])<=exposed:
        return False,[]
    reservations={(x["target"],x["group"]):x["route"] for x in doc["routes"]}
    for target in sorted(substantive):
        for g in requirements.get(target,[]):
            required=reservations.get((target,g["id"]))
            eligible=sorted(r["id"] for r in g["routes"] if (required is None or required==r["id"]) and set(r["all_of"])<=exposed)
            if not eligible:return False,[]
            witnesses.append({"target":target,"group":g["id"],"route":eligible[0]})
    return True,witnesses

def schedule(f,arm):
    docs={d["id"]:d for d in f["documents"]}
    req={x["target"]:x["groups"] for x in f["requirements"]}
    occ=inventory(f);B=f["batch_size"]
    insist(len(occ)%B==0,"nondivisible inventory")
    if arm!="F":
        def key(o):
            d=docs[o["document_id"]];c=o["copy"]
            tail=(tie(f["schedule_seed"],arm,o),o["id"])
            if arm=="A":return tail
            if arm=="B":return (d["grade"],c)+tail
            if arm=="C":return (spiral_grade(d["grade"],c,f["repeat_count"]),c)+tail
            if arm=="D":return (-d["grade"],c)+tail
            if arm=="E":return (difficulty(d),c)+tail
            raise ValueError("unknown arm")
        ordered=sorted(occ,key=key)
        batches=[ordered[j:j+B] for j in range(0,len(ordered),B)]
    else:
        remaining={o["id"]:o for o in occ}
        exposed=set();batches=[]
        while remaining:
            eligible=[o for o in remaining.values() if readiness(docs[o["document_id"]],exposed,req)[0]]
            insist(len(eligible)>=B,"F stranded inventory: insufficient ready occurrences before update")
            batch=sorted(eligible,key=lambda o:(o["copy"],not bool(docs[o["document_id"]]["owner_direct"]),tie(f["schedule_seed"],arm,o),o["id"]))[:B]
            for o in batch:remaining.pop(o["id"])
            batches.append(batch)
            # The update, not an individual occurrence, is the exposure boundary.
            exposed.update(c for o in batch for c in docs[o["document_id"]]["owner_direct"])
    return {"condition":arm,"batch_size":B,"updates":[[o["id"] for o in batch] for batch in batches]}

def audit(f,s):
    docs={d["id"]:d for d in f["documents"]};req={x["target"]:x["groups"] for x in f["requirements"]}
    occ={o["id"]:o for o in inventory(f)}
    ids=[o for b in s["updates"] for o in b]
    insist(Counter(ids)==Counter(occ.keys()),"occurrence multiset mismatch")
    insist(s["batch_size"]==f["batch_size"] and all(len(b)==f["batch_size"] for b in s["updates"]),"batch width mismatch")
    exposed=set();cumulative=0;violations=0;events=[]
    for step,batch in enumerate(s["updates"],1):
        rows=[]
        for oid in batch:
            o=occ[oid]; d=docs[o["document_id"]]
            ready,witness=readiness(d,exposed,req)
            if not ready:violations+=1
            insist(s["condition"]!="F" or ready,"F prerequisite violated at prior-update boundary")
            rows.append({"occurrence_id":oid,"tensor_sha256":o["tensor_sha256"],"active_labels":o["active_labels"],"eligible":ready,"route_witnesses":witness})
        cumulative+=sum(r["active_labels"] for r in rows)
        events.append({"update":step,"pre_exposure_sha256":hash_object(sorted(exposed)),"rows":rows,
                       "cumulative_active_labels":cumulative,"padded_positions":len(batch)*f["context_length"],"optimizer_success":True})
        exposed.update(c for oid in batch for c in docs[occ[oid]["document_id"]]["owner_direct"])
    return {"status":"simulated_only","condition":s["condition"],"occurrences":len(ids),
      "updates":len(events),"active_labels":cumulative,"padded_positions":len(ids)*f["context_length"],
      "prerequisite_violations":violations,"events":events}
