# Contributing

Thanks for adding to the map. The rules are short. They exist so that anyone can trust a row without asking who added it.

## The rules

### 1. Public data only

Use sources anyone can open. No private files, no CRM exports, no leaked material, no information you know only through your job.

### 2. Every row is sourced, dated and rated

- **Source:** a `source_url` you opened yourself and that shows the fact. Do not add a fact from memory, and do not add one because an AI model said so.
- **Date:** when the fact was true or measured. Use a full ISO date, a year, or `UNDATED`.
- **Confidence:**
  - `high`: a primary source states it directly (a filing, an annual report, an official register, the organisation's own page).
  - `medium`: a reliable secondary source, or a primary source that is older or slightly ambiguous.
  - `low`: a single weak source, a name match, or a value you have reason to doubt.

### 3. Privacy

People appear only through their public roles. Do not add:

- contact details (email, phone, social handles used for contact)
- home addresses
- birth dates
- family or partner ties

The one exception for family or partner ties: a primary public source reports the tie in a public-role context. For example, a company filing that states two directors are related. Use the `family_reported` edge type and link that source. If in doubt, leave it out.

### 4. Respect source terms

- **No scraping of sites whose terms forbid it.** That includes Forbes, Bloomberg and LinkedIn.
- **No paywalled or licence-restricted values.** Do not copy the number. You may cite and link the source so a reader can look it up. Set the mass to `UNMEASURED`.
- Do not copy passages of text from reports. State the fact in your own words and link the page.
- If you add a new source, add a line for it in [DATA-SOURCES.md](DATA-SOURCES.md). If you cannot confirm its terms, mark it "terms unconfirmed: cite-only".

### 5. Reuse IDs

- If the entity has a Wikidata ID, use `wd-<QID>`, for example `wd-Q312`.
- If the entity is already in the map, use its existing ID. Define a node once across all folders.
- Otherwise use a stable registry ID with a short lowercase namespace, such as `uk-ch-<company-number>`, or `p-<slug>` for a person.

The full ID rules are in [data/contrib/README.md](data/contrib/README.md).

### 6. Facts and predictions stay apart

`nodes.csv` and `edges.csv` hold facts only. Do not put a likely or expected tie in `edges.csv`. Predictions go in a predictions file, and each one says it is a prediction and how it was made.

### 7. UNMEASURED beats a guess

If you cannot find a sourced value, write `UNMEASURED`. Do not estimate, round from memory or fill in a typical figure. A gap that is marked is useful. A guess that looks like a fact is harmful.

## How to add data

1. Create `data/contrib/<country-or-topic>/`.
2. Copy the header-only CSV you need from `data/contrib/_template/`.
3. Add rows. Follow the columns in [data/contrib/README.md](data/contrib/README.md) and the types in [docs/WORLD-MODEL-SCHEMA.md](docs/WORLD-MODEL-SCHEMA.md).
4. Validate, from the repo root:

   ```sh
   python3 scripts/validate.py
   ```

   It checks every input folder together, so an edge-only contribution can point at nodes that already exist. It prints file and line for each problem. It exits 0 when there are no errors. Warnings about UNMEASURED or stale values are fine, but read them.

   You can also pass folders: `python3 scripts/validate.py data/contrib/<your-folder>`. Use the full run if your edges point at nodes in other folders.

5. Build the merged world:

   ```sh
   python3 scripts/build_world.py
   ```

   This writes `data/world/` and `viz/WORLD-MAP-3D.html`. Open the map and find your rows.

Both scripts need only Python 3. No packages, no network.

## Pull-request checklist

- [ ] Every row has a `source_url` that I opened and that shows the fact.
- [ ] Every row has a date and a confidence of `high`, `medium` or `low`.
- [ ] No contact details, home addresses, birth dates, or unsourced family or partner ties.
- [ ] No values copied from paywalled, licence-restricted or no-scraping sources.
- [ ] I reused `wd-<QID>` or existing IDs where they exist.
- [ ] Unknown values are `UNMEASURED`, not guessed.
- [ ] No predictions in `nodes.csv` or `edges.csv`.
- [ ] `python3 scripts/validate.py` reports 0 errors.
- [ ] `python3 scripts/build_world.py` runs and my rows show on the map.
- [ ] New sources are added to `DATA-SOURCES.md` with their licence or terms.
- [ ] The pull request says what I added, where it came from, and what I was unsure about.

## Good first contributions

- **AUM for capital pools without it.** 39 capital pools in the merged world are UNMEASURED. Find the latest annual report and add the figure with its date.
- **Boards of capital pools.** Many sovereign funds, pension funds and asset managers have a mass value but no people attached. Add board and executive roles from their official pages.
- **Asia and Africa anchors.** Both are thin. Add the largest companies, funds and state bodies for one country, with sources.
- **GLEIF parent trees.** 717 nodes already carry an LEI. Use GLEIF relationship records to add `owns` edges for parents and subsidiaries.
- **A revenue channel.** Company revenue is not loaded yet. SEC EDGAR companyfacts gives dated revenue for US filers.
- **Check a stale value.** `data/world/stats.json` lists 92 anchors with stale or undated mass. Pick one, find the primary source, and add a verified row.

## Changing code

Keep scripts on the Python standard library where you can. Keep builds offline and repeatable: network fetches belong in separate fetch scripts that cache their results. Run the validator and the world build before you send the pull request.

## Corrections and removals

If a row is wrong, open an issue or a pull request with the source that shows the right value. If you are a person in the map and something about you is wrong or should not be here, open an issue. Removal requests for anything beyond a public role are honoured.
