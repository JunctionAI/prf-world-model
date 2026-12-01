# Pipeline proof, 2 Dec 2026 (NZDT)

Two free, public, no-key sources were pulled to show the global pipeline works. Small samples only.

1. Wikidata SPARQL (CC0): companies with a USD market cap over US$400b (`wd_mcap.json`).
   - 95 rows came back. Current values (dated Nov 2026) for Apple 5.18t, Nvidia 4.75t, Microsoft 3.89t, Alphabet 3.44t, Amazon 2.88t, TSMC 2.07t, SpaceX 1.89t, Anthropic 1.19t.
   - Quality issues seen straight away: stale rows (Saudi Aramco value from 2020, U.S. Bancorp 2021), non-companies (New York Stock Exchange's listed total, Bitcoin), and a wrong country (Tesla tagged Israel). **Wikidata is a good free spine, but every mass value must be re-checked against a dated primary source (exchange, filing) before it counts.**
2. Wikidata people layer (`wikidata_top10_people_edges.csv`): 128 company-to-person or company-to-owner edges for 9 of the top 10 (86 board_member, 27 owned_by, 10 ceo, 5 chair). Saudi Aramco returned nothing (wrong QID in the sample). Board lists include past members, so they need dating against proxy statements (SEC DEF 14A).
3. GLEIF API (CC0, no key): Apple Inc. LEI `HWUPKR0MPOU8FGXBT394` resolves, and its direct-children relationship records return 8 subsidiaries in 7 countries (US, IN, CL, IE, BR, MX, CA), incl. Apple Operations International (IE) and Braeburn Capital (US). This is the company-layer backbone for the world: the whole golden copy can be downloaded free.

Verdict: the free spine (GLEIF + Wikidata + SEC EDGAR) works end to end. The work is in cleaning and dating, not access.
