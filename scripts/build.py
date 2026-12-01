import json, re, math, csv, itertools, collections, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import networkx as nx
from curated import *
from roles import role_weight
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = BASE + '/raw/nz'
OUT = BASE + '/data/nz'
# Open-data mode: mass values from sources whose terms do not allow redistribution
# (NZX market data, Morningstar figures via MoneyHub) are NOT shipped in this repo.
# If you have your own access, put them in a private folder and point PRF_LOCAL_DIR at it:
#   nzx_caps.json = {"<NZX code>": <market cap NZD>, ...}; restricted_mass.json = {"ANZ KiwiSaver": [value, unit, date, url, note], ...}
LOCAL = os.environ.get('PRF_LOCAL_DIR', '')
RESTRICTED_DOMAINS = ('nzx.com/markets', 'moneyhub.co.nz', '6ix.com')
def _local(name):
    p = os.path.join(LOCAL, name)
    return json.load(open(p)) if LOCAL and os.path.exists(p) else {}
def slug(s): return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')
HON = r"^(Dame|Sir|Dr|Hon|Professor|Prof|Mr|Mrs|Ms|Miss|Mx)\.?\s+"
def norm_person(n):
    n = re.sub(r'\s+', ' ', n.replace('\u2019', "'")).strip()
    while re.match(HON, n): n = re.sub(HON, '', n)
    n = n.replace('Raumati Tu\'ua', 'Raumati-Tu\'ua')
    n = re.sub(r'(\s+(ONZM|MNZM|CNZM|KNZM|DNZM|QSO|CBE|OBE|AO|JP|KC))+$', '', n)
    return n
ALIAS = {'Hinerangi Raumati-Tu\'ua': 'Hinerangi Raumati-Tu\'ua', 'Peter McBride': 'Peter McBride'}

nodes = {}; edges = []
def add_node(id, **kw):
    if id not in nodes: nodes[id] = dict(entity_id=id, country='NZ', **kw)
    return nodes[id]
# ---------- NZX orgs ----------
boards = json.load(open(RAW + '/nzx_boards.json'))
_caps = _local('nzx_caps.json')
for _c, _v in boards.items():
    if _v.get('cap') is None and _c in _caps: _v['cap'] = _caps[_c]
_rm = _local('restricted_mass.json')
for _k in list(MASS):
    _m = MASS[_k]
    if any(d in str(_m) for d in RESTRICTED_DOMAINS):
        if _k in _rm: MASS[_k] = tuple(_rm[_k])
        else: del MASS[_k]
code_id = {}
for code, v in boards.items():
    oid = 'nz-nzx-' + code.lower(); code_id[code] = oid
    name = re.sub(r'\s*\(NS\)', '', v['name']).replace('&#x27;', "'")
    add_node(oid, entity_type='company', name=name, direction=NZX_DIR[code], direction_basis='Build-agent classification of the listed business line (not GICS)',
             mass_value=v['cap'] if v['cap'] is not None else '', mass_unit='NZD market capitalisation (NZX)' if v['cap'] is not None else 'NZD market capitalisation: not redistributed (NZX market data licence); look up at source', mass_date=AS_OF, mass_source=NZX_SRC, mass_status='MEASURED' if v['cap'] is not None else 'UNMEASURED',
             source_url=NZX_CO.format(code=code), confidence='high', listing='NZX:' + code, notes='')
    has_ceo = any('chief executive' in r.lower() for _, r in v['people'])
    for pn, r in v['people']:
        rl = r.lower()
        keep = ('director' in rl and 'managing director' not in rl) or 'chair' in rl or 'chief executive' in rl or (rl.strip()=='managing director' and not has_ceo)
        if 'chief financial' in rl or 'secretary' in rl or 'counsel' in rl: keep = 'director' in rl and 'chief' not in rl
        if not keep: continue
        p = norm_person(pn); pid = 'p-' + slug(p)
        add_node(pid, entity_type='person', name=p, source_url=NZX_CO.format(code=code), confidence='high', notes='public role only')
        edges.append(dict(src=pid, dst=oid, edge_type='executive_of' if ('chief executive' in rl or rl.strip()=='managing director') and 'director' not in rl.replace('managing director','') else 'directs',
                          role=r, value='', value_unit='', start_date='', end_date='', as_of=AS_OF, appointing_body='', source_url=NZX_CO.format(code=code), confidence='high'))
ALIAS_ORG = {'Spark New Zealand Limited': code_id['SPK'], 'Fletcher Building Limited': code_id['FBU']}
def org_id(name):
    if name in code_id: return code_id[name]
    if name in ALIAS_ORG: return ALIAS_ORG[name]
    return 'nz-org-' + slug(name)

# ---------- Treasury crown boards ----------
trows = json.load(open(RAW + '/treasury_rows.json'))
for r in trows:
    oid = org_id(r['org'])
    m = MASS.get(r['org'])
    add_node(oid, entity_type=TSY_TYPE.get(r['org'], 'company'), name=r['org'], direction=TSY_DIR.get(r['org'], 'government'),
             direction_basis='Build-agent classification of the entity mandate', mass_value=m[0] if m else '', mass_unit=m[1] if m else '',
             mass_date=m[2] if m else '', mass_source=m[3] if m else '', mass_status='MEASURED' if m else 'UNMEASURED',
             source_url=TSY, confidence='high', listing='Crown portfolio (Treasury)', notes=(m[4] if m else 'Crown-owned or part-owned; size not fetched in v1'))
    p = norm_person(r['person']); pid = 'p-' + slug(p)
    add_node(pid, entity_type='person', name=p, source_url=TSY, confidence='high', notes='public role only')
    crown = 'non crown' not in r['role'].lower()
    edges.append(dict(src=pid, dst=oid, edge_type='directs', role=r['role'], value='', value_unit='', start_date=r['start'], end_date=r['end'], as_of=AS_OF,
                      appointing_body='NZ Crown (Treasury current directors list)' if crown else 'non-Crown shareholder', source_url=TSY, confidence='high'))

# ---------- extra orgs ----------
for name, spec in EXTRA_ORGS.items():
    if spec is None: continue
    t, d, src = spec; oid = org_id(name); m = MASS.get(name)
    add_node(oid, entity_type=t, name=name, direction=d, direction_basis='Build-agent classification of public mandate', mass_value=m[0] if m and m[0] else '',
             mass_unit=m[1] if m and m[0] else '', mass_date=m[2] if m and m[0] else '', mass_source=m[3] if m and m[0] else '',
             mass_status='MEASURED' if m and m[0] else 'UNMEASURED', source_url=src, confidence='high', listing='', notes=(m[4] if m and m[0] else 'size not public or not fetched in v1'))
for (p, org, role, src, conf) in ROLES:
    p = norm_person(p); pid = 'p-' + slug(p); oid = org_id(org)
    assert oid in nodes, org
    add_node(pid, entity_type='person', name=p, source_url=src, confidence=conf, notes='public role only')
    et = 'employed_by' if 'employee' in role.lower() or 'officer' in role.lower() and 'chief executive' not in role.lower() else ('executive_of' if 'chief executive' in role.lower() or 'founder' in role.lower() or 'owner' in role.lower() or 'managing partner' in role.lower() else 'directs')
    if 'appointee' in role.lower(): et = 'appointed_by'
    if 'partner' in role.lower() and 'managing' not in role.lower(): et = 'executive_of'
    edges.append(dict(src=pid, dst=oid, edge_type=et, role=role, value='', value_unit='', start_date='', end_date='', as_of=AS_OF, appointing_body='', source_url=src, confidence=conf))
crown = org_id('NZ Crown (shareholding Ministers)')
for (s, d, t, v, u, dt, src, conf) in ORG_EDGES:
    edges.append(dict(src=org_id(s), dst=org_id(d), edge_type=t, role='', value='' if v is None else v, value_unit=u, start_date='', end_date='', as_of=dt, appointing_body='', source_url=src, confidence=conf))
for s in SOE_100:
    edges.append(dict(src=crown, dst=org_id(s), edge_type='owns_pct', role='', value=100, value_unit='%', start_date='', end_date='', as_of='2025-03', appointing_body='', source_url=S_BIM, confidence='high'))
for o in ['Guardians of New Zealand Superannuation','Accident Compensation Corporation','Government Superannuation Fund Authority','Reserve Bank of New Zealand','New Zealand Infrastructure Commission/Te Waihanga','Natural Hazards Commission Toka Tū Ake','Public Trust','New Zealand Lotteries Commission','National Infrastructure Funding and Financing Limited','Crown Infrastructure Delivery Limited','New Zealand Green Investment Finance Limited','Television New Zealand Limited','Radio New Zealand Limited','The Network for Learning Limited','Education Payroll Limited','Ferry Holdings Limited','Crown Irrigation Investments Limited','National Provident Fund']:
    edges.append(dict(src=crown, dst=org_id(o), edge_type='appoints_board', role='Crown appoints the board', value='', value_unit='', start_date='', end_date='', as_of=AS_OF, appointing_body='', source_url=TSY, confidence='high'))
for e in edges: assert e['src'] in nodes and e['dst'] in nodes, e
# dedupe edges
seen = set(); E2 = []
for e in edges:
    k = (e['src'], e['dst'], e['edge_type'], str(e['value_unit']))
    if k in seen: continue
    seen.add(k); E2.append(e)
edges = E2

# ---------- mass ----------
def org_norm(n):
    v = n.get('mass_value')
    return max(0.5, math.log10(float(v)) - 6) if v not in ('', None) else None
for n in nodes.values():
    if n['entity_type'] != 'person': n['mass_norm'] = org_norm(n)
P_EDGE = {'directs', 'executive_of', 'employed_by', 'appointed_by'}
pdir = collections.defaultdict(lambda: collections.Counter())
for n in nodes.values():
    if n['entity_type'] != 'person': continue
    rs = [e for e in edges if e['src'] == n['entity_type'] or e['src'] == n['entity_id']]
    tot = 0; seats = 0; parts = []
    for e in rs:
        o = nodes[e['dst']]; w, cls = role_weight(e['role'])
        if e['edge_type'] == 'employed_by': w = 0.5
        on = o['mass_norm'] if o['mass_norm'] is not None else 0.5
        tot += w * on; seats += 1 if e['edge_type'] in ('directs', 'appointed_by') else 0
        pdir[n['entity_id']][o['direction']] += w * (on + 1)
        parts.append(f"{cls} at {o['name'][:40]}")
    n['mass_value'] = round(tot, 2); n['mass_unit'] = 'DERIVED: sum(role weight x org mass score); chair 3, deputy 2, CEO/founder 2.5, director 1.5, exec 1, staff 0.5'
    n['mass_status'] = 'DERIVED'; n['mass_date'] = AS_OF; n['mass_source'] = 'computed from edges.csv'; n['mass_norm'] = round(tot, 2)
    n['board_seats'] = seats; n['roles'] = len(rs)
    n['direction'] = pdir[n['entity_id']].most_common(1)[0][0]
    n['direction_basis'] = 'weighted mode of the directions of the orgs they serve'
    n['listing'] = ''
    n['notes'] = '; '.join(parts)[:300]

# ---------- graph ----------
G = nx.Graph()
for n in nodes: G.add_node(n)
for e in edges: G.add_edge(e['src'], e['dst'])
bet = nx.betweenness_centrality(G, normalized=True)
persons = [n for n in nodes.values() if n['entity_type'] == 'person']
orgs = [n for n in nodes.values() if n['entity_type'] != 'person']
def mval_nzd(o): return float(o['mass_value']) if o.get('mass_status') == 'MEASURED' and o['mass_value'] != '' else 0.0
for p in persons:
    os_ = [nodes[x] for x in G.neighbors(p['entity_id'])]
    p['orgs_touched'] = len(os_)
    p['bridged_mass_nzd'] = sum(mval_nzd(o) for o in os_)
    p['directions_touched'] = len(set(o['direction'] for o in os_))
    p['betweenness'] = round(bet[p['entity_id']], 5)
for n in nodes.values(): n.setdefault('betweenness', round(bet[n['entity_id']], 5))
for p in persons:
    srcs = set(e['source_url'].split('/companies/')[0] if '/companies/' in e['source_url'] else e['source_url'] for e in edges if e['src'] == p['entity_id'])
    nsrc = len(set(e['source_url'] for e in edges if e['src'] == p['entity_id']))
    p['identity_basis'] = 'single source page' if nsrc == 1 else f'name match across {nsrc} source pages (not verified against Companies Office IDs)'
    if nsrc > 1: p['confidence'] = 'medium'

# ---------- predictions (person-person, Adamic-Adar on the co-affiliation projection + direction alignment) ----------
PP = nx.Graph()
pid_set = {p['entity_id'] for p in persons}
for o in orgs:
    ms = sorted(set(e['src'] for e in edges if e['dst'] == o['entity_id'] and e['edge_type'] in ('directs', 'executive_of', 'appointed_by') and e['src'] in pid_set))
    for a, b in itertools.combinations(ms, 2):
        PP.add_edge(a, b); PP[a][b].setdefault('via', set()).add(o['name'])
for p in pid_set: PP.add_node(p)
def dvec(pid):
    c = pdir[pid]; s = math.sqrt(sum(v * v for v in c.values())) or 1
    return {k: v / s for k, v in c.items()}
def cos(a, b):
    va, vb = dvec(a), dvec(b); return sum(va[k] * vb.get(k, 0) for k in va)
cands = []
for u in PP:
    for w in PP[u]:
        for v in PP[w]:
            if v <= u or v == u or PP.has_edge(u, v): continue
            cands.append((u, v))
cands = set(cands)
preds = []
for u, v in cands:
    common = list(nx.common_neighbors(PP, u, v))
    aa = sum(1 / math.log(PP.degree(z)) for z in common if PP.degree(z) > 1)
    da = cos(u, v)
    score = aa * (0.6 + 0.4 * da)
    preds.append((score, aa, da, u, v, common))
preds.sort(reverse=True)
# diversity: at most 4 predictions sharing the same top intermediary
out = []; sig_count = collections.Counter(); per_person = collections.Counter()
for s, aa, da, u, v, common in preds:
    sig = (frozenset(o for z in common for o in PP[u][z]['via']), frozenset(o for z in common for o in PP[v][z]['via']))
    sig = frozenset([sig[0], sig[1]])
    if sig_count[sig] >= 1 or per_person[u] >= 2 or per_person[v] >= 2: continue
    sig_count[sig] += 1; per_person[u] += 1; per_person[v] += 1; out.append((s, aa, da, u, v, common))
    if len(out) == 50: break
pred_rows = []
for i, (s, aa, da, u, v, common) in enumerate(out, 1):
    via = []
    for z in common[:4]:
        via.append(f"{nodes[z]['name']} (with {nodes[u]['name']} on {', '.join(sorted(PP[u][z]['via']))[:60]}; with {nodes[v]['name']} on {', '.join(sorted(PP[v][z]['via']))[:60]})")
    pred_rows.append(dict(rank=i, source_id=u, target_id=v, source_name=nodes[u]['name'], target_name=nodes[v]['name'], predicted_edge_type='likely_tie (introduction distance 1)',
        score=round(s, 3), adamic_adar=round(aa, 3), direction_alignment=round(da, 3), shared_intermediaries=len(common),
        reasoning=f"PREDICTION, not a fact. Not on any common board in the data, but share {len(common)} board or leadership colleague(s): " + ' | '.join(via) + f". Direction alignment {da:.2f} ({DIR[nodes[u]['direction']]} vs {DIR[nodes[v]['direction']]}).",
        method='Adamic-Adar over co-affiliation projection x (0.6 + 0.4 x cosine of direction mix)', as_of=AS_OF))

# ---------- gaps ----------
def ids_dir(d, types=None): return [o['entity_id'] for o in orgs if o['direction'] == d and (types is None or o['entity_type'] in types)]
LEAD = {}
for e in edges:
    if e['edge_type'] in ('directs', 'executive_of', 'appointed_by'): LEAD.setdefault(e['dst'], set()).add(e['src'])
def shared_people(A, B):
    sa = set(x for a in A for x in LEAD.get(a, ())); sb = set(x for b in B for x in LEAD.get(b, ()))
    return sorted(nodes[x]['name'] for x in sa & sb)
cap_ids = ids_dir('capital'); ai_ids = ids_dir('ai_tech'); prim_ids = ids_dir('primary'); nzx_ids = [o['entity_id'] for o in orgs if o.get('listing', '').startswith('NZX')]
ai_bodies = [org_id('AI Forum New Zealand'), org_id('Tech New Zealand')]
sme_bodies = [org_id(x) for x in ['EMA (Employers and Manufacturers Association)', 'BusinessNZ', 'Business Central', 'Business South']]
mass_by_dir = collections.defaultdict(float)
for o in orgs: mass_by_dir[o['direction']] += mval_nzd(o)
stats = {}
stats['cap_ai_shared'] = shared_people(cap_ids, ai_ids)
stats['prim_ai_shared'] = shared_people(prim_ids, ai_ids)
stats['aibodies_nzx_shared'] = shared_people(ai_bodies, nzx_ids)
stats['smebodies_nzx_shared'] = shared_people(sme_bodies, nzx_ids)
stats['smebodies_ai_shared'] = shared_people(sme_bodies, ai_ids + ai_bodies)
prim_mass = sum(mval_nzd(nodes[i]) for i in prim_ids); ai_mass = sum(mval_nzd(nodes[i]) for i in ai_ids)
cap_mass = sum(mval_nzd(nodes[i]) for i in cap_ids)
jid = org_id('Junction Central Limited (Junction AI)'); tid = 'p-tom-hall-taylor'
GAPS = [
 ('gap-sme', 'Owner-run SME mass with almost no connectors', 'network', sme_bodies,
  f"{SME['firms']:,} NZ firms with fewer than 20 staff ({SME['share']}; {SME['emp']}; {SME['gdp']}; {SME['date']}). In this map that mass is only reachable through the business-association boards. People on those boards who also sit on an NZX board: {len(stats['smebodies_nzx_shared'])} ({', '.join(stats['smebodies_nzx_shared']) or 'none'}). Named SME owners or advisors on them: Andrew Hunt (owner-MD, Kinetics Group) and Jugdis Parbhu (BDO, NZ-owned SME clients)."),
 ('gap-capital-ai', 'Capital mass with thin AI-direction ties', 'capital', cap_ids[:6],
  f"Measured capital-pool and finance mass in the map is about NZ${cap_mass/1e9:,.0f}b. Only {len(stats['cap_ai_shared'])} people sit on both a capital node and an AI/tech node ({', '.join(stats['cap_ai_shared'][:8]) or 'none'}). Venture pools (Icehouse, Elevate, Blackbird) are under NZ$1b each against NZ$94.35b (Super Fund) and NZ$53.5b (ACC)."),
 ('gap-primary-ai', 'Primary-industry mass with no AI-direction board ties', 'primary', prim_ids[:6],
  f"Measured primary-industry mass (NZX caps + Zespri and Foodstuffs NI revenue) is about NZ${prim_mass/1e9:,.0f}b. Shared directors between primary and AI/tech nodes: {len(stats['prim_ai_shared'])} ({', '.join(stats['prim_ai_shared']) or 'none'})."),
 ('gap-aibodies', 'AI bodies are disconnected from listed-company boards', 'ai_tech', ai_bodies,
  f"People on the AI Forum executive council or the Tech NZ board who also hold an NZX board seat: {len(stats['aibodies_nzx_shared'])} ({', '.join(stats['aibodies_nzx_shared']) or 'none'}). AI council members are mostly staff of vendors (Spark, Microsoft, Google, AWS) and agencies, not directors of the mass."),
 ('gap-kiwisaver', 'KiwiSaver boards not mapped (data gap, UNMEASURED)', 'capital', [org_id(x) for x in ['ANZ KiwiSaver','ASB KiwiSaver','Fisher Funds','Milford Asset Management','Generate KiwiSaver','Simplicity']],
  "The top 10 KiwiSaver providers (most of the KiwiSaver market by assets; figures not redistributed here) sit in the map with no directors mapped. Their boards were not fetched in v1, so their bridging role is UNMEASURED."),
 ('gap-junction', 'Junction: no public path to the mass', 'ai_tech', [jid],
  "The only public tie found is Tom Hall-Taylor as founder and director of Junction Central Limited (getjunction.ai/about). There is no public board, investor or association tie from Junction to any node here. Shortest public paths are therefore UNDEFINED; the nearest on-ramps are joinable bodies (EMA, BusinessNZ regions, AI Forum, Tech NZ, Angel Association)."),
]
for gid, name, d, links, reason in GAPS:
    nodes[gid] = dict(entity_id=gid, country='NZ', entity_type='gap', name=name, direction=d, direction_basis='gap', mass_value='', mass_unit='', mass_date=AS_OF,
                      mass_source='', mass_status='GAP', source_url='', confidence='analysis', listing='', notes=reason, mass_norm=None, betweenness=0)

# on-ramp paths: shortest public paths from joinable bodies to top-mass orgs
onramps = ['EMA (Employers and Manufacturers Association)', 'BusinessNZ', 'AI Forum New Zealand', 'Tech New Zealand', 'Angel Association New Zealand', 'Institute of Directors', 'Icehouse Ventures']
top_orgs = sorted([o for o in orgs if o.get('mass_status') == 'MEASURED'], key=lambda o: -mval_nzd(o))[:10]
paths = []
for b in onramps:
    bid = org_id(b)
    for o in top_orgs:
        try:
            pth = nx.shortest_path(G, bid, o['entity_id'])
            paths.append(dict(onramp=b, target=o['name'], hops=len(pth) - 1, path=' > '.join(nodes[x]['name'] for x in pth)))
        except nx.NetworkXNoPath:
            paths.append(dict(onramp=b, target=o['name'], hops=None, path='no public path'))
GL = nx.Graph()
for e in edges:
    if e['edge_type'] in ('directs', 'executive_of', 'appointed_by', 'employed_by'): GL.add_edge(e['src'], e['dst'])
ppaths = []
top_people_orgs = [o for o in sorted([o for o in orgs if o.get('mass_status') == 'MEASURED'], key=lambda o: -mval_nzd(o)) if o['entity_id'] in GL][:10]
for b_ in onramps:
    bid = org_id(b_)
    for o in top_people_orgs:
        try:
            pth = nx.shortest_path(GL, bid, o['entity_id']); ppaths.append(dict(onramp=b_, target=o['name'], hops=len(pth) - 1, people=(len(pth) - 1) // 2, path=' > '.join(nodes[x]['name'] for x in pth)))
        except (nx.NetworkXNoPath, nx.NodeNotFound):
            ppaths.append(dict(onramp=b_, target=o['name'], hops=None, people=None, path='no public people path'))
comp = sorted(nx.connected_components(G), key=len, reverse=True)
stats.update(dict(n_nodes=len(nodes), n_persons=len(persons), n_orgs=len(orgs), n_edges=len(edges), n_gaps=len(GAPS), n_pred=len(pred_rows),
  components=[len(c) for c in comp[:8]], largest_component=len(comp[0]), junction_in_largest=jid in comp[0],
  types=collections.Counter(o['entity_type'] for o in orgs), edge_types=collections.Counter(e['edge_type'] for e in edges),
  unmeasured_orgs=sorted(o['name'] for o in orgs if o['mass_status'] == 'UNMEASURED'), mass_by_dir=dict(mass_by_dir)))
json.dump(dict(stats=stats, paths=paths, ppaths=ppaths, gaps=[dict(id=g[0], name=g[1], reason=g[4]) for g in GAPS]), open(OUT + '/stats.json', 'w'), indent=1, default=list)

# ---------- write CSVs ----------
NCOLS = ['entity_id','country','entity_type','name','direction','direction_label','direction_basis','mass_value','mass_unit','mass_date','mass_status','mass_source','mass_norm','board_seats','orgs_touched','bridged_mass_nzd','directions_touched','betweenness','listing','identity_basis','source_url','confidence','notes']
for n in nodes.values():
    n['direction_label'] = DIR.get(n['direction'], n['direction'])
for i, e in enumerate(edges, 1):
    e.update(edge_id=f'e{i:04d}', src_name=nodes[e['src']]['name'], dst_name=nodes[e['dst']]['name'])

if os.environ.get('PRF_PRESERVE_NZ_CSV') == '1':
    # The open snapshot can be rebuilt for display without rewriting its CSV files.
    with open(OUT + '/predicted-edges.csv', newline='') as f:
        pred_rows = list(csv.DictReader(f))
        for row in pred_rows:
            row['score'] = float(row['score'])
else:
    with open(OUT + '/nodes.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, NCOLS, extrasaction='ignore'); w.writeheader()
        for n in nodes.values():
            w.writerow(n)
    ECOLS = ['edge_id','src','dst','src_name','dst_name','edge_type','role','value','value_unit','start_date','end_date','as_of','appointing_body','source_url','confidence']
    with open(OUT + '/edges.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, ECOLS); w.writeheader()
        w.writerows(edges)
    with open(OUT + '/predicted-edges.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, list(pred_rows[0].keys())); w.writeheader(); [w.writerow(r) for r in pred_rows]

# ---------- viz json ----------
vn = []
for n in nodes.values():
    vn.append(dict(id=n['entity_id'], name=n['name'], t=n['entity_type'], d=n['direction'], m=n.get('mass_norm'), ms=n['mass_status'],
        mv=n.get('mass_value'), mu=n.get('mass_unit', ''), md=n.get('mass_date', ''), src=n.get('mass_source') or n.get('source_url', ''), s2=n.get('source_url', ''),
        seats=n.get('board_seats'), ot=n.get('orgs_touched'), notes=n.get('notes', '')[:400], b=n.get('betweenness', 0)))
vl = [dict(source=e['src'], target=e['dst'], k=e['edge_type'], r=e['role'], v=e['value'], u=e['value_unit'], src=e['source_url']) for e in edges]
for gid, name, d, links, reason in GAPS:
    for l in links: vl.append(dict(source=gid, target=l, k='gap', r='', v='', u='', src=''))
vp = [dict(source=r['source_id'], target=r['target_id'], k='pred', r=r['reasoning'], v=r['score'], u='', src='prediction') for r in pred_rows]
json.dump(dict(nodes=vn, links=vl, preds=vp, dirs=DIR), open(OUT + '/viz.json', 'w'))
print(json.dumps({k: stats[k] for k in ['n_nodes','n_persons','n_orgs','n_edges','n_gaps','n_pred','components','largest_component','junction_in_largest']}, default=list))
print(stats['types']); print(stats['edge_types'])
for k in ['cap_ai_shared','prim_ai_shared','aibodies_nzx_shared','smebodies_nzx_shared','smebodies_ai_shared']: print(k, stats[k])

tpl = open(BASE + '/scripts/template.html').read()
open(BASE + '/viz/NZ-SOCIETY-MAP-3D.html', 'w').write(tpl.replace('__DATA__', open(OUT + '/viz.json').read()))
print('html written')
