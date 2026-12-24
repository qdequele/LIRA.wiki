import statistics as stats,json,re,collections
from pathlib import Path
wd=Path(__file__).resolve().parent
points=collections.defaultdict(list)
for fn in ['report.txt','report2.txt','report3.txt']:
 for l in (wd/fn).read_text().splitlines():
    if l.startswith('raw '):
        _,dataset,case,obs=l.split(' ',3)
        t=json.loads(obs)
        assert [len(row) for row in t]==[18,18,18]
        points[dataset,case].extend(zip(*t))
assert len(points)==6
measures={}
for (dataset,case),obs in points.items():
    assert len(obs)==54
    base,word,stem=(stats.median(x) for x in zip(*obs))
    delta=[b-a for a,b,c in obs];pct=[100*(b-a)/a for a,b,c in obs]
    fst=[100*(c-a)/a for a,b,c in obs]
    measures[dataset,case]=[base,word,stem,stats.median(delta),stats.median(pct),stats.median(fst)]

print('dataset,segment,base_ns,word_ns,alias_ns,paired_delta_ns,paired_delta_percent,paired_alias_percent')
for (dataset,segment),v in measures.items():
    print(dataset,segment,*(f'{x:.2f}' for x in v),sep=',')
