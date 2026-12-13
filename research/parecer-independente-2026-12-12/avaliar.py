"""Avalia a decisão de adoção em um ensaio pareado pré-especificado, sem rede."""
import argparse
import csv
import json
import math
import random
from pathlib import Path

def binom_cdf(k, n, p):
    if k < 0: return 0.0
    if k >= n or p == 0: return 1.0
    if p == 1: return 0.0
    # Use the shorter tail when possible; log probabilities avoid underflow.
    if k > n // 2: return max(0.0, 1 - binom_cdf(n-k-1, n, 1-p))
    a, b = math.log(p), math.log1p(-p)
    logs = [n*b]
    for i in range(1,k+1):
        logs.append(logs[-1] + math.log(n-i+1)-math.log(i)+a-b)
    peak=max(logs)
    return min(1.0, math.exp(peak)*math.fsum(math.exp(x-peak) for x in logs))

def cp_upper(k, n, alpha):
    if k == n: return 1.0
    if k == 0: return -math.expm1(math.log(alpha)/n)
    l, r = 0.0, 1.0
    for _ in range(52):
        p=(l+r)/2
        if binom_cdf(k,n,p)>alpha: l=p
        else: r=p
    return r

def read(path, requested):
    out={a:{} for a in requested}
    with Path(path).open(encoding='utf-8-sig',newline='') as f:
        rd=csv.DictReader(f)
        if not {'tarefa','braco','resolveu','custo_micro_usd'} <= set(rd.fieldnames or []):
            raise ValueError('Cabeçalho: tarefa,braco,resolveu,custo_micro_usd')
        for r in rd:
            a=r['braco'].strip()
            if a not in out: raise ValueError('Braço não pré-registrado: '+a)
            task=r['tarefa'].strip()
            if not task or task in out[a]: raise ValueError('Tarefa vazia ou duplicada no mesmo braço.')
            if r['resolveu'] not in ('0','1'): raise ValueError('O verificador deve marcar 0 ou 1.')
            c=r['custo_micro_usd'].strip()
            if not c.isascii() or not c.isdigit(): raise ValueError('Custo ausente ou inválido; não converter ausente em zero.')
            out[a][task]=(int(r['resolveu']),int(c))
    ids=sorted(out[next(iter(out))])
    if not ids or any(set(t)!=set(ids) for t in out.values()):
        raise ValueError('Os braços não têm o mesmo conjunto de tarefas. Sem descartar linhas unilateralmente.')
    return {a:[d[t] for t in ids] for a,d in out.items()}

def compare(candidate, fixed, alpha, draws, seed=20261212):
    n=len(fixed)
    if n==0 or len(candidate)!=n: raise ValueError('Pareamento incompleto.')
    b=sum(y==1 and z==0 for (y,_),(z,_) in zip(candidate,fixed))
    c=sum(y==0 and z==1 for (y,_),(z,_) in zip(candidate,fixed))
    lb=max(-1.0,(1-cp_upper(n-b,n,alpha/2))-cp_upper(c,n,alpha/2))
    y,x=map(sum,zip(*candidate)); z,w=map(sum,zip(*fixed))
    reported={'n':n,'so_candidato':b,'so_fixo':c,
        'delta_qualidade_pp':100*(b-c)/n,'limite_inferior_qualidade_pp':100*lb,
        'candidato_usd_por_solucao':x/y/1e6 if y else None,
        'fixo_usd_por_solucao':w/z/1e6 if z else None}
    if y==0 or z==0 or w==0:
        return dict(reported,limite_superior_razao_custo=None,passa=False)
    # Preserve the two observations as a block in each draw.
    pairs=[(*a,*f) for a,f in zip(candidate,fixed)]
    rnd=random.Random(seed)
    sims=[]
    for _ in range(draws):
        g,xc,h,wf=map(sum,zip(*rnd.choices(pairs,k=n)))
        sims.append(xc*h/(wf*g) if g and h and wf else math.inf)
    sims.sort()
    q=sims[min(draws-1,math.ceil((1-alpha)*draws)-1)]
    return dict(reported,limite_superior_razao_custo=q if math.isfinite(q) else None,
                passa=lb>=-0.03 and q<1.0)

def selftest():
    import tempfile
    a=[(int(i%5!=0),100_000) for i in range(500)]
    f=[(y,200_000) for y,_ in a]
    assert compare(a,f,.025,500)['passa']
    assert not compare(a[:20],f[:20],.025,500)['passa']
    assert not compare(f,a,.025,500)['passa']
    assert not compare([(int(i%3!=0),10_000) for i in range(500)],f,.025,500)['passa']
    assert not compare([(0,100_000)]*500,f,.025,500)['passa']
    assert abs(cp_upper(0,20,.025)-(1-.025**.05))<1e-14
    assert abs(binom_cdf(1,4,.5)-.3125)<1e-14
    assert abs(binom_cdf(3,4,.5)-.9375)<1e-14
    cases=[
        ('t1,F,1,10\nt1,A,1,10\n', True),
        ('t1,F,1,10\nt1,A,1,\n',False),
        ('t1,F,1,10\nt2,A,1,10\n',False),
        ('t1,F,1,10\nt1,A,1,10\nt1,A,0,5\n',False),
        ('t1,F,1,10\nt1,A,1,0\n',True),
    ]
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/'a.csv'
        for body, success in cases:
            p.write_text('tarefa,braco,resolveu,custo_micro_usd\n'+body,encoding='utf-8')
            try: read(p,['F','A']); ok=True
            except ValueError: ok=False
            assert ok==success
    print('13 verificações passaram, sem rede.')

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('csv',nargs='?')
    ap.add_argument('--fixos',nargs='+',default=[])
    ap.add_argument('--candidatos',nargs='+',default=[])
    ap.add_argument('--self-test',action='store_true')
    args=ap.parse_args()
    if args.self_test: return selftest()
    if not args.csv or not args.fixos or not args.candidatos:
        ap.error('Informe CSV, --fixos e --candidatos.')
    ids=args.fixos+args.candidatos
    if len(ids)!=len(set(ids)): ap.error('Braços duplicados.')
    try: data=read(args.csv,ids)
    except (ValueError,AttributeError,KeyError) as e: ap.error(str(e))
    k=len(args.fixos)*len(args.candidatos)
    alpha=.05/(2*k)
    draws=max(20000,math.ceil(100/alpha))
    res={a:{b:compare(data[a],data[b],alpha,draws) for b in args.fixos} for a in args.candidatos}
    print(json.dumps({'comparacoes':res,'passaram':[a for a,rows in res.items() if all(r['passa'] for r in rows.values())]},indent=2,ensure_ascii=False))
if __name__=='__main__': main()
