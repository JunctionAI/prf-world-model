# Data sources

This file lists every source used in `data/`, its licence or terms, the attribution it needs, and whether its values can be redistributed.

The code in this repo is MIT licensed. The data is not covered by that licence. Each row in the CSV files links to its source in `source_url` or `mass_source`, and each source keeps its own terms.

The list was made by counting the source domains in `data/world/nodes.csv` and `data/world/edges.csv` on 2 December 2026. There are 107 distinct domains. The counts below are rows that cite the source.

## Status words

- **OK:** values are in the repo and can be reused under the stated licence, with attribution where required.
- **Cite-only:** the repo holds a fact stated in our own words and a link. No text, tables or datasets are copied. Check the source's own terms before you reuse anything beyond the fact and the link.
- **Excluded:** the values are not in the repo. Nodes that would have used them show `UNMEASURED` and link to the source.
- **Terms unconfirmed: cite-only:** we could not confirm the terms. Treated as cite-only until someone does.

## Sources in the repo

| Source | Used for | Rows | Licence or terms | Attribution required | Redistribution |
|---|---|---|---|---|---|
| [Wikidata](https://www.wikidata.org) | The global seed: entities, IDs, LEIs, board and executive roles, ownership, heads of state, employee counts, some market caps, AUM and net worth | 2,892 nodes, 2,897 edges, 213 mass values, 386 employee counts | CC0 1.0 | None required. Each row links to its Wikidata entity. | OK |
| [GLEIF](https://www.gleif.org) LEI records | Sample ownership records in `global/proof/` only. The 717 LEIs in `data/` came through Wikidata. | Proof files only | CC0 1.0 | None required | OK |
| [New Zealand Treasury](https://www.treasury.govt.nz) | Crown directors and appointments, Crown shareholdings | 197 nodes, 244 edges | CC BY 4.0 | "Source: The Treasury, New Zealand. Licensed under Creative Commons Attribution 4.0 International. Adapted into this dataset." | OK, with attribution |
| [World Bank](https://data.worldbank.org) World Development Indicators (`NY.GDP.MKTP.CD`) | GDP in current US$ for the 20 states | 20 mass values | CC BY 4.0 | "Source: World Bank, World Development Indicators. Licensed under CC BY 4.0." | OK, with attribution |
| [European Central Bank](https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml) euro reference rates | FX table in `scripts/fx.json`, rates of 1 December 2026, restated as USD per unit | 30 currencies | Free reuse when the source is acknowledged | "Source: European Central Bank euro foreign exchange reference rates." | OK, with source stated |
| [SEC EDGAR](https://www.sec.gov/edgar) filings | AUM from asset managers' earnings releases (8-K exhibits) | 14 mass values | Public filings on a US government system. Facts cited with links. Follow SEC fair-access rules if you fetch. | Link to the filing | Cite-only (facts and links; no text copied) |
| US Congress, [CRS report](https://www.congress.gov) | Social Security trust fund reserves | 1 mass value | US government work | Link to the report | OK |
| Fund, pension and sovereign fund annual reports and official sites (about 75 sites, for example NBIM, GPIF, CalPERS, CPP Investments, Mubadala, Future Fund, HKMA, China Investment Corporation) | AUM or total assets for capital pools, in `capital-pools-curated.csv` and `verified-mass.csv` | About 75 mass values | Each publisher's own terms. Not open licences. | Link to the page or report, in each row | Cite-only (one figure per source, with its date and link; no text copied beyond a short quote in notes that locates the figure) |
| Company annual reports and official sites (for example Zespri, Infratil, Vector, Port of Tauranga, Foodstuffs, Xero governance statement, Quayside) | NZ boards, shareholdings and a few revenue or fund figures | About 25 nodes and 20 edges | Each publisher's own terms | Link in each row | Cite-only |
| NZ public bodies and councils (NZGCP, NZTE, ACC, NZ Super Fund, Bay of Plenty Regional Council, Auckland Council) | Boards, fund sizes, one capital flow | About 20 nodes and 15 edges | Most NZ government sites use CC BY 4.0, but this was not confirmed site by site | Link in each row | Terms unconfirmed: cite-only |
| NZ industry bodies (AI Forum NZ, BusinessNZ, EMA, Tech New Zealand, Angel Association NZ, Institute of Directors) | Boards, councils and listed staff | About 50 nodes and 65 edges | Each site's own terms | Link in each row | Terms unconfirmed: cite-only |
| NZ venture funds (Icehouse Ventures, Blackbird, Punakaiki Fund) | Partners, shareholders | About 15 nodes and 13 edges | Each site's own terms | Link in each row | Terms unconfirmed: cite-only |
| [NZX company pages](https://www.nzx.com) (`nzx.com/companies/<code>`) | Board and leadership names for 60 listed companies | 423 nodes, 423 edges | NZX website terms. Board names are public facts, cited with links. | Link in each row | Cite-only for board facts. Market data excluded (see below). |
| News sites (RNZ, interest.co.nz) | Three figures or stakes reported in news stories | 5 nodes, 6 edges | Copyright of the publisher | Link in each row | Cite-only |
| Alpha Insights (analyst note) | One shareholding, low confidence | 1 node, 2 edges | Not confirmed | Link in the row | Terms unconfirmed: cite-only |
| ASX announcements | One board fact for a dual-listed company | 1 node, 1 edge | Not confirmed | Link in the row | Terms unconfirmed: cite-only |
| MoneyHub page | Linked as the place to look up 10 KiwiSaver providers. No values taken. | 10 nodes (link only) | Not an open licence | Link only | Excluded (values); link kept |
| companiesmarketcap.com | Used only in `data/seed/global/checks.csv` to judge whether 26 Wikidata market caps look current. No values copied; notes record only "ok" or "stale" and a rough ratio. | 26 check rows | Not confirmed | Link in the check row | Terms unconfirmed: cite-only |
| Junction's public about page | The original builder's one public tie | 2 nodes, 1 edge | Publisher's own page | Link in the row | OK |

One derived rate: the AED rate in `scripts/fx_extra.json` is worked out from two rounded figures in Mubadala's FY2025 annual review (USD 385 billion and AED 1,414 billion). It is approximate and is labelled as such in `data/world/stats.json`.

## What was excluded and why

| Excluded | Why | What the repo holds instead |
|---|---|---|
| **NZX market data** (per-company market caps from `nzx.com/markets`) | NZX market data is licensed. Redistribution needs an agreement. | The 60 NZX companies show `UNMEASURED`. `mass_unit` says the value is not redistributed. `mass_source` links to the NZX page so you can look it up. |
| **Morningstar data, via MoneyHub** (KiwiSaver provider assets) | Morningstar data is proprietary. MoneyHub quotes it as a secondary source. | The 10 providers show `UNMEASURED` with a link. |
| **6ix.com quote data** (one market cap for Xero) | Quote data with no confirmed reuse terms. | Xero shows `UNMEASURED`. Its board comes from its own governance statement. |
| **Forbes and Bloomberg wealth lists, LinkedIn** | Their terms forbid scraping. | Not used. Net worth figures in the seed come from Wikidata only. |
| **Paywalled rankings and reports** | Licence-restricted. | Not used. |

Aggregate statements in `docs/NZ-SOCIETY-MAP.md` that depend on excluded figures are phrased as approximate and attributed. No per-company restricted figure is in the repo.

## Named in the plan, not yet in the data

`global/GLOBAL-PLAN.md` lists more sources for later work: SEC EDGAR companyfacts and proxy statements, UK Companies House, NZ Companies Office, OpenCorporates, OpenSanctions, IMF, OpenAlex and others. None of their data is in `data/` yet. Check each licence before adding. OpenCorporates (ODbL, share-alike) and OpenSanctions (CC BY-NC) have conditions that matter for an open repo.

## If you add a source

Add a row to the first table. State the licence or terms and link to them if you can. If you cannot confirm the terms, write "terms unconfirmed: cite-only" and keep to facts and links.

For the exact publications behind each NZ organisation and tie, see the [NZ source inventory](docs/NZ-SOCIETY-MAP.md#sources-used-exactly).
