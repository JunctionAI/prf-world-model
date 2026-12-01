"""Validate node and edge CSVs together, including cross-folder references."""
import csv
import math
import re
import sys
from collections import Counter
from datetime import date, datetime
from pathlib import Path
from urllib.parse import unquote

from world_data import FRESH_FROM, NZ, TYPES, NODE_REQUIRED, EDGE_REQUIRED, input_folders, stale

ISO = set("""
AD AE AF AG AI AL AM AO AQ AR AS AT AU AW AX AZ BA BB BD BE BF BG BH BI BJ BL BM BN BO BQ BR BS BT BV BW BY BZ
CA CC CD CF CG CH CI CK CL CM CN CO CR CU CV CW CX CY CZ DE DJ DK DM DO DZ EC EE EG EH ER ES ET FI FJ FK FM FO FR
GA GB GD GE GF GG GH GI GL GM GN GP GQ GR GS GT GU GW GY HK HM HN HR HT HU ID IE IL IM IN IO IQ IR IS IT JE JM
JO JP KE KG KH KI KM KN KP KR KW KY KZ LA LB LC LI LK LR LS LT LU LV LY MA MC MD ME MF MG MH MK ML MM MN MO MP
MQ MR MS MT MU MV MW MX MY MZ NA NC NE NF NG NI NL NO NP NR NU NZ OM PA PE PF PG PH PK PL PM PN PR PS PT PW PY
QA RE RO RS RU RW SA SB SC SD SE SG SH SI SJ SK SL SM SN SO SR SS ST SV SX SY SZ TC TD TF TG TH TJ TK TL TM TN
TO TR TT TV TW TZ UA UG UM US UY UZ VA VC VE VG VI VN VU WF WS YE YT ZA ZM ZW XX
""".split())
ID = re.compile(r'(?:wd-Q[0-9]+|(?:p|(?!wd-)[a-z]{2,4})-[A-Za-z0-9._-]+)')
EMAIL = re.compile(r'[\w.+%-]+@[\w.-]+\.[A-Za-z]{2,}')
PHONE = re.compile(r'(?<![\w.])(?:\+\d{1,3}[ .-]?)?(?:\(\d{2,4}\)[ .-]?|\d{2,4}[ .-])\d{3,4}[ .-]\d{3,4}(?![\w.])|(?<![\w.])\+?\d{7,15}(?![\w.])')
NUMBERS = set('mass_value mass_usd mass_norm mass_people bridged_mass_nzd board_seats orgs_touched directions_touched betweenness value'.split())


def contact(field, value):
    if EMAIL.search(unquote(value)):
        return True
    # Quantities, registry identifiers and URL record numbers can look like unformatted phones.
    if field in NUMBERS and re.fullmatch(r'-?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?', value):
        return False
    if field == 'lei' and re.fullmatch(r'[A-Z0-9]{20}', value):
        return False
    if re.match(r'https?://', value):
        # Dated press-release paths can include a same-day sequence number.
        value = re.sub(r'/(\d{4})/(\d{2})/\1\2\d{2}-\d{1,3}/', '/', unquote(value))
        value = re.sub(r'(?<=/)\d+(?=[/?.#]|$)', '', value)
        value = re.sub(r'([?&](?:ts|timestamp)=)\d{10,13}\b', r'\1', value)
    return bool(PHONE.search(value) or re.search(r'(?<![\w.-])\d{3}[- ]\d{4}(?![\w.-])|(?<!\w)\+\d{1,3}(?:[ .()-]+\d{1,5}){2,6}\b', value))


def nz_legacy(row):
    """Translate the frozen NZ v0.1 fields without changing the source CSVs."""
    if row.get('entity_type') == 'gap' and row.get('confidence') == 'analysis':
        row['confidence'] = 'low'
    for k in ('start_date', 'end_date'):
        if re.fullmatch(r'\d{1,2} [A-Z][a-z]{2} \d{4}', row.get(k, '')):
            try:
                row[k] = datetime.strptime(row[k], '%d %b %Y').date().isoformat()
            except ValueError:
                pass  # Report the invalid date in the common validator.
    if 'as_of' in row:
        if re.fullmatch(r'\d{4}-(?:0[1-9]|1[0-2])', row['as_of']):
            row['source_as_of'] = row['as_of']
            row['as_of'] = row['as_of'][:4]
        elif not row['as_of']:
            row['as_of'] = 'UNDATED'


def valid_date(value):
    if value == 'UNDATED':
        return True
    if re.fullmatch(r'\d{4}', value):
        return int(value) > 0
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', value):
        return False
    try:
        date.fromisoformat(value)
        return True
    except ValueError:
        return False


def check_row(row, is_node):
    for k, v in row.items():
        if len(v) > 2000:
            yield f'{k} exceeds 2,000 characters'
        if contact(k, v):
            yield f'possible contact detail in {k}'
        if k in ('as_of', 'mass_date', 'mass_people_date', 'start_date', 'end_date') and v and not valid_date(v):
            yield f'invalid {k}'
    if row['confidence'] not in ('high', 'medium', 'low'):
        yield 'invalid confidence'
    exempt = is_node and (row['entity_type'] == 'gap' or row['mass_status'] == 'DERIVED')
    if not exempt and not re.match('https?://', row['source_url']):
        yield 'source_url must start with http(s)://'
    if not is_node:
        if not row['as_of'] or not row['edge_type']:
            yield 'as_of and edge_type must be populated'
        return
    if not ID.fullmatch(row['entity_id']):
        yield 'invalid entity_id'
    if row['country'] not in ISO:
        yield 'invalid ISO country'
    if row['entity_type'] not in TYPES:
        yield 'invalid entity_type'
    if not row['name'].strip():
        yield 'missing name'
    if row['mass_status'] not in ('MEASURED','UNMEASURED','DERIVED','GAP'):
        yield 'invalid mass_status'
    if row['mass_status'] == 'MEASURED':
        try:
            if not math.isfinite(float(row['mass_value'])):
                raise ValueError
        except ValueError:
            yield 'MEASURED mass requires a finite numeric mass_value'
        if not re.match('https?://', row.get('mass_source') or row['source_url']):
            yield 'MEASURED mass requires a source'
        if not row['mass_date']:
            yield 'use UNDATED for a measurement with unknown date'


def load_checked(folders):
    nodes, edges, origins = {}, [], {}
    edge_locations = []
    errors = []
    warnings = Counter()
    for folder in folders:
        folder = Path(folder)
        if folder.name.startswith('_'):
            continue
        if not folder.is_dir():
            errors.append(f'{folder}:1: folder does not exist')
            continue
        for filename, required in [('nodes.csv',NODE_REQUIRED), ('edges.csv',EDGE_REQUIRED)]:
            path = folder / filename
            if not path.exists():
                continue
            line = 1
            try:
                with path.open(encoding='utf-8-sig', newline='') as f:
                    reader = csv.DictReader(f, strict=True)
                    fields = reader.fieldnames or []
                    missing = set(required) - set(fields)
                    if missing or len(set(fields)) != len(fields):
                        errors.append(f'{path}:1: missing {sorted(missing)} or duplicate column names')
                        continue
                    for row in reader:
                        loc = f'{path}:{reader.line_num}'
                        line = reader.line_num
                        if None in row or None in row.values():
                            errors.append(f'{loc}: wrong field count')
                            continue
                        if folder.resolve() == NZ:
                            nz_legacy(row)
                        is_node = filename == 'nodes.csv'
                        errors.extend(f'{loc}: {msg}' for msg in check_row(row, is_node))
                        if is_node:
                            ident = row['entity_id']
                            if ident in nodes:
                                errors.append(f'{loc}: duplicate {ident}, first seen at {origins[ident][1]}')
                            nodes[ident] = row
                            origins[ident] = (folder.resolve(), loc)
                            if row['mass_status'] == 'UNMEASURED':
                                warnings['UNMEASURED'] += 1
                            elif row['mass_status'] == 'MEASURED' and stale(row['mass_date']):
                                warnings['stale measurements'] += 1
                        else:
                            if row['as_of'] == 'UNDATED' or row['as_of'] < FRESH_FROM:
                                warnings['stale or undated relationships'] += 1
                            edges.append(row)
                            edge_locations.append(loc)
            except (OSError, UnicodeError, csv.Error) as error:
                errors.append(f'{path}:{line}: {error}')
    for edge, loc in zip(edges, edge_locations):
        for k in ('src','dst'):
            if edge[k] not in nodes:
                errors.append(f"{loc}: unknown {k} {edge[k]}")
    for msg in errors:
        print(msg, file=sys.stderr)
    for label, count in warnings.items():
        print(f'Warning: {count} {label}')
    print(f'{len(errors)} validation errors ({len(nodes)} nodes, {len(edges)} edges)')
    if errors:
        raise SystemExit(1)
    return nodes, edges, origins


if __name__ == '__main__':
    load_checked(sys.argv[1:] or input_folders())
