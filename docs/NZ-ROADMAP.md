# Roadmap: from slice 1 to a living PRF world model

## Next data sources (in order of value per hour)

1. **NZ Companies Office bulk data and API.** This gives director and shareholder records keyed by company number and person, which replaces name matching (the biggest limit in v1). The register blocked scripted requests (HTTP 500), so this needs the official API key from the MBIE developer portal, which a maintainer has to request. It also unlocks private companies: the owner-run SME layer.
2. **NZX filings.** Annual reports (director disclosures list each director's other boards), substantial product holder notices (`owns_pct`, with dates), and director dealing notices.
3. **Crown and public appointments.** The Treasury list (done), plus the Cabinet Appointments and Honours lists, the Public Service Commission's list of Crown entity boards, ministerial appointment press releases on beehive.govt.nz, and OIA releases of board appointment papers for history.
4. **Capital pools.** KiwiSaver provider boards and fund updates (Disclose register), NZ Super Fund and ACC holdings disclosures (`owns_pct`, `invests_in`), and NZGCP and Elevate portfolio managers.
5. **Large private and Māori economy groups.** Annual reports from iwi post-settlement entities, Te Ohu Kaimoana, co-operatives (Foodstuffs NI and SI, Zespri and Fonterra boards in full), and Datacom, Woolworths NZ and similar.
6. **Associations.** Full board lists for the Auckland Business Chamber (blocked, 403), regional chambers and Tech NZ communities, as on-ramps into the SME layer.
7. **Overseas equivalents.** Companies House (UK: officers, PSC), ASIC and ASX (AU), SEC EDGAR (US). Start with the boards NZ directors also sit on.
8. **An FX table.** Dated central bank rates, to normalise mass across currencies. A first version is in `scripts/fx.json`.

## How it becomes a living model (weekly refresh)

- **Schedule:** once a week, at a fixed time.
- **Fetch:** re-pull the NZX market page and board pages for the tracked companies, the Treasury directors list, and the association pages. Fetch slowly (6 s between NZX pages) to avoid rate limits. Market caps are used for ranking only and are not written to the published files, because NZX's terms restrict redistribution.
- **Diff:** compare against last week's `data/nz/edges.csv`.
  - New edges become events (an appointment, a resignation, or a change in a stake).
  - Store the snapshots as `edges-YYYY-MM-DD.csv`, so the model has time, which a world model needs.
- **Score the predictions:** any of last week's `data/nz/predicted-edges.csv` pairs that became real is a hit. Track precision@50 over time and tune the weights (Adamic-Adar against direction alignment) on the hits. Add a backtest on the Treasury start dates already in the data.
- **Recompute:** mass, direction, the connectors, the gaps and the shortest on-ramp paths. Flag any gap that closes or opens.
- **Publish:** rebuild the 3D view (`viz/NZ-SOCIETY-MAP-3D.html`) and a one-page "what changed this week".
- **Database (proposed, not done):** load the schema into three tables (entities, edges and predicted edges) with `as_of` on every row, so the model can answer queries such as "who is one introduction away from X".

## Model upgrades after the data

- Add a time dimension (tenure, joins and exits) and learn which ties predict the next appointment.
- Model direction as a vector mix per node, not a single label. Add a stated thesis from annual reports (e.g. AI mentions in the chair's letter) as a measurable direction signal.
- Add a capital-flow layer (dividends from the SOEs and mixed-ownership companies to the Crown, KiwiSaver flows into venture), so the allocation question ("where mass is, where direction is missing") can be asked with flows, not just stocks.
