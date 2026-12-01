# PRF society map v1: New Zealand, mass x direction (public data)

Built 2 Dec 2026 NZDT. This is slice 1 of a PRF world model. It leaves out the physical layer (land, houses, infrastructure assets) and maps the networks that run through it: capital, company layers, ownership structures, and the people who govern them. Public data only. No private or CRM data was used. Public roles only. No contact details. Junction was the original builder.

**A note on figures.** The analysis below was run with NZX market caps and KiwiSaver provider assets as mass. Their source terms restrict redistribution, so those figures are not in this document or in the data files. In `data/nz/nodes.csv` those rows are marked UNMEASURED with a link to the source. The rankings and findings below come from the original run. `data/nz/tables.md` and `data/nz/stats.json` are rebuilt from the published data only, so their rankings differ.

## Files

| File | What it is |
|---|---|
| `viz/NZ-SOCIETY-MAP-3D.html` | Interactive 3D view (3d-force-graph from a CDN). Hover any node or edge to see its mass, direction and source. Toggles: predicted ties (dashed pink), direction arrows, all single-seat directors, labels. |
| `data/nz/nodes.csv` | 742 entities: 592 people, 144 organisations, 6 gaps. |
| `data/nz/edges.csv` | 791 sourced ties. Every row has a `source_url`. |
| `data/nz/predicted-edges.csv` | The top 50 likely-but-missing ties, with reasoning. These are predictions, not facts. |
| `data/nz/stats.json`, `data/nz/tables.md`, `data/nz/viz.json` | Build outputs: counts, the ranking tables, and the data behind the 3D view. |
| `docs/WORLD-MODEL-SCHEMA.md` | The reusable schema (entity types, edge types, source, date and confidence fields), with notes on extending it to other countries. |
| `docs/NZ-ROADMAP.md` | Next data sources, and how this becomes a living model refreshed weekly. |
| `scripts/` | `curated.py` (hand-entered public facts, each with its URL), `build.py` (graph, mass, predictions, gaps, HTML), `template.html`, `shot.py` (screenshots), `tables.py`. `raw/nz/` holds the fetched NZX board and Treasury rows. Rebuild with `python scripts/build.py`. If you have your own licensed access to the restricted figures, `build.py` explains how to supply them locally. |

## The physics

- **Mass.** For an organisation, mass is a public, measurable weight with a source and a date: NZX market cap on 2 Dec 2026 for listed companies, AUM or funds under management for funds, revenue where that is all that is public. Anything without a fetched figure is marked **UNMEASURED** (65 organisations in the original run) and drawn as a wireframe. The published files also mark the listed companies and KiwiSaver providers UNMEASURED, because their figures are not redistributed. For a person, mass is **DERIVED**: the sum over their public roles of a role weight (chair 3, deputy chair 2, CEO or founder 2.5, director or member 1.5, other executive 1, listed staff 0.5) multiplied by the mass score of the organisation (log10 of NZ$ minus 6, so NZ$1b scores 3; an unmeasured organisation scores 0.5). Mass sets node size.
- **Direction.** This is the vector a node pushes along. There are 11 directions: AI/tech, capital, energy and infrastructure, primary industries, government, health, property and construction, consumer and media, transport, industrial, and business networks. I classified organisations by their public business line or mandate (this is not GICS, so confidence is medium). People take the weighted mode of the organisations they serve. Direction sets colour and a pole in 3D space, and every node is pulled toward its pole. Heavier organisations are pulled harder, so momentum is mass x direction. Toggle the arrows to see each node's vector, with length proportional to mass.
- **Edges.** These are verifiable public ties only, and each has a source URL and a date. The types are: directs (board), executive_of, employed_by (staff as listed by an association), owns_pct, invests_in, capital_flow (with amount), appoints_board, appointed_by, partners_with, and member_of. No family or spouse ties are included, because none were publicly reported in the sources used.
- **Gaps.** These are structural holes, drawn as red wireframe spheres, each with a written reason (see below).
- **Junction.** Junction, the original builder, is one small white node at the edge, linked only by its one public tie: its founder's directorship, per Junction's public about page.

## Sources used, exactly

| Source | Used for | Result |
|---|---|---|
| NZX NZSX market page, https://www.nzx.com/markets/NZSX | Market caps for all 177 NZSX lines on 2 Dec 2026 | OK. Used for mass and ranking; the figures are not redistributed here. I excluded ETFs, foreign investment trusts (FCT, AFI, TEM, BIT, HFL), the Fonterra Shareholders' Fund line, and the dual-listed Australian banks (WBC, ANZ). I took the top 60 NZ-domiciled companies by cap. |
| NZX company pages, https://www.nzx.com/companies/CODE (60 pages) | Board and leadership | OK. 5 pages (IFT, CEN, PCT, SUM, DGL) were rate-limited on the first pass and fetched on retry. I kept directors, chairs and the CEO (or MD where there is no CEO), and dropped the CFO, company secretary and counsel. |
| Treasury current directors list, https://www.treasury.govt.nz/.../commercial-portfolio/current-directors | 204 Crown appointments across 35 Crown companies and entities, with start and end dates | OK |
| Treasury types of companies page, and the SOE Briefing to the Incoming Minister (BIM), Mar 2025 | Crown 51.0 to 51.4% of MEL, MCY, GNE and AIR; 100% of the SOEs; airport stakes | OK |
| Treasury BIM, Oct 2017 | Christchurch City Holdings 75% of Christchurch Airport | OK but old, so confidence is medium |
| NZ Super Fund Annual Report 2026, and the board page via Treasury | AUM NZ$94.35b at 30 Jun 2026 | OK |
| ACC Annual Report 2026 | Funds under management NZ$53.5b at 30 Jun 2026 | OK |
| MoneyHub (Morningstar KiwiSaver 360), 30 Sep 2026 | Top 10 KiwiSaver providers' assets | OK. Secondary source quoting Morningstar. The figures are not redistributed here. |
| NZGCP people page and SOI 2026 to 2030 | Board, CEO, Elevate NZ$421m, Guardians as LP overseer | OK |
| NZTE leadership page and SPE 2026/27 | Board and CEO | OK. `/page/our-board` returned 404; the leadership page worked. |
| Icehouse Ventures about page, and RNZ 30 Jan 2025 | Team, shareholders (Simplicity, Jarden, K1W1), Growth Fund II LPs, FUM NZ$454m | OK. FUM is dated Jan 2025. |
| Blackbird team pages | NZ partners | OK. Size UNMEASURED. |
| Punakaiki Fund about page | Partners | OK. Size UNMEASURED. |
| Angel Association NZ executive committee | Committee | OK. `/about/board` returned 404. |
| BusinessNZ board page (through the Exa search index) | Board | Direct curl returned 403; read via search. |
| EMA board page | Board | Direct curl hit a bot check; read via search. The President's surname comes from an older EMA board page, so confidence is medium. |
| AI Forum NZ "Our People" | Leadership and executive council | OK |
| Tech New Zealand "Our People" | Board | OK |
| IoD board and council pages | Board and council | OK |
| Xero FY26 Corporate Governance Statement, and ASX release 12 Oct 2026 | Board | OK. The governance web page itself has no names. |
| 6ix.com | Xero market cap at 30 Nov 2026 | OK. AUD, not converted. The figure is not redistributed here. |
| Foodstuffs NI leaders page, and interest.co.nz | Board (partial), FY24 statutory revenue NZ$9.2b | Partial. The page layout makes some roles ambiguous; Steven Joyce is marked medium confidence. |
| Zespri Annual Report 2025/26, and Kiwiflier 486 | Chair, two directors, operating revenue NZ$6.1b | Partial. The full board was not extracted. |
| Vector ownership page, Port of Tauranga Annual Report 2026, BoPRC Quayside page, Quayside Annual Report 2024 | Entrust 75.1%, Quayside 54.14%, Quayside-appointed POT directors | OK |
| Infratil investments page, interest.co.nz 18 Nov 2026, Alpha Insights | One NZ 99.8%, CDC 49.7%, Wellington Airport 66%, RHCNZ 57%, Longroad 42%; Contact 5.4% (secondary source, low confidence) | OK |
| Auckland Council OurAuckland, 4 Dec 2024 | Capital flow: AIA share sale, at least NZ$1.31b, to the Auckland Future Fund | OK |
| MBIE Small Business Factsheet (Feb 2019 data) and the 2020 BIM for Small Business | SME mass: 546,732 firms with fewer than 20 staff, 97% of firms, 28% of employees, over a quarter of GDP | OK but dated (2019 data) |
| Junction's public about page | Junction's one public tie | OK |
| **Failed or not used** | | RBNZ board page (403; RBNZ board taken from the Treasury list instead). Datacom leadership (403). Auckland Business Chamber board (403). Kiwibank board page (no response; Kiwi Group Capital board taken from Treasury instead). Movac team (404). Zespri board page (404). ACC board page (empty; ACC board taken from Treasury). The Companies Office register (HTTP 500 to a scripted request, so **not used**). The RBNZ exchange rate (403). |

## Counts

- Entities: 742 in total. That is 592 people, 144 organisations (types: company 103, government_body 9, capital_pool 21, network 8, holding_structure 3) and 6 gaps.
- Mass status: in the original run, 79 organisations MEASURED, 65 UNMEASURED, and all people DERIVED. In the published files, 8 organisations are MEASURED and 136 UNMEASURED, because the restricted figures are left out.
- Edges: 791 (directs 648, executive_of 70, employed_by 10, appointed_by 2, owns_pct 34, capital_flow 1, partners_with 2, invests_in 3, member_of 3, appoints_board 18).
- Predictions: 50.
- The default 3D view shows 382 entities (232 people). It hides directors who hold a single seat and are not chairs or CEOs. One toggle shows all 742. The target was 150 to 400 nodes; the CSVs keep complete boards because cutting directors would distort who bridges what.
- Connected components: the largest holds 577 entities. The next ones are 26, 11, 11, 9, 9: boards that share no director with the main mass, for example AFT, Synlait, T&G, Millennium & Copthorne, Colonial Motor, the venture and angel cluster, and Junction.
- Measured mass by direction, heaviest first in the original run: capital, energy and infrastructure, health, transport, primary industries, AI/tech, property, consumer, industrial. Government and business networks had no measured mass. This mixes market cap, AUM and revenue, so read it as rough weight, not a sum of like things. The per-direction totals are left out because most of them are sums of NZX market caps.

## Top by mass

In the original run, the top 20 by mass were the NZ Super Fund and ACC, then mostly NZX-listed companies and KiwiSaver providers.

Per-company market caps and KiwiSaver provider assets are not redistributed here because their source terms restrict it; each row links to the source so you can look them up.

The measured masses that can be published:

| # | Entity | Type | Direction | Mass | Measure | As at | Source |
|---|---|---|---|---|---|---|---|
| 1 | Guardians of New Zealand Superannuation | capital_pool | Capital and funds | 94.35b | NZD AUM (NZ Super Fund) | 2026-06-30 | https://nzsuperfund.nz/assets/Publications/Annual-Reports/2026-Annual-Report/NZ-Super-Fund-Annual-Report-2026_web.pdf |
| 2 | Accident Compensation Corporation | capital_pool | Capital and funds | 53.50b | NZD funds under management | 2026-06-30 | https://www.acc.co.nz/assets/corporate-documents/ACC8911-acc-annual-report-2026.pdf |
| 3 | Foodstuffs North Island | company | Primary industries and food | 9.20b | NZD statutory revenue FY24 | 2024 | https://www.interest.co.nz/business/128685/food-inflation-helps-foodstuffs-north-island-hit-record-revenue-92-billion-annual |
| 4 | Zespri | company | Primary industries and food | 6.10b | NZD global operating revenue 2025/26 | 2026-03-31 | https://www.zespri.com/content/dam/zespri/nz/publications/annual-reports/Zespri-Annual-Report-2025-26.pdf |
| 5 | Quayside Holdings | holding_structure | Capital and funds | 2.70b | NZD investment fund value | UNDATED | https://www.boprc.govt.nz/your-council/council-and-region/council-controlled-organisations/quayside-holdings-limited/ |
| 6 | Auckland Future Fund | capital_pool | Capital and funds | 1.31b | NZD minimum proceeds of AIA share sale invested | 2024-12-04 | https://ourauckland.aucklandcouncil.govt.nz/media-centre/2024/december/aff-confirms-the-sale-of-airport-shares/ |
| 7 | Icehouse Ventures | capital_pool | Capital and funds | 0.45b | NZD funds under management | 2025-01-30 | https://www.rnz.co.nz/news/business/540363/icehouse-ventures-closes-largest-ever-growth-fund-with-122-million-to-invest |
| 8 | NZ Growth Capital Partners (Elevate) | capital_pool | Capital and funds | 0.42b | NZD Elevate fund size | 2025-06-30 | https://www.nzgcp.co.nz/assets/Media/NZGCP-SOI-2026-2030-FINAL.pdf |

## The 10 biggest connectors (people bridging the most measured mass)

Ranked, in the original run, by the total measured mass of the organisations they hold public roles in, for people with 2 or more roles. The totals are left out because they are sums of market caps and would give individual figures away.

| # | Person | Public roles in the map | Directions bridged | Betweenness |
|---|---|---|---|---|
| 1 | Fiona Oliver | director at Freightways Group Limited; director at Summerset Group Holdings Limited; chair at Kingfish Limited; director at Guardians of New Zealand Superannuation | 3 | 0.01371 |
| 2 | Hinerangi Raumati-Tu'ua | director at Genesis Energy Limited; director at Guardians of New Zealand Superannuation | 2 | 0.00063 |
| 3 | David McClatchy | director at Kingfish Limited; director at Guardians of New Zealand Superannuation | 1 | 0.00212 |
| 4 | Lindsay Wright | director at Spark New Zealand Limited; director at NZX Limited; director at Accident Compensation Corporation | 2 | 0.01928 |
| 5 | Kim Gordon | deputy_chair at New Zealand Lotteries Commission; director at Accident Compensation Corporation | 2 | 0.00052 |
| 6 | Mark Cross | director at Fisher & Paykel Healthcare Corporation L; chair at Chorus Limited; director at Xero | 2 | 0.01856 |
| 7 | Julia Hoare | chair at Auckland International Airport Limited; director at Meridian Energy Limited; chair at Port of Tauranga Limited | 2 | 0.02079 |
| 8 | Tania Simpson | director at Auckland International Airport Limited; director at Meridian Energy Limited | 2 | 0.01314 |
| 9 | Anne Urlwin | director at Infratil Limited; director at Ventia Services Group Limited; director at Vector Limited; chair at Precinct Properties NZ & Precinct Proper; director at Institute of Directors | 3 | 0.0367 |
| 10 | Susan Peterson | director at Mercury NZ Limited; chair at Vista Group International Limited; director at Kiwi Group Capital Limited; director at Xero | 3 | 0.04047 |

By structural position (betweenness centrality, which measures who sits on the most shortest paths between everyone else):

| # | Person | Roles | Betweenness |
|---|---|---|---|
| 1 | Rob Hamilton | director at Mercury NZ Limited; director at Vista Group International Limited; director at Tourism Holdings Limited; director at Oceania Healthcare Limited | 0.05031 |
| 2 | Rachel Taulelei | director at Mercury NZ Limited; director at The Warehouse Group Limited | 0.04203 |
| 3 | Susan Peterson | director at Mercury NZ Limited; chair at Vista Group International Limited; director at Kiwi Group Capital Limited; director at Xero | 0.04047 |
| 4 | Anne Urlwin | director at Infratil Limited; director at Ventia Services Group Limited; director at Vector Limited; chair at Precinct Properties NZ & Precinct Proper; director at Institute of Directors | 0.0367 |
| 5 | John Journee | chair at The Warehouse Group Limited; chair at The Colonial Motor Company Limited | 0.0312 |
| 6 | Dean Bracewell | director at Port of Tauranga Limited; director at Air New Zealand Limited; chair at Property for Industry Limited | 0.031 |
| 7 | Katherine Rich | director at Ferry Holdings Limited; ceo at BusinessNZ | 0.03037 |
| 8 | Elizabeth Coutts | chair at Ebos Group Limited; chair at Oceania Healthcare Limited | 0.02713 |
| 9 | Cathy Quinn | director at Fonterra Co-operative Group Limited; director at Fletcher Building Limited; chair at Tourism Holdings Limited | 0.02454 |
| 10 | Mark Cairns | director at Auckland International Airport Limited; director at Briscoe Group Limited | 0.02304 |

## Shortest public people-paths from joinable bodies to the mass

These paths use only person-to-organisation leadership and staff ties. Crown ownership hops are excluded, because owning a company is not an introduction.

| On-ramp | Target | People in path | Path |
|---|---|---|---|
| EMA (Employers and Manufacturers Association) | Guardians of New Zealand Superannuation | 4 | EMA (Employers and Manufacturers Association) > Michael Butler > Fletcher Building Limited > Sandra Dodds > Contact Energy Limited > Alison Barrass > Summerset Group Holdings Limited > Fiona Oliver > Guardians of New Zealand Superannuation |
| EMA (Employers and Manufacturers Association) | Accident Compensation Corporation | 6 | EMA (Employers and Manufacturers Association) > Michael Butler > Fletcher Building Limited > Sandra Dodds > Contact Energy Limited > Alison Barrass > Precinct Properties NZ & Precinct Properties Investments Ltd > Anne Urlwin > Institute of Directors > Trish Oakley > New Zealand Lotteries Commission > Kim Gordon > Accident Compensation Corporation |
| EMA (Employers and Manufacturers Association) | Fisher & Paykel Healthcare Corporation Limited | 4 | EMA (Employers and Manufacturers Association) > Michael Butler > Fletcher Building Limited > James Miller > Vista Group International Limited > Susan Peterson > Xero > Mark Cross > Fisher & Paykel Healthcare Corporation Limited |
| EMA (Employers and Manufacturers Association) | Infratil Limited | 4 | EMA (Employers and Manufacturers Association) > Michael Butler > Fletcher Building Limited > James Miller > Vista Group International Limited > Claudia Batten > Air New Zealand Limited > Alison Gerry > Infratil Limited |
| EMA (Employers and Manufacturers Association) | Xero | 3 | EMA (Employers and Manufacturers Association) > Michael Butler > Fletcher Building Limited > James Miller > Vista Group International Limited > Susan Peterson > Xero |
| BusinessNZ | Guardians of New Zealand Superannuation | 5 | BusinessNZ > Andrew Hunt > EMA (Employers and Manufacturers Association) > Michael Butler > Fletcher Building Limited > Sandra Dodds > Contact Energy Limited > Alison Barrass > Summerset Group Holdings Limited > Fiona Oliver > Guardians of New Zealand Superannuation |
| BusinessNZ | Accident Compensation Corporation | 7 | BusinessNZ > Andrew Hunt > EMA (Employers and Manufacturers Association) > Michael Butler > Fletcher Building Limited > Sandra Dodds > Contact Energy Limited > Alison Barrass > Precinct Properties NZ & Precinct Properties Investments Ltd > Anne Urlwin > Institute of Directors > Trish Oakley > New Zealand Lotteries Commission > Kim Gordon > Accident Compensation Corporation |
| BusinessNZ | Fisher & Paykel Healthcare Corporation Limited | 5 | BusinessNZ > Andrew Hunt > EMA (Employers and Manufacturers Association) > Michael Butler > Fletcher Building Limited > James Miller > Vista Group International Limited > Susan Peterson > Xero > Mark Cross > Fisher & Paykel Healthcare Corporation Limited |
| BusinessNZ | Infratil Limited | 5 | BusinessNZ > Andrew Hunt > EMA (Employers and Manufacturers Association) > Michael Butler > Fletcher Building Limited > James Miller > Vista Group International Limited > Claudia Batten > Air New Zealand Limited > Alison Gerry > Infratil Limited |
| BusinessNZ | Xero | 4 | BusinessNZ > Andrew Hunt > EMA (Employers and Manufacturers Association) > Michael Butler > Fletcher Building Limited > James Miller > Vista Group International Limited > Susan Peterson > Xero |
| AI Forum New Zealand | Guardians of New Zealand Superannuation | 5 | AI Forum New Zealand > Tom Lintern > New Zealand Post Limited > Alastair Bell > Vector Limited > Anne Urlwin > Precinct Properties NZ & Precinct Properties Investments Ltd > Alison Barrass > Summerset Group Holdings Limited > Fiona Oliver > Guardians of New Zealand Superannuation |
| AI Forum New Zealand | Accident Compensation Corporation | 2 | AI Forum New Zealand > Riki Hollings > Spark New Zealand Limited > Lindsay Wright > Accident Compensation Corporation |
| AI Forum New Zealand | Fisher & Paykel Healthcare Corporation Limited | 3 | AI Forum New Zealand > Tom Lintern > New Zealand Post Limited > Paul Reid > Chorus Limited > Mark Cross > Fisher & Paykel Healthcare Corporation Limited |
| AI Forum New Zealand | Infratil Limited | 3 | AI Forum New Zealand > Tom Lintern > New Zealand Post Limited > Alastair Bell > Vector Limited > Anne Urlwin > Infratil Limited |
| AI Forum New Zealand | Xero | 2 | AI Forum New Zealand > Graeme Muller > Tech New Zealand > Bridget Snelling > Xero |
| Tech New Zealand | Guardians of New Zealand Superannuation | 4 | Tech New Zealand > Caroline Rainsford > The Warehouse Group Limited > Dean Hamilton > Auckland International Airport Limited > Grant Devonport > Freightways Group Limited > Fiona Oliver > Guardians of New Zealand Superannuation |
| Tech New Zealand | Accident Compensation Corporation | 3 | Tech New Zealand > Graeme Muller > AI Forum New Zealand > Riki Hollings > Spark New Zealand Limited > Lindsay Wright > Accident Compensation Corporation |
| Tech New Zealand | Fisher & Paykel Healthcare Corporation Limited | 2 | Tech New Zealand > Bridget Snelling > Xero > Mark Cross > Fisher & Paykel Healthcare Corporation Limited |
| Tech New Zealand | Infratil Limited | 4 | Tech New Zealand > Graeme Muller > AI Forum New Zealand > Tom Lintern > New Zealand Post Limited > Alastair Bell > Vector Limited > Anne Urlwin > Infratil Limited |
| Tech New Zealand | Xero | 1 | Tech New Zealand > Bridget Snelling > Xero |
| Angel Association New Zealand | Guardians of New Zealand Superannuation | none | no public people path |
| Angel Association New Zealand | Accident Compensation Corporation | none | no public people path |
| Angel Association New Zealand | Fisher & Paykel Healthcare Corporation Limited | none | no public people path |
| Angel Association New Zealand | Infratil Limited | none | no public people path |
| Angel Association New Zealand | Xero | none | no public people path |
| Institute of Directors | Guardians of New Zealand Superannuation | 3 | Institute of Directors > Anne Urlwin > Precinct Properties NZ & Precinct Properties Investments Ltd > Alison Barrass > Summerset Group Holdings Limited > Fiona Oliver > Guardians of New Zealand Superannuation |
| Institute of Directors | Accident Compensation Corporation | 2 | Institute of Directors > Trish Oakley > New Zealand Lotteries Commission > Kim Gordon > Accident Compensation Corporation |
| Institute of Directors | Fisher & Paykel Healthcare Corporation Limited | 4 | Institute of Directors > Anne Urlwin > Infratil Limited > Alison Gerry > Air New Zealand Limited > Neal Barclay > Chorus Limited > Mark Cross > Fisher & Paykel Healthcare Corporation Limited |
| Institute of Directors | Infratil Limited | 1 | Institute of Directors > Anne Urlwin > Infratil Limited |
| Institute of Directors | Xero | 4 | Institute of Directors > Anne Urlwin > Infratil Limited > Alison Gerry > Air New Zealand Limited > Neal Barclay > Chorus Limited > Mark Cross > Xero |
| Icehouse Ventures | Guardians of New Zealand Superannuation | none | no public people path |
| Icehouse Ventures | Accident Compensation Corporation | none | no public people path |
| Icehouse Ventures | Fisher & Paykel Healthcare Corporation Limited | none | no public people path |
| Icehouse Ventures | Infratil Limited | none | no public people path |
| Icehouse Ventures | Xero | none | no public people path |

The Angel Association and Icehouse Ventures have **no** people path to any of the top 10 measured organisations. The angel and VC cluster is an island in this data. Its only listed-company tie is David Flacks (AANZ chair), who chairs AFT Pharmaceuticals, and the AFT board shares no other director with the main mass.

## Five findings

1. **Capital is the heavy mass, and it sits apart from the listed boards.** Measured capital pools total about NZ$290b: the NZ Super Fund NZ$94.35b and ACC NZ$53.5b (their 2026 annual reports), and about NZ$135b across the top 10 KiwiSaver providers (per Morningstar via MoneyHub, 30 Sep 2026). The 60 listed companies mapped total about NZ$183b in market cap (per NZX, 2 Dec 2026). Venture pools are below NZ$0.5b each (Icehouse NZ$454m, Elevate NZ$421m).
2. **Only three people link the NZ Super Fund board to listed-company boards.** Fiona Oliver sits on Freightways and Summerset and chairs Kingfish. Hinerangi Raumati-Tu'ua sits on Genesis. David McClatchy sits on Kingfish. ACC connects through Lindsay Wright (Spark, NZX) and Kim Gordon (Lotteries Commission). Julia Hoare chairs Auckland Airport and Port of Tauranga and sits on Meridian, so one person spans three of the larger listed companies.
3. **The AI direction barely touches the boards that hold the mass.** One person on the AI Forum or Tech NZ boards also holds an NZX directorship: Caroline Rainsford (Google, Tech NZ board; The Warehouse director). Four people link capital and AI/tech nodes. One links primary industries and AI/tech: Linda Robertson, and only through Crown boards (Crown Irrigation, Kordia, NZGIF). Primary-industry mass (about NZ$32b: NZX market caps per NZX, 2 Dec 2026, plus Zespri and Foodstuffs NI revenue) has no other AI-direction board tie.
4. **The bodies that represent owner-run SMEs have no listed-company directors.** There are 546,732 firms with fewer than 20 staff (97% of firms; 2019 data). No one on the EMA, BusinessNZ, Business Central or Business South boards holds an NZX board seat. Their shortest path to the mass runs through an executive (Michael Butler, Fletcher Building CIO) and 4 to 5 people. The two named SME-side people are Andrew Hunt (owner-MD of Kinetics Group; BusinessNZ President; EMA board), the one person linking an SME body to an AI/tech node, and Jugdis Parbhu (BDO Auckland, NZ-owned SME clients).
5. **The most efficient public on-ramps are the IoD and Tech NZ, not the business chambers.** Through Anne Urlwin (five roles: Infratil, Ventia, Vector, chair of Precinct, IoD council), the IoD is 1 person from Infratil and 3 from the NZ Super Fund. Tech NZ is 1 person from Xero (Bridget Snelling) and 2 from Fisher & Paykel Healthcare (via Mark Cross, who sits on the Xero, F&P Healthcare and Chorus boards). The AI Forum is 2 people from ACC: Riki Hollings, a Spark staff member on the AI Forum, then Lindsay Wright, a Spark director on the ACC board. The first link is a staff tie, so it is weaker than a board tie. Junction has no public path at all.

## Gaps (red spheres) and what they imply

- **Owner-run SME mass with almost no connectors.** 546,732 NZ firms with fewer than 20 staff (97% of firms have fewer than 20 employees; 28% of employees (about 650,000 people); 26% to over a quarter of GDP; Feb 2019 business demography (MBIE, published 2020)). In this map that mass is only reachable through the business-association boards. People on those boards who also sit on an NZX board: 0 (none). Named SME owners or advisors on them: Andrew Hunt (owner-MD, Kinetics Group) and Jugdis Parbhu (BDO, NZ-owned SME clients).
- **Capital mass with thin AI-direction ties.** Capital pools and finance are the heaviest measured mass in the map (see finding 1). Only 4 people sit on both a capital node and an AI/tech node (Linda Robertson, Lindsay Wright, Paul Reid, Susan Peterson). Venture pools (Icehouse, Elevate, Blackbird) are under NZ$1b each against NZ$94.35b (Super Fund) and NZ$53.5b (ACC).
- **Primary-industry mass with no AI-direction board ties.** Measured primary-industry mass is NZX caps plus Zespri and Foodstuffs NI revenue (see finding 3). Shared directors between primary and AI/tech nodes: 1 (Linda Robertson).
- **AI bodies are disconnected from listed-company boards.** People on the AI Forum executive council or the Tech NZ board who also hold an NZX board seat: 1 (Caroline Rainsford). AI council members are mostly staff of vendors (Spark, Microsoft, Google, AWS) and agencies, not directors of the mass.
- **KiwiSaver boards not mapped (data gap, UNMEASURED).** The top 10 KiwiSaver providers (most of the market by assets, per Morningstar via MoneyHub, 30 Sep 2026) sit in the map as mass with no directors mapped. Their boards were not fetched in v1, so their bridging role is UNMEASURED.
- **Junction: no public path to the mass.** The only public tie found is its founder's directorship (Junction's public about page). There is no public board, investor or association tie from Junction to any node here. Shortest public paths are therefore UNDEFINED; the nearest on-ramps are joinable bodies (EMA, BusinessNZ regions, AI Forum, Tech NZ, Angel Association).

What this implies for anyone working in the owner-run SME layer, grounded only in the data:
- The owner-run SME mass has almost no connectors into the listed and capital layers. So the leverage is not in reaching the top of the map. It is in becoming a connector inside the SME layer, which the map shows as nearly empty.
- The few seats where SME bodies and AI/tech meet (the association boards, and the AI Forum and Tech NZ councils) are the shortest public bridges between "owner-run business" and "AI direction".
- AI direction is missing from primary-industry and capital boards. This is a public-data reason to expect demand for AI-literate governance and operators there. That is an inference, not a measured demand.

## Uses

- **Capital allocation (government, UBI-style thinking).** The map shows where mass is concentrated (sovereign and KiwiSaver pools first, then energy and infrastructure) and where direction is missing (AI ties into primary industries and capital; connectors into 546,732 small firms). A capital allocator could use the gap spheres to see where money sits without a bridge to the sectors it says it wants to grow. Example: in this map, Elevate (NZ$421m) is the only venture vehicle tied to the NZ Super Fund (NZ$94.35b), which is about 224 times larger. The data shows concentration and missing ties. It does **not** show returns, need or outcomes. Those need other layers before any allocation call.
- **Finding connectors.** Rank people by how much mass of the kind you care about they can reach in the fewest hops, not by their total mass. On today's data, the highest-leverage public connectors toward owner-run SMEs are on association boards (EMA, BusinessNZ and the regions). The highest-leverage connectors toward AI-direction mass are on the Tech NZ and AI Forum boards. Use `data/nz/predicted-edges.csv` only as a list of "one introduction away" pairs, never as a fact about a relationship.

## Prediction layer

The method is Adamic-Adar over the person co-affiliation projection: two people are linked if they share a board or a leadership role. A candidate pair is two people not on any common organisation who share one or more colleagues. Score = AA x (0.6 + 0.4 x cosine similarity of their direction mix). To stop one board pair flooding the list, I kept at most 1 prediction per organisation-pair pattern and 2 per person. The top 50 are in `data/nz/predicted-edges.csv`, with the intermediaries and boards spelled out. They show as dashed pink lines when toggled on. **These are statistical predictions of likely future co-appointment or acquaintance. They are not facts, and they were not validated against history in v1.** A backtest is in the roadmap.

## What is UNMEASURED

- The size of 65 organisations in the original run: mostly Crown companies and entities, councils, associations, private firms and the NZ arms of overseas vendors. In the published files the listed companies and KiwiSaver providers are also marked UNMEASURED (136 in all), because their figures are not redistributed. The full list is at the end of `data/nz/tables.md`, and in `data/nz/nodes.csv` under `mass_status`.
- The boards of the KiwiSaver providers, Datacom, Woolworths NZ and other large private groups, all of Zespri's board, and all of Foodstuffs NI's board.
- Board-seat counts outside this map. A person's derived mass counts only the roles in this dataset, not their full portfolio.
- Family and partner ties: none were reported in the sources, so none are included.
- Foreign currency: Xero's market cap was in AUD and was not converted (the RBNZ rate page returned 403).
- Junction's mass: Junction is private and its figures are not public.

## Limits

- **Identity.** People are matched by normalised name across sources, not by Companies Office director IDs. 71 people were merged across 2 or more source pages (marked `identity_basis` and confidence medium). I kept known collisions apart: Tim Brown of Icehouse and Allbirds is a separate node from the Tim Brown on Crown infrastructure boards, and "Greg" and "Gregory" Tomlinson stay separate. Some merges could still be wrong, for example common names like Paul Reid.
- **Mass mixes measures.** Market cap, AUM and revenue are different quantities on one log scale. Capital pools also own the listed companies, so mass is double-counted across layers.
- **Direction** is my classification, not an official one.
- **Coverage.** Coverage is the NZX top 60, the Treasury Crown list, and a hand-picked set of funds, VCs and associations. It leaves out local-government CCOs beyond the handful included, iwi and Māori economic entities (a large, important mass this slice does not cover), private groups, unions and media owners.
- **Freshness.** Board pages are as of 2 Dec 2026. Some financial figures are older: Foodstuffs FY24, Icehouse FUM Jan 2025, SME statistics 2019.
- **Search index.** Some pages were read through the Exa search index rather than fetched directly. Those are noted in the source table.
