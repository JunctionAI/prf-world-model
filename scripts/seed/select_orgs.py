"""Pick the seed organisations from the raw Wikidata pulls, then fetch their details and people. Cached in raw/global/wikidata/."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fetch_wikidata import OUT, details, people, sparql, index_members, employees, networth
L = lambda n: json.load(open(os.path.join(OUT, n + '.json')))
q = lambda u: u.split('/')[-1]

def latest(rows, min_date='2023-01-01'):
    best = {}
    for b in rows:
        x = q(b['x']['value']); d = b.get('date', {}).get('value', '')[:10]; v = float(b['v']['value'])
        if x not in best or (d, v) > (best[x][1], best[x][0]): best[x] = (v, d)
    return {k: v for k, v in best.items() if v[1] >= min_date}

if __name__ == '__main__':
    comp = latest(L('companies_mcap'), '0000')  # keep stale values; mass_date shows the age
    top = dict(sorted(comp.items(), key=lambda kv: -kv[1][0])[:500])
    idx = {}
    for b in index_members(): idx.setdefault(q(b['x']['value']), []).append(q(b['idx']['value']))
    am = latest(L('any_aum'), '2021-01-01')
    swf = sorted({q(b['x']['value']) for b in L('swf_anyunit') + L('swf_members')})
    pen = sorted({q(b['x']['value']) for b in L('pension_anyunit') + L('pension_members')})
    g20 = L('g20')
    states = sorted({q(b['c']['value']) for b in g20}); cbs = sorted({q(b['cb']['value']) for b in g20 if 'cb' in b})
    sel = dict(index_members=idx, companies=top, asset_aum=am, swf=swf, pension=pen, states=states, central_banks=cbs)
    json.dump(sel, open(os.path.join(OUT, '..', 'selection.json'), 'w'), indent=0)
    orgs = sorted(set(idx) | set(top) | set(am) | set(swf) | set(pen) | set(states) | set(cbs))
    print('orgs', len(orgs), {k: len(v) for k, v in sel.items()})
    details(orgs, 'details')
    pr = people(orgs, 'people')
    employees(orgs, 'employees')
    persons = sorted({q(b['p']['value']) for b in pr if 'end' not in b})
    print('persons', len(persons))
    networth(persons, 'person')
