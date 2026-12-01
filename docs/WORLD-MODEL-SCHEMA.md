# PRF world model schema, v0.2 (2 Dec 2026)

This schema is for the networks that cut through the physical layer: capital, company layers, ownership structures, and the people who govern them, along with their publicly reported partners. One schema works for every country. The NZ slice (`data/nz/nodes.csv`, `data/nz/edges.csv`, `data/nz/predicted-edges.csv`) follows it, and so do the global seed (`data/seed/global/`), contributed folders (`data/contrib/`) and the merged world build (`data/world/`).

New in v0.2: the `state` entity type, `wd-<QID>` IDs for entities taken from Wikidata, six optional node columns, and the `same_as`, `owns` and `leads` edge types.

## Principles

1. **Public data only.** Every entity and edge carries a `source_url` and a date. If something isn't sourced, it isn't in the map.
2. **Nothing is invented.** Unknown values are `UNMEASURED`. Computed values are `DERIVED`, and the formula is stated in `mass_unit`.
3. **Facts and predictions are kept apart.** Predictions go only in `predicted-edges.csv`, and every row is labelled as a prediction.
4. **No contact details.** A person appears only through their public roles.
5. **IDs are stable and namespaced by country**, so other countries can be merged in later without collisions.

## Entity types (`nodes.csv`)

| entity_type | Meaning | Typical mass measure |
|---|---|---|
| `person` | A natural person in a public role | DERIVED from their roles (see below) |
| `company` | An operating company, listed or private | Market cap, or revenue |
| `holding_structure` | A trust, holding company, council-controlled investment arm or consumer trust that exists to hold stakes (e.g. Entrust, Quayside) | Value of its investments |
| `capital_pool` | A fund, sovereign fund, KiwiSaver or pension scheme, or VC or angel fund | AUM or FUM |
| `state` | A sovereign state, or the EU | GDP in USD |
| `state` | A state or the European Union in the global anchor selection | USD GDP |
| `government_body` | The Crown or a Ministry, a council, a regulator, or a Crown entity that is not itself a capital pool | Budget or balance sheet (UNMEASURED in v1) |
| `network` | An industry body, chamber, association or professional institute | Members, or UNMEASURED |
| `gap` | An analysis node for a structural hole (not a real-world entity) | none |

Columns:

| Column | Notes |
|---|---|
| `entity_id` | `p-<name-slug>` for people. `nz-nzx-<code>` for NZX companies. `nz-org-<slug>` for other organisations. For other countries, use `au-asx-<code>`, `uk-ch-<company-number>`, `us-sec-<cik>` and so on. Global Wikidata IDs use `wd-Q<digits>`. Reuse an existing ID across edge files. Entities taken from Wikidata use `wd-<QID>` (e.g. `wd-Q312`), whatever their country. |
| `country` | ISO 3166 alpha-2 code |
| `entity_type` | See above |
| `name` | The public name |
| `direction`, `direction_label`, `direction_basis` | The direction key, its label, and how it was assigned |
| `mass_value`, `mass_unit`, `mass_date`, `mass_status`, `mass_source` | Status is one of MEASURED, UNMEASURED, DERIVED or GAP. Keep the native currency and state it in `mass_unit`. |
| `mass_norm` | NZ uses log10(NZ$ value) − 6. The world uses log10(USD value) − 6, with a floor of 0.5. A person with published wealth uses the currency-based score. Other people use their derived role sum. |
| `board_seats`, `orgs_touched`, `bridged_mass_nzd`, `directions_touched`, `betweenness` | Graph metrics, recomputed on every build |
| `listing` | e.g. `NZX:FPH`, or "Crown portfolio (Treasury)" |
| `identity_basis` | People only: "single source page", or "name match across N source pages". When a registry person ID is used, it goes here. |
| `source_url`, `confidence` (high / medium / low), `notes` | Provenance |

Optional columns (added in v0.2; leave them blank when they don't apply):

| Column | Notes |
|---|---|
| `wikidata_qid` | The Wikidata QID (e.g. `Q312`). Fill it in for any entity that has one, not only `wd-` entities, so records can be matched across folders. |
| `lei` | The Legal Entity Identifier (GLEIF), for organisations that have one |
| `mass_people` | A second mass measure: the number of employees |
| `mass_people_date` | The date of the employee count, or `UNDATED` |
| `mass_people_source` | The source URL for the employee count |
| `anchor_group` | Which selection list or lists put the entity in the seed (e.g. states, sovereign funds, index members). Separate several with a pipe. |

**Person mass (DERIVED)** = Σ over roles of `role_weight × org_mass_score`.
- Role weights: chair or head of state/government 3, deputy chair 2, CEO or founder 2.5, director or member 1.5, other executive 1, listed staff 0.5.
- An unmeasured organisation scores 0.5.

**Directions (keys unchanged since v0.1):** `ai_tech`, `capital`, `energy_infra`, `primary`, `government`, `health`, `property`, `consumer`, `transport`, `industrial`, `network`. To add a direction, add a key; don't overload an existing one.

## Edge types (`edges.csv`)

| edge_type | From → to | value / value_unit |
|---|---|---|
| `owns` | owner or parent → organisation | Wikidata ownership or parent relationship |
| `leads` | person → state | Head of state or head of government |
| `same_as` | NZ node → global node | Low-confidence match by country and normalised name. Both IDs remain available. |
| `directs` | person → organisation (board seat) | Role text. `appointing_body` holds the Crown or another appointer where known. Includes start and end dates. |
| `executive_of` | person → organisation (CEO, MD, partner, founder) | |
| `employed_by` | person → organisation (staff role, as listed by a public body) | Weak tie |
| `appointed_by` | person → appointing body (e.g. a Quayside appointee to the POT board) | |
| `appoints_board` | body → organisation (e.g. the Crown appoints the board of an entity) | |
| `owns_pct` | owner → owned | Percentage, or a stated note when no percentage is public |
| `owns` | owner or parent organisation → owned | Ownership where the source gives no percentage. Use `owns_pct` when a percentage is public. |
| `leads` | person → state (head of state, head of government) | Role text |
| `invests_in` | capital pool → fund or company | Amount, if public |
| `capital_flow` | source → destination | Amount and currency, with the date of the flow |
| `partners_with` | organisation ↔ organisation (e.g. external manager, LP oversight) | |
| `member_of` | organisation → network | |
| `same_as` | entity ↔ entity | Two IDs for the same real-world entity (e.g. a registry-ID record and its `wd-<QID>` record). It states a merge with a source, so it isn't assumed from a name match. |
| `family_reported` | person ↔ person | **Only** when a public source reports the relationship (spouse, partner, parent, child). None in v1. |

Every edge row carries `edge_id`, `src`, `dst`, `src_name`, `dst_name`, `role`, `value`, `value_unit`, `start_date`, `end_date`, `as_of`, `appointing_body`, `source_url` and `confidence`.

## Predicted edges (`predicted-edges.csv`)

The columns are `rank`, `source_id`, `target_id`, `predicted_edge_type`, `score`, the component scores (`adamic_adar`, `direction_alignment`), `shared_intermediaries`, `reasoning` (always starts "PREDICTION, not a fact"), `method` and `as_of`. Once a prediction comes true in a later refresh, it moves to `edges.csv` with its own source. It stays in a predictions log so the hit rate can be measured.

## Extending to other countries

- Use the same files with a different `country` and ID namespace. Cross-border ties (e.g. an NZ director on an ASX board) are ordinary edges between namespaces.
- Map each country's registers onto the same edge types. In every country, register IDs replace name matching as soon as they are available.
  - Board seats → `directs`: Companies Office (NZ), ASIC (AU), Companies House officers (UK), SEC DEF 14A (US).
  - Shareholdings → `owns_pct`: substantial holder notices, Companies House PSC (persons with significant control), SEC 13D/G.
  - Public appointments → `appointed_by` and `appoints_board`.
- Currencies stay native in `mass_value`. The normalised score uses a dated FX table (`scripts/fx.json`) that states its own source.

The global seed adds `wikidata_qid`, `lei`, `anchor_group` and a separate employee-count channel in `mass_people`, `mass_people_date` and `mass_people_source`. The world export adds `mass_usd` where an FX rate exists. Sourced observations and predictions use separate edge files.
