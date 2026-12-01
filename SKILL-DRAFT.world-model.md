---
name: prf-world-model-slice
description: Build or extend a slice of the PRF world model (a country, a sector or a source) from public data, then read the field. Use when asked to map who holds mass in a place or sector, where it points, how the players connect, or how to reach someone through sourced public ties.
status: draft
---

# Build or extend a PRF world model slice

## Purpose

Produce a sourced graph of one slice of society, in the repo's schema, and a short reading of it.

The frame is the Probability Reality Field (PRF). Mass is a structure's effective capacity to make outcomes real. Direction is where that mass is applied. Mass × Direction gives movement. Forward is coherence, reality contact and compounding. Drag is fragmentation, self-deception and noise. More mass amplifies whatever direction it already has.

The slice answers three questions for every node: how much mass, pointed where, connected to whom.

## Inputs

- **The slice.** A country, a sector, or one source (for example a company register).
- **The repo.** `docs/WORLD-MODEL-SCHEMA.md`, `data/contrib/README.md`, `DATA-SOURCES.md`, `CONTRIBUTING.md`, and the scripts in `scripts/`.
- **A snapshot date.** One "as of" date for the whole pull.
- **A size target.** Start small: 30 to 100 anchors.
- **Optional: a question.** For example "who allocates capital to energy here?" or "what is the shortest public path from A to B?"

## Steps

### 1. Pick the slice

State it in one line, with its boundary. Say what is out of scope. Check `data/world/nodes.csv` so you extend what exists and do not duplicate it.

### 2. Choose anchors

Anchors are the organisations that hold the most mass in the slice. Choose them by a rule you can state, not by taste. Examples: the top N listed companies by market cap, every sovereign and public pension fund, the central bank, the main regulators, the main industry bodies.

Write the rule down in `anchor_group`. Reuse `wd-<QID>` IDs where a Wikidata entry exists. Otherwise use a stable registry ID.

### 3. Fill the mass channels

For each anchor, find one dated, sourced measure:

- states: GDP
- capital pools: AUM or total assets
- companies: market cap, or revenue
- a second channel where available: employees (`mass_people`)

Keep the native currency. Record the date and the source URL. If no usable public value exists, write `UNMEASURED`. Do not estimate.

People are not measured directly. Their mass is DERIVED from their roles by the build. Treat it as a rough signal.

### 4. Add sourced edges

For each anchor, add the ties that a public source states:

- board seats (`directs`) and executive roles (`executive_of`)
- ownership (`owns_pct` with a percentage, `owns` without)
- who appoints the board (`appoints_board`, `appointed_by`)
- capital placed (`invests_in`, `capital_flow`)
- memberships and partnerships (`member_of`, `partners_with`)

Each edge needs a source URL, an `as_of` date and a confidence. Prefer registers and filings over secondary pages. Where a register gives a person ID, use it instead of matching names.

### 5. Assign direction

Give each organisation one direction key from the schema. Use a sector code where one exists. Otherwise read what the organisation says it does. Record how you decided in `direction_basis`. If no key fits, propose a new key. Do not stretch an old one.

### 6. Validate

```sh
python3 scripts/validate.py
```

Fix every error. Read every warning. Stale and UNMEASURED warnings are acceptable when they are true.

### 7. Build

```sh
python3 scripts/build_world.py
```

Open `viz/WORLD-MAP-3D.html`. Filter to your slice. Check that nodes joined the existing graph where they should, and that nothing was created twice under two IDs.

### 8. Predictions

Only after the facts are in. Predictions go in their own file. Each row says it is a prediction, names its method and carries a score. A simple method that works: for two nodes with no tie, score shared neighbours (Adamic-Adar) × direction alignment. Where history exists, backtest: hide the latest period, predict, count hits, and report the hit rate.

### 9. Read the field

Write a short reading, in plain words, with every claim tied to rows in the data:

- **Where is the mass?** The heaviest nodes by channel. Say which measures you are mixing.
- **Where does it point?** Mass by direction. Which directions have mass and which have almost none.
- **Forward and Drag evidence.** Qualitative only, with evidence. Forward: coherent ownership, capital compounding into its stated direction, bridges between clusters. Drag: fragmentation, stale or contradictory public information, mass with no connection to the direction it claims. No invented scores.
- **Gaps.** What is missing from the data, and structural holes in the graph itself (clusters with mass and no bridge).
- **Who-to-reach paths.** For a named target, the shortest path over sourced edges, through public roles only. Mark any low-confidence step.

Keep facts, derived values and predictions visibly separate in the reading.

## Quality gates

A slice is not done until all of these hold.

- Every node and edge has a source URL that was opened and shows the fact.
- Every measurement has a date. Anything older than about 18 months is flagged as stale and given low confidence.
- Every row has a confidence of high, medium or low.
- Values taken from a crowd-edited source are checked against a dated primary source before they count as high confidence.
- No value came from a model's memory.
- Unknown is `UNMEASURED`. Computed is `DERIVED`, with the formula stated.
- No entity appears under two IDs. Where two records are the same thing, a sourced `same_as` edge says so.
- The validator reports 0 errors and the world build runs.
- Predictions are in their own file and labelled.
- The reading states its own limits.

## Licence gates

- Check each source's licence or terms before copying any value.
- Open licences (CC0, CC BY, open government licences): values may go in the repo. Give the attribution the licence asks for.
- Anything else: cite-only. State the fact in your own words and link it. Copy no text, tables or datasets.
- Licence-restricted or paywalled values (exchange market data, commercial fund data, paid rankings): do not copy the value. Link the source and write `UNMEASURED`.
- No scraping of sites whose terms forbid it.
- If terms cannot be confirmed, mark the source "terms unconfirmed: cite-only".
- Add every new source to `DATA-SOURCES.md`.

## Privacy gates

- People appear only through public roles.
- No contact details, home addresses or birth dates.
- No family or partner ties, unless a primary public source reports the tie in a public-role context.
- No private, internal or CRM data in the repo. If someone wants to see their own relationships against the map, they overlay them locally and never commit them.
- Who-to-reach paths run through public roles. They are for outreach, not for watching private lives.

## Multi-model split

If you have more than one AI model, split the work so that no model checks its own output.

| Role | Does |
|---|---|
| **Gatherer** | Reads sources in bulk and turns them into candidate rows, each with its URL and date. |
| **Verifier** | Opens each source again and confirms the row. Resolves entities (is this the same person or company?). Assigns directions. |
| **Builder** | Runs the pipeline, builds the map, writes the reading. |

Two rules:

1. **A fact needs a source.** No model may add a fact from memory. A row with no opened source is dropped.
2. **A judgement needs 2 of 3 to agree.** Directions, same-entity matches and Forward or Drag readings are judgements. Where the models disagree, the item goes to a review list, not the map.

With one model, do the passes separately: gather, then verify each row against its source with fresh eyes, then build.

## Outputs

- `data/contrib/<slice>/nodes.csv` and `edges.csv`, valid against the schema.
- An updated `data/world/` and `viz/WORLD-MAP-3D.html` from the build.
- A predictions file for the slice, if predictions were made, with method and hit rate where one exists.
- A short reading: mass, direction, Forward and Drag evidence, gaps, paths.
- New rows in `DATA-SOURCES.md` for any new source.
- A list of what could not be sourced, so the next pass knows where to look.

## Refresh cadence

- **Each quarter:** mass values for listed companies and for funds that report quarterly. Board changes for the largest anchors.
- **Each year:** annual-report figures, GDP, full board lists.
- **On event:** an election, a merger, a major appointment or a fund launch in the slice.
- **On each refresh:** rerun the validator. Move predictions that came true into the facts, with their own source. Keep them in a predictions log so the hit rate can be measured. Flag values that have gone stale.
