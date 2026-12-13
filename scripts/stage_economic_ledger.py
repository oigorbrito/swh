"""Offline economic ledger. No inference, no synthetic evidence promoted to results."""
from collections import defaultdict
from decimal import Decimal
import json
import sys

HOSTS=("pi","mini-swe-agent","freehand")
ARMS=("cheap","cheap_high_effort","strong","stage")

def evaluate(records):
    groups=defaultdict(dict)
    for row in records:
        host,arm=row["host"],row["arm"]
        if host not in HOSTS or arm not in ARMS: raise ValueError("unknown arm")
        key=(row["task"],row["repeat"])
        if key in groups[host,arm]: raise ValueError("duplicate task/repeat")
        if type(row["solved"]) is not bool: raise ValueError("missing verifier outcome")
        if row["evidence"]!="live_verified": raise ValueError("not live verified evidence")
        ids=set()
        costs=[]
        for call in row["calls"]:
            if not call["id"] or call["id"] in ids: raise ValueError("duplicate or missing physical call ID")
            ids.add(call["id"])
            if call["billed_usd"] is None: raise ValueError("unknown billing")
            cost=Decimal(str(call["billed_usd"]))
            if not cost.is_finite() or cost<0: raise ValueError("invalid billing")
            costs.append(cost)
        if not costs: raise ValueError("missing call ledger")
        if row["billing_reconciled"] is not True: raise ValueError("unreconciled billing")
        groups[host,arm][key]=(row["solved"],sum(costs),row["protocol_id"])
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
        result[h]["quality_gate"]="INCONCLUSIVE_PENDING_PAIRED_CI"
    return result

if __name__=="__main__":
    with open(sys.argv[1],encoding="utf-8") as f: print(json.dumps(evaluate([json.loads(x) for x in f if x.strip()]),indent=2))
