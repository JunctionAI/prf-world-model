# PRF world model: global plan v0.1

Prepared 2 December 2026. A plan plus a small proof.

This is the plan, not a description of what is built. For what exists today, see the [README](../README.md). Where this plan and the [schema](../docs/WORLD-MODEL-SCHEMA.md) differ (for example the role weights and the direction keys), the schema describes the current data.

## 1. What we are measuring

PRF stands for Probability Reality Field. Reference: [probabilityfields.org](https://probabilityfields.org). The method, in short: reality is probability under constraint. Mass × Direction → Movement. Forward is coherence, reality contact and compounding. Drag is fragmentation, self-deception and noise.

- **Mass** = a structure's effective capacity to make outcomes real.
- **Direction** = where that mass is applied.
- **Force / Movement** = Mass × Direction.
- **Forward** keeps or grows coherent capacity. **Drag** fragments or delays it. Growth is not the same as Forward.
- **Resolution**: more mass amplifies whatever direction it already has, including a wrong one.
- Chain: structure → relation → weighted possibility → Mass × Direction → actuality → consequence → correction.

So the world model has to answer three things for every node: how much mass, pointed where, and connected to whom.

## 2. The global mass model

Mass is a **vector**, not one number, because a pension fund, a president and a model lab move reality through different channels. Each channel is stored on a log scale (log10 of US$ or count) with its source and date. A combined score is only a view, never stored as fact.

| Channel | What it captures | Public measure |
|---|---|---|
| Capital | money it controls | market cap, AUM, net worth, budget, GDP |
| Authority | legal power to compel or allocate | head of state, regulator, central bank, court, board chair (by role) |
| People | humans it organises | employees, members, citizens, users |
| Compute | AI and technical capacity | data-centre GW, frontier-model training compute (Epoch AI), top-lab status |
| Attention | reach of its message | followers, audience, citations |

By entity type:
- **States**: GDP, government spending, central bank balance sheet, sovereign funds held, population (World Bank, IMF).
- **Capital pools** (SWFs, pensions, asset managers, VC): AUM. The biggest single masses on Earth outside states.
- **Companies**: market cap or revenue, employees, compute.
- **People**: never measured directly except published net worth. Their mass is DERIVED from roles: Σ (org mass × role weight), with CEO/chair 1.0, director 0.5, investor by stake. This follows the same idea as the NZ v1.
- **Direction**: a 12-way taxonomy (AI and compute, energy, finance, health, defence, media, consumer, property, food, transport, government, civil society). Assigned from sector codes first, model reading second, and marked which.
- **Forward / Drag** stay qualitative readings with evidence. No invented scores. They are a layer of notes on top of the graph, not a number.

## 3. Global data pools

| Pool | Gives | Access | Cost | Licence |
|---|---|---|---|---|
| GLEIF LEI + Level 2 relationships | ~2.9m legal entities, who-owns-whom parent/child trees | API + daily golden copy | Free | CC0 |
| Wikidata | Spine of companies, people, roles, owners, IDs | SPARQL + dumps | Free | CC0 |
| SEC EDGAR (10-K, DEF 14A proxies, 13F, Form 4) | US boards, pay, insider holdings, every US$100m+ manager's holdings | API, 10 req/s, user-agent | Free | Public domain |
| UK Companies House (officers, PSC) | UK directors and beneficial owners | Free API key + bulk PSC snapshot | Free | OGL |
| NZ Companies Office | NZ directors and shareholders (fills v1 gaps) | Free API key | Free | NZ Govt open |
| OpenCorporates | 200m+ companies, officers across 140 jurisdictions | API | Free for open/public-benefit use; paid for commercial | ODbL, share-alike |
| OpenSanctions (incl. ownership, PEPs) | Politically exposed people, sanctions, some ownership | Bulk + API | Free non-commercial; licence for commercial | CC BY-NC |
| World Bank WDI, IMF WEO/IFS | State mass | API | Free | CC BY 4.0 / IMF terms |
| SWF Institute / Global SWF rankings | SWF and public pension AUM | Public ranking pages | Free to read; detail paid | Cite, don't bulk copy |
| Thinking Ahead Institute top 300 pensions, top 500 managers | Pension and asset-manager AUM | Published PDFs | Free | Cite |
| Forbes Real-Time / Bloomberg Billionaires | Individual net worth | Public pages | Free to read | Terms forbid scraping: hand-cite only |
| OpenAlex, arXiv, GitHub, Epoch AI, Hugging Face | Direction of AI: who builds, who's cited, compute | APIs | Free | CC0 / CC BY |
| GDELT | News co-mentions between people and orgs (weak ties, momentum) | BigQuery / files | Free | Open |

The proof (section 9) shows GLEIF and Wikidata work with no key today.

## 4. Three models: who does what

AI models are not data sources. They don't hold the world's data. They read it, clean it, judge it and argue about it. The data comes from the public pools above. The plan uses three different frontier models, each from a different maker, so their errors are less likely to line up.

| Role | Suited to a model that has | Job in this build |
|---|---|---|
| **A gatherer model** | a very large context window, strong parallel sub-agent orchestration, low cost per token | Runs the wide sweeps: reads annual reports, proxy statements, fund reports and registry pages in bulk and turns them into sourced rows (who sits where, who owns what, AUM, dates). |
| **A verifier model** | the strongest reasoning available | Entity resolution (is this "J. Smith" the same person?), direction classification, checking each extracted row against its source, and scoring predictions. |
| **A builder model** | the strongest multi-file coding and synthesis | Writes and maintains the pipelines and the visualisation, and writes the PRF readings: where the mass is, where it's heading, Forward or Drag, and who to reach. |

Rules so three models make it truer, not noisier:
- A fact only enters with a source URL and date. No model can add a fact from memory.
- A judgement (direction, same-person match, Forward/Drag reading) needs 2 of 3 models to agree. Disagreements go in a review list, not the map.
- Predictions stay in their own layer, always labelled.

Cost note: bulk gathering at global scale is far cheaper as plain scripts on the free datasets. Use the models only on the parts that need reading or judgement.

## 5. Storage

- **Raw layer**: dated Parquet files per source (GLEIF golden copy, EDGAR, Wikidata extracts), queried with DuckDB. Cheap, rebuildable.
- **Model layer**: Postgres, with the schema already used for NZ: `entity`, `edge`, `mass_observation` (one row per channel per date), `direction`, `prediction`, `source`. Registry IDs (LEI, Wikidata QID, SEC CIK, Companies House number) are the join keys.
- **Graph views**: precomputed aggregates for each zoom level, exported as JSON tiles for the map.
- Private data never enters this store. Anyone who wants to see their own relationships against the map overlays them at view time, on their own machine. They are never merged in.

## 6. Prediction layer

1. **Likely ties**: the NZ v1 method (shared board colleagues, Adamic-Adar × direction alignment) run globally.
2. **Capital moves**: quarter-on-quarter 13F changes show where big managers are moving money. That is direction you can measure.
3. **Board flows**: who is likely to join which board next, based on past appointment patterns.
4. **Backtest before trusting it**: hide the last 12 months of appointments and holdings, predict, and count the hits. Publish the hit rate next to every prediction.

## 7. Visualisation at global scale

Nobody can read a hairball of millions of nodes, so the map zooms in levels, each showing mass as size and direction as colour:
1. **World**: ~200 country bubbles plus the ~50 largest global capital pools and companies floating free. Lines = cross-border ownership and capital.
2. **Country**: its sectors, capital pools and state bodies.
3. **Sector**: the top companies, funds and people in it.
4. **Node**: one person or organisation, its roles, owners, holdings and nearest ties.

**Who-to-reach view**: pick a starting node and a target (a person, fund or company) and the map lights the shortest sourced path between them, split into three lanes:
- **Message**: the people with attention mass who would carry the idea (media, leaders, researchers).
- **Systems**: the companies and technical owners who would adopt it.
- **Direction**: the capital and policy holders who would fund or allocate toward it.

Built as WebGL (three.js / deck.gl) with tiles loaded per zoom level, so it opens fast in a browser like the NZ map does.

## 8. First milestone: "Global top 1,000" (about 1 to 2 weeks)

- About 1,000 anchor nodes: top 500 companies by market cap, top 100 capital pools (SWFs, pensions, asset managers), top 60 states by GDP, and the ~300 people with the most derived mass (boards and owners of those organisations plus published billionaires).
- Boards from SEC proxies and Wikidata (dated), ownership trees from GLEIF, AUM from published rankings.
- Expected size: 5,000 to 10,000 nodes and 20,000 to 40,000 sourced edges once boards and subsidiaries are pulled in.
- Deliverables: the same schema as NZ, a zoomable 3D map (world → country → node), a who-to-reach panel from any public entry point to the global top 50, a likely-ties layer, and a one-page "where the mass is" read.
- Done when: every edge has a source and date, the NZ v1 slice merges in without ID clashes, and the backtest hit rate is reported.

Then: add the UK (Companies House PSC) and full US 13F; then China, India and the EU from GLEIF and OpenCorporates; then a weekly refresh.

## 9. Proof run (2 Dec 2026)

See `proof/README.md`. GLEIF returned Apple's LEI and 8 subsidiaries in 7 countries. Wikidata returned 95 market-cap rows over US$400b and 128 board, CEO, chair and owner edges for 9 of the top 10 companies. Wikidata also showed stale and wrong rows (a 2020 Aramco value, the NYSE listed as a company, Tesla tagged as Israeli), so every mass value gets re-checked against a dated primary source.

## 10. Guardrails

- Public roles only. No contact details, no family or partner ties unless a primary public source reports them.
- Predictions are labelled and never shown as facts.
- Respect terms: no scraping of sites that forbid it (Forbes, Bloomberg, LinkedIn). Non-commercial licences (OpenSanctions, OpenCorporates free tier) need a paid licence or a decision that this stays research.
- The "who to reach" use is for outreach and alignment, not surveillance of private lives.
