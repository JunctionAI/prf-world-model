import csv, json
import os
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
N={r['entity_id']:r for r in csv.DictReader(open(B+'data/nz/nodes.csv'))}
S=json.load(open(B+'data/nz/stats.json'))
f=lambda v:f"{float(v)/1e9:,.2f}b"
out=[]
O=sorted([r for r in N.values() if r['mass_status']=='MEASURED'],key=lambda r:-float(r['mass_value']))[:20]
out.append('| # | Entity | Type | Direction | Mass | Measure | As at | Source |\n|---|---|---|---|---|---|---|---|')
for i,r in enumerate(O,1): out.append(f"| {i} | {r['name']} | {r['entity_type']} | {r['direction_label']} | {f(r['mass_value'])} | {r['mass_unit']} | {r['mass_date']} | {r['mass_source']} |")
out.append('\nCONNECTORS')
P=sorted([r for r in N.values() if r['entity_type']=='person' and int(r['orgs_touched'])>=2],key=lambda r:-float(r['bridged_mass_nzd']))[:10]
out.append('| # | Person | Public roles in the map | Directions bridged | Measured mass touched (NZ$) | Betweenness |\n|---|---|---|---|---|---|')
for i,r in enumerate(P,1): out.append(f"| {i} | {r['name']} | {r['notes'].replace('@',' at ')} | {r['directions_touched']} | {f(r['bridged_mass_nzd'])} | {r['betweenness']} |")
out.append('\nBETWEENNESS')
Q=sorted([r for r in N.values() if r['entity_type']=='person'],key=lambda r:-float(r['betweenness']))[:10]
out.append('| # | Person | Roles | Betweenness |\n|---|---|---|---|')
for i,r in enumerate(Q,1): out.append(f"| {i} | {r['name']} | {r['notes'].replace('@',' at ')} | {r['betweenness']} |")
out.append('\nPATHS')
out.append('| On-ramp | Target | People in path | Path |\n|---|---|---|---|')
for p in S['ppaths']:
    if p['target'] in ('Guardians of New Zealand Superannuation','Accident Compensation Corporation','Fisher & Paykel Healthcare Corporation Limited','Infratil Limited','Xero'):
        out.append(f"| {p['onramp']} | {p['target']} | {p['people'] if p['people'] is not None else 'none'} | {p['path']} |")
out.append('\nUNMEASURED\n'+'; '.join(S['stats']['unmeasured_orgs']))
out.append('\nGAPS')
for g in S['gaps']: out.append(f"- **{g['name']}.** {g['reason']}")
out.append('\nMASSDIR')
for k,v in sorted(S['stats']['mass_by_dir'].items(),key=lambda x:-x[1]): out.append(f"| {k} | {v/1e9:,.1f}b |")
open(B+'data/nz/tables.md','w').write('\n'.join(out))
print(json.dumps(S['stats']['types']), json.dumps(S['stats']['edge_types']))
