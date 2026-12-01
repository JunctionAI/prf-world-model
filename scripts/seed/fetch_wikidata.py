"""Fetch the global seed from Wikidata (CC0). Writes raw JSON to raw/global/wikidata/.
Run: python scripts/seed/fetch_wikidata.py   (no key needed; be polite, it sleeps between queries)"""
import json, os, time, urllib.request, urllib.parse
BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(BASE, 'raw', 'global', 'wikidata'); os.makedirs(OUT, exist_ok=True)
UA = 'PRF-World-Model/0.1 (open-source research; https://github.com/)'
EP = 'https://query.wikidata.org/sparql'

def sparql(q, name, retries=3):
    p = os.path.join(OUT, name + '.json')
    if os.path.exists(p): return json.load(open(p))
    for i in range(retries):
        try:
            req = urllib.request.Request(EP + '?' + urllib.parse.urlencode({'query': q, 'format': 'json'}), headers={'User-Agent': UA, 'Accept': 'application/sparql-results+json'})
            d = json.load(urllib.request.urlopen(req, timeout=120))['results']['bindings']
            json.dump(d, open(os.path.join(OUT, name + '.json'), 'w'))
            print(name, len(d)); time.sleep(2); return d
        except Exception as e:
            print('retry', name, e); time.sleep(10 * (i + 1))
    raise SystemExit('failed ' + name)

LBL = 'SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }'
# Monetary statements in US dollars only (wd:Q4917), with their point-in-time.
def money(prop, minv, cls_filter, extra=''):
    # Lean query: values only. Labels, country, LEI and industry come from details() in batches.
    return f'''SELECT ?x ?v ?date WHERE {{
  ?x p:{prop} ?st . ?st psv:{prop} ?vn . ?vn wikibase:quantityAmount ?v ; wikibase:quantityUnit wd:Q4917 .
  FILTER(?v >= {minv}) OPTIONAL {{ ?st pq:P585 ?date }} {cls_filter} {extra} }}'''

def details(qids, name):
    out = []
    for i in range(0, len(qids), 150):
        vals = ' '.join('wd:' + q for q in qids[i:i+150])
        out += sparql(f'''SELECT ?x ?xLabel ?country ?countryLabel ?lei ?ind ?indLabel ?inst ?instLabel ?article WHERE {{ VALUES ?x {{ {vals} }}
          OPTIONAL {{ ?x wdt:P17 ?country }} OPTIONAL {{ ?x wdt:P1278 ?lei }} OPTIONAL {{ ?x wdt:P452 ?ind }} OPTIONAL {{ ?x wdt:P31 ?inst }}
          OPTIONAL {{ ?article schema:about ?x ; schema:isPartOf <https://en.wikipedia.org/> }}
          {LBL} }}''', f'{name}_{i//150}')
    return out

def people(qids, name):
    out = []
    for i in range(0, len(qids), 100):
        vals = ' '.join('wd:' + q for q in qids[i:i+100])
        out += sparql(f'''SELECT ?x ?rel ?p ?pLabel ?ptype ?start ?end WHERE {{ VALUES ?x {{ {vals} }}
          VALUES (?prop ?rel) {{ (p:P169 "ceo") (p:P488 "chair") (p:P3320 "board_member") (p:P127 "owned_by") (p:P749 "parent_org") (p:P1037 "director_manager") (p:P35 "head_of_state") (p:P6 "head_of_government") }}
          ?x ?prop ?st . ?st ?ps ?p . ?pp wikibase:claim ?prop ; wikibase:statementProperty ?ps .
          FILTER(isIRI(?p)) OPTIONAL {{ ?st pq:P580 ?start }} OPTIONAL {{ ?st pq:P582 ?end }}
          OPTIONAL {{ ?p wdt:P31 ?ptype }}
          {LBL} }}''', f'{name}_{i//100}')
    return out

NOT_EXCH = 'FILTER NOT EXISTS { ?x wdt:P31 wd:Q11691 } FILTER NOT EXISTS { ?x wdt:P31 wd:Q13479982 } FILTER NOT EXISTS { ?x wdt:P31 wd:Q6256 }'
if __name__ == '__main__':
    sparql(money('P2226', 2e10, NOT_EXCH), 'companies_mcap')
    # Revenue scan times out on the public endpoint (too many statements). Use a dump or QLever later.
    # sparql(money('P2139', 5e10, '?st pq:P585 ?d2 . FILTER(?d2 >= "2022-01-01T00:00:00Z"^^xsd:dateTime)'), 'companies_revenue')
    sparql(money('P4103', 1e10, '?x wdt:P31/wdt:P279* wd:Q1061648 .'), 'swf_aum')
    sparql(money('P2403', 1e10, '?x wdt:P31/wdt:P279* wd:Q1061648 .'), 'swf_assets')
    sparql(money('P4103', 3e10, '?x wdt:P31/wdt:P279* wd:Q182103 .'), 'pension_aum')
    sparql(money('P2403', 3e10, '?x wdt:P31/wdt:P279* wd:Q182103 .'), 'pension_assets')
    sparql(money('P4103', 2e11, '?x wdt:P31 ?anyclass .'), 'any_aum')
    sparql(f'''SELECT ?c ?cLabel ?gdp ?date ?pop ?hos ?hosLabel ?hog ?hogLabel ?cb ?cbLabel ?iso WHERE {{
      {{ ?c wdt:P463 wd:Q19771 }} UNION {{ VALUES ?c {{ wd:Q458 }} }}
      OPTIONAL {{ ?c p:P2131 ?g . ?g psv:P2131 ?gn . ?gn wikibase:quantityAmount ?gdp ; wikibase:quantityUnit wd:Q4917 . OPTIONAL {{ ?g pq:P585 ?date }} }}
      OPTIONAL {{ ?c wdt:P1082 ?pop }} OPTIONAL {{ ?c wdt:P35 ?hos }} OPTIONAL {{ ?c wdt:P6 ?hog }} OPTIONAL {{ ?c wdt:P1304 ?cb }} OPTIONAL {{ ?c wdt:P297 ?iso }}
      {LBL} }}''', 'g20')

def anyunit(cls, name):
    return sparql(f'''SELECT ?x ?prop ?v ?unit ?date WHERE {{ ?x wdt:P31/wdt:P279* wd:{cls} .
      VALUES ?p {{ p:P4103 p:P2403 }} ?x ?p ?st . BIND(STR(?p) AS ?prop)
      ?st ?psv ?vn . ?vn wikibase:quantityAmount ?v ; wikibase:quantityUnit ?unit . FILTER(STRSTARTS(STR(?psv), "http://www.wikidata.org/prop/statement/value/"))
      OPTIONAL {{ ?st pq:P585 ?date }} }}''', name)

def members(cls, name):
    return sparql(f'''SELECT DISTINCT ?x WHERE {{ ?x wdt:P31/wdt:P279* wd:{cls} . ?x wdt:P17 ?c . ?article schema:about ?x ; schema:isPartOf <https://en.wikipedia.org/> . }}''', name)

if __name__ == '__main__':
    anyunit('Q1061648', 'swf_anyunit'); anyunit('Q182103', 'pension_anyunit')
    members('Q1061648', 'swf_members'); members('Q182103', 'pension_members')

INDICES = {'Q242345': 'S&P 500', 'Q466496': 'FTSE 100', 'Q155718': 'DAX', 'Q648828': 'CAC 40', 'Q981010': 'EURO STOXX 50',
           'Q507338': 'Nikkei 225', 'Q424846': 'Hang Seng', 'Q1853402': 'NIFTY 50', 'Q2204387': 'S&P/ASX 50', 'Q2276942': 'SSE 50',
           'Q12620592': 'KOSPI 200', 'Q666714': 'SMI'}
def index_members():
    vals = ' '.join('wd:' + k for k in INDICES)
    # P361 = part of. Current members only (no end time qualifier).
    return sparql(f'''SELECT DISTINCT ?x ?idx WHERE {{ VALUES ?idx {{ {vals} }} ?x p:P361 ?st . ?st ps:P361 ?idx . FILTER NOT EXISTS {{ ?st pq:P582 ?e }} }}''', 'index_members')

def employees(qids, name):
    out = []
    for i in range(0, len(qids), 200):
        vals = ' '.join('wd:' + q for q in qids[i:i+200])
        out += sparql(f'''SELECT ?x ?v ?date WHERE {{ VALUES ?x {{ {vals} }} ?x p:P1128 ?st . ?st ps:P1128 ?v . OPTIONAL {{ ?st pq:P585 ?date }} }}''', f'{name}_{i//200}')
    return out

def networth(qids, name):
    out = []
    for i in range(0, len(qids), 200):
        vals = ' '.join('wd:' + q for q in qids[i:i+200])
        out += sparql(f'''SELECT ?x ?v ?date ?xLabel ?desc WHERE {{ VALUES ?x {{ {vals} }} OPTIONAL {{ ?x p:P2218 ?st . ?st psv:P2218 ?vn . ?vn wikibase:quantityAmount ?v ; wikibase:quantityUnit wd:Q4917 . OPTIONAL {{ ?st pq:P585 ?date }} }}
          OPTIONAL {{ ?x schema:description ?desc FILTER(LANG(?desc)="en") }} {LBL} }}''', f'{name}_{i//200}')
    return out

if __name__ == '__main__':
    d = index_members(); import collections; print(collections.Counter(INDICES[b['idx']['value'].split('/')[-1]] for b in d))
