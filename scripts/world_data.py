"""File formats and snapshot conventions shared by the offline builds."""
import csv
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NZ = ROOT / 'data/nz'
SEED = ROOT / 'data/seed/global'
WORLD = ROOT / 'data/world'
AS_OF = '2026-12-02'
REFERENCE_DATE = '2026-12-01'
FRESH_FROM = '2025-06-01'
NODE_REQUIRED = 'entity_id country entity_type name direction mass_value mass_unit mass_date mass_status source_url confidence'.split()
EDGE_REQUIRED = 'src dst edge_type role as_of source_url confidence'.split()
NODE_EXTRA = 'wikidata_qid lei mass_people mass_people_date mass_people_source anchor_group'.split()
ISO_CURRENCIES = set("""
AED AFN ALL AMD ANG AOA ARS AUD AWG AZN BAM BBD BDT BGN BHD BIF BMD BND BOB BOV BRL BSD BTN BWP
BYN BZD CAD CDF CHE CHF CHW CLF CLP CNY COP COU CRC CUC CUP CVE CZK DJF DKK DOP DZD EGP ERN ETB
EUR FJD FKP GBP GEL GHS GIP GMD GNF GTQ GYD HKD HNL HRK HTG HUF IDR ILS INR IQD IRR ISK JMD JOD
JPY KES KGS KHR KMF KPW KRW KWD KYD KZT LAK LBP LKR LRD LSL LYD MAD MDL MGA MKD MMK MNT MOP MRU
MUR MVR MWK MXN MXV MYR MZN NAD NGN NIO NOK NPR NZD OMR PAB PEN PGK PHP PKR PLN PYG QAR RON RSD
RUB RWF SAR SBD SCR SDG SEK SGD SHP SLE SLL SOS SRD SSP STN SVC SYP SZL THB TJS TMT TND TOP TRY
TTD TWD TZS UAH UGX USD USN UYI UYU UYW UZS VED VES VND VUV WST XAF XAG XAU XBA XBB XBC XBD XCD
XDR XOF XPD XPF XPT XSU XTS XUA XXX YER ZAR ZMW ZWL
""".split())
TYPES = set('company capital_pool person government_body holding_structure network state gap'.split())


def input_folders():
    contrib = ROOT / 'data/contrib'
    return [NZ, SEED, *sorted(p for p in contrib.iterdir() if p.is_dir() and not p.name.startswith('_'))]


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def load_fx():
    fx = read_json(ROOT / 'scripts/fx.json')
    extra = read_json(ROOT / 'scripts/fx_extra.json')
    for code, entry in extra.items():
        fx['usd_per_unit'].setdefault(code, entry['usd_per_unit'])
    fx['supplemental'] = extra
    return fx


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + '\n', encoding='utf-8')


def header(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return next(csv.reader(f))


def write_csv(path, fields, rows):
    with path.open('w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fields)
        writer.writeheader()
        writer.writerows(rows)


def stale(date):
    return not FRESH_FROM <= (date + '-01-01' if len(date) == 4 else date) <= REFERENCE_DATE


def currency(unit):
    return next((code for code in re.findall(r'\b[A-Z]{3}\b', unit) if code in ISO_CURRENCIES), '')


def usd_value(node, rates):
    rate = rates.get(currency(node.get('mass_unit', '')))
    if node.get('mass_status') == 'MEASURED' and rate is not None:
        return float(node['mass_value']) * rate


def mass_score(usd):
    return max(0.5, math.log10(usd) - 6) if usd and usd > 0 else 0.5
