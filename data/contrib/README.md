# Contribute a public relationship or entity

Create `data/contrib/<country-or-topic>/`. Copy the relevant header-only CSV from `_template/`. A folder may contain nodes, edges, or both. The build skips folders beginning with an underscore.

| File | Required columns |
|---|---|
| `nodes.csv` | `entity_id,country,entity_type,name,direction,mass_value,mass_unit,mass_date,mass_status,source_url,confidence` |
| `edges.csv` | `src,dst,edge_type,role,as_of,source_url,confidence` |

Use UTF-8, a header row, standard CSV quoting and at most 2,000 characters per field. The world export retains extra columns. Keep comments outside the CSV files. Every fact needs a public source. Include only public roles and omit contact details, addresses, birth dates and family information.

Use `wd-Q<digits>` when an entity has a Wikidata ID. Use the existing ID in an edge to attach it to the merged graph. Define the node once across all input folders. Otherwise use a stable registry or local ID with a lowercase two- to four-letter namespace, such as `nz-org-example`, or `p-<slug>` for a person. After the hyphen, use ASCII letters, digits, dots, underscores and hyphens. Endpoints can refer to nodes in another folder.

Supply an ISO alpha-2 country or `XX` for unknown. Use the documented types and sector keys. Give a measured mass a finite numeric value, its native currency at the start of the unit, a measurement date and an HTTP(S) source. Add `mass_source` when the measurement has a different source from the entity. Use `UNMEASURED` for missing amounts. The world build derives role-based mass for people without measured wealth. Use a year, a full ISO date, or `UNDATED`. Optional start and end qualifiers can be empty. Confidence is `high`, `medium` or `low`. [World model schema](../../docs/WORLD-MODEL-SCHEMA.md)

This illustrative node row shows the column order. Replace the example name, ID and URL with evidence before contributing.

```csv
nz-org-example,NZ,company,Example Organisation,industrial,,,,UNMEASURED,https://example.org/public-report,medium
```

Run both commands from the repo root. The validator checks all folders together, so an edge-only contribution can reference an existing entity.

```sh
python scripts/validate.py
python scripts/build_world.py
```
