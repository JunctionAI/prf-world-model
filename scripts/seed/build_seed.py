"""Build the global seed from cached Wikidata bindings and public curation tables."""
import csv
from decimal import Decimal
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from curated import DIR
from world_data import (AS_OF, ROOT, NZ, SEED, NODE_EXTRA, currency, header, read_json,
                        load_fx, stale, usd_value, write_csv, write_json)
from fetch_wikidata import INDICES

RAW = ROOT / 'raw/global'
BASIS = 'keyword map on Wikidata industry (P452) / instance (P31)'
COUNTRIES = {
    'Angola':'AO', 'Argentina':'AR', 'Australia':'AU', 'Azerbaijan':'AZ', 'Belgium':'BE',
    'Brazil':'BR', 'Canada':'CA', 'Cape Verde':'CV', 'Chile':'CL', 'Denmark':'DK', 'Egypt':'EG',
    'Finland':'FI', 'France':'FR', 'Gabon':'GA', 'Germany':'DE', 'Ghana':'GH', 'Iceland':'IS',
    'India':'IN', 'Indonesia':'ID', 'Ireland':'IE', 'Israel':'IL', 'Italy':'IT', 'Japan':'JP',
    'Kazakhstan':'KZ', 'Kingdom of the Netherlands':'NL', 'Kiribati':'KI', 'Kuwait':'KW',
    'Libya':'LY', 'Luxembourg':'LU', 'Mexico':'MX', 'Mongolia':'MN', 'Nauru':'NR',
    'Netherlands':'NL', 'Norway':'NO', "People's Republic of China":'CN', 'Qatar':'QA',
    'Russia':'RU', 'Saudi Arabia':'SA', 'Singapore':'SG', 'South Africa':'ZA', 'South Korea':'KR',
    'Spain':'ES', 'Sweden':'SE', 'Switzerland':'CH', 'Taiwan':'TW', 'Timor-Leste':'TL',
    'Turkey':'TR', 'Tuvalu':'TV', 'Ukraine':'UA', 'United Arab Emirates':'AE',
    'United Kingdom':'GB', 'United States':'US', 'internationality':'XX', '':'XX',
}
UNITS = dict(Q4917='USD', Q4916='EUR', Q132643='NOK', Q25224='GBP', Q8146='JPY',
             Q1104069='CAD', Q259502='AUD', Q202040='KRW', Q39099='CNY', Q25417='DKK',
             Q122922='SEK', Q25344='CHF', Q190951='SGD', Q1472704='NZD', Q41044='RUB', Q31015='TWD')
KEYWORDS = {
    'capital':r'bank|financ|insurance|pension|asset management|investment|private equity|fintech|monetary',
    'government':r'government agency|ministry|public administration|regulatory',
    'network':r'trade association|chamber of commerce|industry association|professional association',
    'health':r'health|pharma|medical|biotech|hospital\b|medicine',
    'property':r'real estate|house.building|building material|construction industry',
    'ai_tech':r'software|semiconductor|computer|information technolog|digital|telecom|electronics|internet|artificial intelligence|cloud computing|mobile phone|data processing',
    'energy_infra':r'energy|petroleum|gas industry|natural gas|electric power|electricity|public utility|water supply|pipeline|waste management',
    'primary':r'agricultur|food|dairy|fishing|forestry|beverage|grain|brew',
    'transport':r'transport|logistics|aviation|airline|railway|shipping|air travel',
    'consumer':r'retail|consumer|media|tourism|hospitality|clothing|fashion|cosmetic|perfum|video game|publishing|entertainment|tobacco|e-commerce',
    'industrial':r'manufactur|mining|chemical|aerospace|automotive|industrial|metal|engineering|steel',
}
ROLES = {
    'ceo':('executive_of','Chief executive'), 'chair':('directs','Chair'),
    'board_member':('directs','Director'), 'director_manager':('executive_of','Director/manager'),
    'head_of_state':('leads','Head of state'), 'head_of_government':('leads','Head of government'),
    'owned_by':('owns','Owner'), 'parent_org':('owns','Parent organisation'),
}


def bindings(pattern):
    for path in sorted((RAW / 'wikidata').glob(pattern + '.json')):
        for row in read_json(path):
            yield {key: field['value'].rsplit('/', 1)[-1] if field['type'] == 'uri' else field['value']
                   for key, field in row.items()
                   if key not in ('date', 'start') or field['type'] == 'literal'}


def entity_url(qid):
    return 'https://www.wikidata.org/entity/' + qid


def latest(rows, key='x', value='v'):
    best = {}
    for row in rows:
        if value not in row:
            continue
        # Prefer dated statements, then AUM over total assets on the same day.
        rank = (row.get('date', ''), row.get('prop') == 'P4103', row.get('unit', ''), float(row[value]))
        if row[key] not in best or rank > best[row[key]][0]:
            best[row[key]] = (rank, row)
    return {qid: row for qid, (_, row) in best.items()}


def classify(kind, details):
    if kind in ('state', 'government_body'):
        return 'government', BASIS
    if kind == 'capital_pool' or any(re.search(r'\bbank\b|banking|insurance', row.get('instLabel', ''), re.I) for row in details):
        return 'capital', BASIS
    for field in ('indLabel', 'instLabel'):
        labels = ' | '.join(row.get(field, '').lower() for row in details)
        for direction, pattern in KEYWORDS.items():
            if re.search(pattern, labels):
                return direction, BASIS
    return 'industrial', 'default'


def new_node(qid, name, kind, country, details=()):
    direction, basis = classify(kind, details)
    return dict(entity_id='wd-' + qid, wikidata_qid=qid, name=name, entity_type=kind,
                country=country, direction=direction, direction_label=DIR[direction],
                direction_basis=basis, source_url=entity_url(qid), confidence='medium',
                mass_status='UNMEASURED', notes='')


def measure(node, row, unit, value='v'):
    if row and unit:
        date = row.get('date', '')[:10] or 'UNDATED'
        node.update(mass_status='MEASURED', mass_unit=unit, mass_value=row[value], mass_date=date,
                    mass_source=node['source_url'], confidence='low' if stale(date) else 'medium')
        if stale(date):
            node['notes'] = (node['notes'][:112] + ' · stale').strip(' ·')


def public_description(desc):
    # Remove lifespan and birth qualifiers sometimes included in English role descriptions.
    desc = re.split(r'\bORCID\b', desc, flags=re.I)[0]
    desc = re.sub(r'\(\s*(?:born\b[^)]*|\d{4}\s*[-–—][^)]*)\)', '', desc, flags=re.I)
    if re.search(r'\bborn\s+(?:on |in )?\d|\b(?:son of|daughter of|married to|spouse of|wife of|husband of|resides at)\b', desc, re.I):
        return ''
    desc = re.sub(r'\s+([,;.])', r'\1', desc)
    return ' '.join(desc.split()).strip(' ,;.')[:120]


def curated_pools(nodes, groups):
    curated = set()
    with (SEED / 'capital-pools-curated.csv').open(encoding='utf-8-sig', newline='') as f:
        for row in csv.DictReader(f):
            key = row['entity_id'].removeprefix('wd-')
            groups[key] = [row['pool_kind']]
            node = nodes.setdefault(key, {})
            node.update({field: row[field] for field in (
                'entity_id', 'wikidata_qid', 'name', 'country', 'mass_value', 'mass_unit',
                'mass_date', 'source_url', 'confidence')})
            node.update(entity_type='capital_pool', anchor_group=row['pool_kind'],
                        mass_status='MEASURED', mass_source=row['source_url'], notes=row['notes'][:300],
                        direction='capital', direction_label=DIR['capital'], direction_basis='curated pool kind')
            curated.add(key)
    return curated


def apply_checks(nodes, edges, groups):
    excluded = set()
    with (SEED / 'checks.csv').open(encoding='utf-8-sig', newline='') as f:
        for row in csv.DictReader(f):
            key = row['entity_id'].removeprefix('wd-')
            if key not in nodes:
                continue
            if row['result'] == 'exclude':
                excluded.add(key)
            elif row['result'] == 'stale_or_wrong':
                node = nodes[key]
                notes = [node['notes'], 'flagged stale_or_wrong: ' + row['notes']]
                node['confidence'] = 'low'
                if re.search(r'\b(?:wrong|error|incorrect)\b', row['notes'], re.I) and node.get('mass_value'):
                    old_value = format(Decimal(node['mass_value']), ',f')
                    notes.append(f"Rejected {old_value} {node['mass_unit']} ({node['mass_date']})")
                    node.update(mass_status='UNMEASURED', mass_value='', mass_date='', mass_unit='', mass_source='')
                node['notes'] = ' · '.join(filter(None, notes))
    for key in excluded:
        del nodes[key]
        groups.pop(key, None)
    for edge in list(edges):
        if edge[0] in excluded or edge[1] in excluded:
            del edges[edge]
    return len(excluded)


def verified(nodes, curated):
    path = SEED / 'verified-mass.csv'
    if not path.exists():
        return
    with path.open(encoding='utf-8-sig', newline='') as f:
        for row in csv.DictReader(f):
            key = row['entity_id'].removeprefix('wd-')
            if key in curated:
                continue
            node = nodes[key]
            unit = row['mass_unit']
            if row['currency'] and currency(unit) != row['currency']:
                unit = (row['currency'] + ' ' + unit).strip()
            date = row['mass_date'] or 'UNDATED'
            notes = [node['notes'].removesuffix(' · stale') if node['notes'] != 'stale' else '', row['notes']]
            if stale(date):
                notes.append('stale')
            node.update(mass_status='MEASURED', mass_value=row['mass_value'], mass_unit=unit,
                        mass_date=date, mass_source=row['source_url'], confidence=row['confidence'],
                        notes=' · '.join(filter(None, notes)))


def build():
    selection = read_json(RAW / 'selection.json')
    groups = defaultdict(list)
    for group, qids in selection.items():
        for qid in qids:
            groups[qid].append(group)
    details = defaultdict(list)
    for row in bindings('details_*'):
        details[row['x']].append(row)
    states = list(bindings('g20'))
    state_country = {r['c']:r.get('iso', 'XX') for r in states}
    cb_countries = defaultdict(set)
    for row in states:
        if 'cb' in row:
            cb_countries[row['cb']].add(state_country[row['c']])
    caps = latest(bindings('companies_mcap'))
    pools = latest(row for pat in ('any_aum','swf_anyunit','pension_anyunit') for row in bindings(pat))
    gdps = latest(states, 'c', 'gdp')
    employees = latest(bindings('employees_*'))
    nodes = {}
    for qid, memberships in sorted(groups.items()):
        records = details[qid]
        kind = 'company'
        if 'states' in memberships:
            kind = 'state'
        elif 'central_banks' in memberships:
            kind = 'government_body'
        elif {'asset_aum', 'swf', 'pension'}.intersection(memberships):
            kind = 'capital_pool'
        country = next((COUNTRIES.get(r['countryLabel'], 'XX') for r in records if r.get('countryLabel')), 'XX')
        if country == 'XX' and len(cb_countries[qid]) == 1:
            country = next(iter(cb_countries[qid]))
        name = next((r['xLabel'] for r in records if r.get('xLabel')), qid)
        n = new_node(qid, name, kind, state_country.get(qid, country), records)
        n.update(anchor_group=' | '.join(memberships), lei=next((r['lei'] for r in records if 'lei' in r), ''),
                 listing=' | '.join(sorted({INDICES[i] for i in selection['index_members'].get(qid, [])})))
        if kind == 'company':
            measure(n, caps.get(qid), 'USD market capitalisation (Wikidata)')
        elif kind == 'state':
            measure(n, gdps.get(qid), 'USD GDP (Wikidata)', 'gdp')
        elif kind == 'capital_pool' and qid in pools:
            row = pools[qid]
            code = UNITS.get(row.get('unit', 'Q4917'))
            label = 'total assets' if row.get('prop') == 'P2403' else 'AUM'
            measure(n, row, f'{code} {label} (Wikidata)' if code else '')
        if qid in employees:
            row = employees[qid]
            n.update(mass_people=row['v'], mass_people_date=row.get('date', '')[:10] or 'UNDATED',
                     mass_people_source=entity_url(qid))
        nodes[qid] = n

    curated = curated_pools(nodes, groups)
    people = list(bindings('person_*'))
    worth = latest(people)
    desc = {r['x']:public_description(r['desc']) for r in people if 'desc' in r}
    current = [r for r in bindings('people_*') if 'end' not in r and r['x'] in groups]
    humans = {r['p'] for r in current if r.get('ptype') == 'Q5'}
    edges = {}
    for row in current:
        qid, anchor = row['p'], row['x']
        if not re.fullmatch(r'Q\d+', qid):
            continue
        if qid not in nodes:
            person = qid in humans
            if person and re.fullmatch(r'Q\d+', row['pLabel']):
                continue
            n = new_node(qid, row['pLabel'], 'person' if person else 'company',
                         nodes[anchor]['country'] if person else 'XX')
            if person:
                n.update(notes=desc.get(qid, ''), identity_basis='Wikidata QID')
                measure(n, worth.get(qid), 'USD net worth (Wikidata)')
            nodes[qid] = n
        typ, role = ROLES[row['rel']]
        start = row.get('start', '')[:10]
        edges[qid, anchor, role, start] = dict(src='wd-'+qid, dst='wd-'+anchor,
            src_name=nodes[qid]['name'], dst_name=nodes[anchor]['name'], edge_type=typ, role=role,
            start_date=start, as_of=AS_OF, source_url=entity_url(anchor), confidence='medium')
    verified(nodes, curated)
    excluded = apply_checks(nodes, edges, groups)
    guard = len(nodes) > 4000
    dropped = 0
    if guard:
        rates = load_fx()['usd_per_unit']
        companies = [q for q,n in nodes.items() if n['entity_type'] == 'company']
        top = set(sorted(companies, key=lambda q: -(usd_value(nodes[q], rates) or 0))[:300])
        for key in list(edges):
            _, anchor, role, _ = key
            if role == 'Director' and nodes[anchor]['entity_type'] == 'company' and anchor not in top:
                del edges[key]
                dropped += 1
    keep = groups.keys() | {key[0] for key in edges}
    nodes = {qid:n for qid,n in nodes.items() if qid in keep}
    for idx, edge in enumerate(edges.values(), 1):
        edge['edge_id'] = f'wd-e{idx:05}'
    SEED.mkdir(parents=True, exist_ok=True)
    write_csv(SEED/'nodes.csv', header(NZ/'nodes.csv') + NODE_EXTRA, nodes.values())
    write_csv(SEED/'edges.csv', header(NZ/'edges.csv'), edges.values())
    stats = dict(nodes=len(nodes), edges=len(edges), anchors=len(groups), excluded=excluded,
                 nodes_by_type=Counter(n['entity_type'] for n in nodes.values()),
                 edges_by_type=Counter(e['edge_type'] for e in edges.values()),
                 measured_anchors=sum(nodes[q]['mass_status']=='MEASURED' for q in groups),
                 persons_with_net_worth=sum(n['entity_type']=='person' and n['mass_status']=='MEASURED' for n in nodes.values()),
                 size_guard_applied=guard, board_edges_dropped=dropped)
    write_json(SEED/'stats.json', stats)
    print(stats)


if __name__ == '__main__':
    build()
