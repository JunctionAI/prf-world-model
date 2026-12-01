"""Validate and merge the offline snapshots and contributions into the world map."""
import csv
import json
import unicodedata
from collections import Counter, defaultdict
from datetime import date

from curated import DIR
from roles import role_weight
from validate import load_checked
from world_data import (ROOT, NZ, SEED, WORLD, AS_OF, header, input_folders,
                        currency, load_fx, mass_score, stale, usd_value, write_csv, write_json)


def name_key(node):
    name = unicodedata.normalize('NFKD', node['name'].casefold())
    return node['country'], ''.join(c for c in name if c.isalnum())


def link_names(nodes, edges, origins):
    nz_index = defaultdict(list)
    for ident, node in nodes.items():
        if origins[ident][0] == NZ:
            nz_index[name_key(node)].append(ident)
    for ident, node in nodes.items():
        if origins[ident][0] == NZ or (origins[ident][0] != SEED and not ident.startswith('wd-')):
            continue
        for nz_id in nz_index[name_key(node)]:
            edges.append(dict(edge_id=f'match-{nz_id}-{ident}', src=nz_id, dst=ident,
                 src_name=nodes[nz_id]['name'], dst_name=node['name'], edge_type='same_as',
                 role='name match', confidence='low', as_of=AS_OF, source_url=node['source_url']))


def score(nodes, edges, rates):
    directions = defaultdict(Counter)
    scores = Counter()
    seen_roles = set()
    for node in nodes.values():
        usd = usd_value(node, rates)
        node['mass_usd'] = usd if usd is not None else ''
        node['mass_norm'] = mass_score(usd) if usd is not None else ''
    for edge in edges:
        person, org = nodes[edge['src']], nodes[edge['dst']]
        if person['entity_type'] != 'person' or org['entity_type'] in ('person','gap'):
            continue
        kind, role = edge['edge_type'], edge['role']
        if kind not in ('leads','directs','executive_of','employed_by','appointed_by'):
            continue
        key = (edge['src'], edge['dst'], kind, role.casefold())
        if key in seen_roles:
            continue
        seen_roles.add(key)
        weight = role_weight(role)[0]
        if kind == 'leads':
            weight = 3
        elif kind == 'employed_by':
            weight = 0.5
        elif role == 'Director/manager':
            weight = 1
        amount = weight * (org['mass_norm'] or 0.5)
        scores[edge['src']] += amount
        directions[edge['src']][org['direction']] += amount
    for ident, person in nodes.items():
        if person['entity_type'] != 'person':
            continue
        if directions[ident]:
            direction = directions[ident].most_common(1)[0][0]
            person.update(direction=direction, direction_label=DIR.get(direction, direction),
                          direction_basis='weighted mode of the directions of the orgs they serve')
        if person['mass_status'] != 'MEASURED':
            total = round(scores[ident], 6)
            person.update(mass_value=total, mass_norm=total, mass_status='DERIVED', mass_date=AS_OF,
                          mass_source='computed from edges.csv',
                          mass_unit='DERIVED sum of role weight × organisation mass score')


def top(rows):
    ranked = sorted((r for r in rows if r['mass_norm'] != ''),
                    key=lambda r: (-r['mass_norm'], -float(r['mass_usd'] or 0), r['entity_id']))
    return [{k:n[k] for k in ('entity_id','name','mass_value','mass_unit','mass_status','mass_usd','mass_norm')}
            for n in ranked[:25]]


def world_stats(nodes, edges, predictions, fx, built):
    people = [n for n in nodes if n['entity_type'] == 'person']
    orgs = [n for n in nodes if n['entity_type'] not in ('person','gap')]
    anchors = [n for n in orgs if n.get('anchor_group')]
    measured = [n for n in anchors if n['mass_status'] == 'MEASURED']
    return dict(build_date=built, as_of=AS_OF, fx_date=fx['date'], fx_source=fx['source'],
                nodes=len(nodes), edges=len(edges), predicted_edges=len(predictions),
                nodes_by_type=Counter(n['entity_type'] for n in nodes),
                nodes_by_country=Counter(n['country'] for n in nodes),
                nodes_by_direction=Counter(n['direction'] for n in nodes),
                edges_by_type=Counter(e['edge_type'] for e in edges),
                top_orgs=top(orgs), top_people=top(people), anchors=len(anchors),
                measured_anchors=len(measured), persons_with_net_worth=sum(n['mass_status']=='MEASURED' for n in people),
                anchors_with_stale_mass=[{k:n[k] for k in ('entity_id','name','mass_date','mass_source')}
                                         for n in measured if stale(n['mass_date'])],
                supplemental_fx=fx['supplemental'],
                missing_fx_currencies=Counter(currency(n['mass_unit']) for n in nodes
                                              if n['mass_status']=='MEASURED' and n['mass_usd']==''),
                missing_fx=[n['entity_id'] for n in nodes if n['mass_status']=='MEASURED' and n['mass_usd']==''])


def build():
    for folder in (NZ, SEED):
        for name in ('nodes.csv', 'edges.csv'):
            if not (folder / name).is_file():
                raise SystemExit(f'Missing required build input: {folder / name}')
    nodes, edges, origins = load_checked(input_folders())
    link_names(nodes, edges, origins)
    fx = load_fx()
    score(nodes, edges, fx['usd_per_unit'])
    with (NZ/'predicted-edges.csv').open(encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f)
        prediction_fields = [*reader.fieldnames, 'layer']
        predictions = [dict(row, layer='prediction') for row in reader]
    for p in predictions:
        if p['source_id'] not in nodes or p['target_id'] not in nodes:
            raise ValueError(f"Missing endpoint on NZ prediction {p['rank']}")
    built = date.today().isoformat()
    stats = world_stats(list(nodes.values()), edges, predictions, fx, built)
    data = dict(nodes=[dict(id=n['entity_id'], name=n['name'], t=n['entity_type'], d=n['direction'],
                     c=n['country'], anchor=bool(n.get('anchor_group')), m=n['mass_norm'], ms=n['mass_status'],
                     mv=n['mass_value'], mu=n['mass_unit'], md=n['mass_date'], src=n['source_url'],
                     msrc=n.get('mass_source',''), notes=n.get('notes','')) for n in nodes.values()],
                links=[dict(a=e['src'], b=e['dst'], k=e['edge_type'], r=e['role'], src=e['source_url'],
                            confidence=e['confidence']) for e in edges],
                predictions=[dict(a=p['source_id'], b=p['target_id'], k='prediction', r=p['reasoning']) for p in predictions],
                directions=DIR, built=built)
    template = (ROOT/'scripts/world_template.html').read_text(encoding='utf-8')
    payload = json.dumps(data, ensure_ascii=True, separators=(',', ':'), allow_nan=False).replace('<', r'\u003c')
    WORLD.mkdir(parents=True, exist_ok=True)
    for filename, rows in [('nodes.csv', nodes.values()), ('edges.csv', edges)]:
        columns = dict.fromkeys(header(NZ/filename))
        for row in rows:
            columns.update(dict.fromkeys(row))
        write_csv(WORLD/filename, columns, rows)
    write_csv(WORLD/'predicted-edges.csv', prediction_fields, predictions)
    write_json(WORLD/'stats.json', stats)
    (ROOT/'viz/WORLD-MAP-3D.html').write_text(template.replace('__DATA__', payload), encoding='utf-8')
    print(f"World: {stats['nodes']} nodes, {stats['edges']} edges, {len(predictions)} predictions")


if __name__ == '__main__':
    build()
