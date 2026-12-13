"""Offline economic ledger. No inference, no synthetic evidence promoted to results."""
from collections import defaultdict
from decimal import Decimal
import json
import sys
import random

def paired_ci(strong,stage,seed=20261213,draws=20000):
    clusters=defaultdict(list)
    for k in sorted(strong):
        clusters[k[0]].append(int(stage[k][0])-int(strong[k][0]))
    if len(clusters)<2: return None
    values=[(sum(v),len(v)) for v in clusters.values()]
    rng=random.Random(seed)
    samples=[]
    for _ in range(draws):
        sample=rng.choices(values,k=len(values))
        samples.append(100*sum(v[0] for v in sample)/sum(v[1] for v in sample))
    samples.sort()
    return [samples[int(.025*draws)],samples[int(.975*draws)]]

HOSTS=("pi","mini-swe-agent","freehand")
ARMS=("cheap","cheap_high_effort","strong","stage")

def evaluate(records):
    groups=defaultdict(dict)
    all_ids=set()
    protocols=set()
    for row in records:
        host,arm=row["host"],row["arm"]
        if host not in HOSTS or arm not in ARMS: raise ValueError("unknown arm")
        key=(row["task"],row["repeat"])
        if not isinstance(key[0],str) or not key[0] or type(key[1]) is not int or key[1]<0: raise ValueError("invalid task/repeat")
        if not isinstance(row["protocol_id"],str) or not row["protocol_id"]: raise ValueError("missing protocol")
        protocols.add(row["protocol_id"])
        if key in groups[host,arm]: raise ValueError("duplicate task/repeat")
        if type(row["solved"]) is not bool: raise ValueError("missing verifier outcome")
        if row["evidence"]!="live_verified": raise ValueError("not live verified evidence")
        ids=set()
        costs=[]
        for call in row["calls"]:
            if not call["id"] or call["id"] in ids or call["id"] in all_ids: raise ValueError("duplicate or missing physical call ID")
            ids.add(call["id"])
            all_ids.add(call["id"])
            if call["billed_usd"] is None: raise ValueError("unknown billing")
            cost=Decimal(str(call["billed_usd"]))
            if not cost.is_finite() or cost<0: raise ValueError("invalid billing")
            costs.append(cost)
        if not costs: raise ValueError("missing call ledger")
        if row["billing_reconciled"] is not True: raise ValueError("unreconciled billing")
        groups[host,arm][key]=(row["solved"],sum(costs),row["protocol_id"])
    if len(protocols)!=1: raise ValueError("protocol mismatch")
    if set(groups)!={(h,a) for h in HOSTS for a in ARMS}: raise ValueError("incomplete 12 arms")
    keys=set(groups[HOSTS[0],ARMS[0]])
    for group in groups.values():
        if set(group)!=keys: raise ValueError("unmatched task/repeat")
        if any(group[k][2]!=groups[HOSTS[0],ARMS[0]][k][2] for k in keys): raise ValueError("protocol mismatch")
    result={}
    for h in HOSTS:
        result[h]={}
        for a in ARMS:
            g=groups[h,a]
            solved=sum(x[0] for x in g.values())
            spend=sum(x[1] for x in g.values())
            result[h][a]={"n":len(g),"solved":solved,"spend_usd":str(spend),"cpa_usd":str(spend/solved) if solved else None}
        strong=result[h]["strong"];stage=result[h]["stage"]
        result[h]["delta_pp"]=100*(stage["solved"]-strong["solved"])/stage["n"]
        result[h]["cpa_saving"]=str(1-Decimal(stage["cpa_usd"])/Decimal(strong["cpa_usd"])) if stage["cpa_usd"] is not None and strong["cpa_usd"] is not None and Decimal(strong["cpa_usd"])>0 else None
        ci=paired_ci(groups[h,"strong"],groups[h,"stage"])
        result[h]["quality_ci_pp"]=ci
        result[h]["task_clusters"]=len({k[0] for k in keys})
        result[h]["interval_gate"]="PASS" if ci and ci[0]>=-3 else "GAP" if ci and ci[1]<-3 else "INCONCLUSIVE"
        # A descriptive percentile interval alone cannot qualify a small or
        # degenerate sample without a predeclared sampling and coverage review.
        result[h]["quality_gate"]="GAP" if ci and ci[1]<-3 else "INCONCLUSIVE"
        result[h]["qualification_note"]="Noninferiority requires predeclared sample-size and coverage review."
    return result

if __name__=="__main__":
    with open(sys.argv[1],encoding="utf-8") as f: print(json.dumps(evaluate([json.loads(x) for x in f if x.strip()]),indent=2))
