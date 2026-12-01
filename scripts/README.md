# Rebuild the public maps

Run from the repo root with Python 3 and NetworkX available to the NZ build. The global seed, validator and world build use the standard library. All four commands use cached inputs. Leave `PRF_LOCAL_DIR` unset for the public build.

```sh
PRF_PRESERVE_NZ_CSV=1 python scripts/build.py
python scripts/seed/build_seed.py
python scripts/validate.py
python scripts/build_world.py
```

| Script | Inputs | Outputs |
|---|---|---|
| `build.py` | `raw/nz/`, `curated.py`, `roles.py`, `template.html` | NZ snapshot CSVs, `data/nz/stats.json`, `viz.json` and `viz/NZ-SOCIETY-MAP-3D.html`. The environment setting above preserves the published CSVs and uses their prediction ordering for the view. |
| `seed/build_seed.py` | Cached Wikidata bindings, `raw/global/selection.json`, NZ headers, `capital-pools-curated.csv`, `checks.csv`, optional `data/seed/global/verified-mass.csv` | Global seed nodes, edges and counts in `data/seed/global/`. |
| `validate.py [folder ...]` | NZ, global seed and contribution folders by default | File and line diagnostics, warning totals and an exit status of 0 or 1. |
| `build_world.py` | Validated input folders, NZ predictions, `fx.json`, `fx_extra.json` and `world_template.html` | `data/world/{nodes.csv,edges.csv,predicted-edges.csv,stats.json}` and `viz/WORLD-MAP-3D.html`. |
| `world_data.py`, `roles.py`, `curated.py` | Shared schema, scoring conventions and curated NZ facts | Imported by the builders. |
| `tables.py` | NZ nodes and stats | `data/nz/tables.md`. Optional. |
| `shot.py URL OUTPUT` | NZ map in a browser with Playwright | Screenshot at the specified path. Optional. |
| `seed/fetch_wikidata.py` | Wikidata SPARQL endpoint | Raw discovery bindings. Networked acquisition, outside the offline build. |
| `seed/select_orgs.py` | Discovery bindings and Wikidata detail queries | Anchor selection and cached detail, role, employee and person batches. Networked acquisition, outside the offline build. |

The snapshot uses 2 December 2026 for relationship observations and 1 December 2026 as the measurement freshness reference. A dated measurement from 1 June 2025 through 1 December 2026 is current. The validator reports older and undated measurements as stale. A verified measurement supplies its own confidence.

The seed keeps all selected anchor groups on one stable ID. States and central banks take precedence, then capital pools, then companies. A multi-country organisation uses its first cached country label. A person takes the country of their first qualifying anchor. An owner without its own country evidence has country `XX`. Wikidata relationship statements with an end qualifier are excluded. A missing end qualifier alone cannot confirm that an appointment still holds.

Curated capital pools use the supplied entity ID, pool kind, country, measurement and source. Matching rows override earlier measurements and retain up to 300 characters of curated notes. Checks remove excluded entities and incident edges. Non-anchor entities with no surviving role or ownership edge drop out of the seed. Stale or disputed rows retain the check notes and receive low confidence. An explicit finding of a wrong figure or unit error moves the rejected measurement into notes.

Supplemental FX rates come from paired amounts in cached sources. The AED estimate uses Mubadala’s rounded FY2025 reporting figures of USD 385 billion and AED 1,414 billion. World stats record its date and derivation separately from the ECB table, and list affected entity IDs and counts by currency for missing rates.

The world build converts native amounts using the dated USD-per-unit table. A missing FX rate leaves the native measurement intact and the USD value and score blank. Role calculations use 0.5 for an organisation without a usable USD score. Rankings use the comparable display score, with USD value breaking ties at the score floor. Derived role scores have no dollar value. People who appear solely as owners have zero role-based mass unless they have a sourced wealth measurement.

The NZ reader converts written Treasury dates to ISO and retains a month-precision source date in `source_as_of` alongside the year. A blank NZ observation date becomes `UNDATED`. The six legacy gap rows use low confidence in the merged output. These conversions apply only to the existing NZ slice. The world build checks contributions with the standard schema.

Open the world HTML to explore. The 3D renderer uses the NZ map’s pinned CDN libraries. A canvas view supports filtering, node inspection and public-path searches when those libraries are unavailable. Paths use observed edges, including explicitly labelled low-confidence name matches. Predictions remain a separate layer.
