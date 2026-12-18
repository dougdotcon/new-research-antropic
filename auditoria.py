"""Python 3.12. Execute na pasta que contém tamesis_discovery_engine.
Use claim.py, registry.py, runner.py e reproduction.py do arquivo Tamesis
06_DISCOVERY_ENGINE/src/tamesis_discovery_engine, sem __init__.py.
Fonte https://conjectures.claude.com/genome-gazing/29 figura 3a.
Reanálise exploratória retrospectiva. Cada tupla contém tamanho do grupo,
positivos no grupo, tamanho do controle e positivos no controle.
"""
from math import comb
from itertools import combinations
from tempfile import TemporaryDirectory
from tamesis_discovery_engine.registry import Registry
from tamesis_discovery_engine.runner import Runner, TestPlan
from tamesis_discovery_engine.reproduction import Reproducer, ReproductionPlan

def fisher(cases):
    result={}
    for name,(n,a,m,b) in cases.items():
        k=a+b
        result[name]=sum(comb(n,i)*comb(m,k-i) for i in range(a,min(n,k)+1))/comb(n+m,k)
    return result

def enumerate_labels(cases):
    result={}
    for name,(n,a,m,b) in cases.items():
        count=total=0
        for group in combinations(range(n+m),n):
            total+=1
            count+=sum(i<a+b for i in group)>=a
        result[name]=count/total
    return result

cases=dict(observado=[4,4,15,0], tres_grupos=[3,3,15,0], dois_grupos=[2,2,15,0],
           um_grupo=[1,1,15,0], uma_reclassificacao=[4,3,15,0],
           duas_reclassificacoes=[4,2,15,0])
with TemporaryDirectory() as d:
    reg=Registry(d+"/claims")
    run=Runner(reg,d+"/runs")
    cid=reg.create("CC29 exploratória","Maior frequência de duas alças previstas em 8 vs 5 nt").id
    reg.advance(cid,"PRE_REGISTERED",note="Plano local após conhecer as contagens publicadas.")
    plan=TestPlan("Fisher unilateral","1",fisher,dict(cases=cases))
    run.lock(cid,plan)
    result=run.run(cid,plan)
    assert result.success,result.exception_message
    rep=Reproducer(reg,run,d+"/reps").reproduce(cid,ReproductionPlan("Enumeração","1",enumerate_labels))
    assert result.result==rep.reproduced_result
    print(rep.verdict,result.result)
