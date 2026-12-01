# PRF world model

> Code is MIT licensed. Data files carry the licences of their sources. See [DATA-SOURCES.md](DATA-SOURCES.md) before you reuse any data.

An open map of where mass sits in society, where it points, and who connects it.

- Live 3D map: https://prf-world-model.vercel.app (New Zealand slice: https://prf-world-model.vercel.app/nz.html)
- Repository: https://github.com/JunctionAI/prf-world-model

## The idea

PRF stands for Probability Reality Field. The reference is [probabilityfields.org](https://probabilityfields.org).

- Reality is probability under constraint.
- **Mass** is a structure's effective capacity to make outcomes real.
- **Direction** is where that mass is applied.
- Mass × Direction gives movement.
- **Forward** is coherence, contact with reality, and compounding.
- **Drag** is fragmentation, self-deception and noise.
- More mass amplifies whatever direction it already has, including a wrong one.

This model maps the networks that cut through the physical layer: capital, organisations and their company layers, the people who govern them, and the sourced connections between them. The aim is to see where mass is and where it points, and to predict ties and moves. Predictions are always kept separate from facts and labelled.

This is a joint project. Junction, a New Zealand AI company, started it for a group of collaborators. Anyone can add to it.

## What is in the repo now

Snapshot built 2 December 2026.

| Part | Where | Size |
|---|---|---|
| New Zealand slice | `data/nz/` | 742 nodes (592 people, 144 organisations, 6 gap nodes), 791 sourced edges, 50 predicted ties |
| Global seed | `data/seed/global/` | 2,950 nodes, 2,897 sourced edges, 913 anchors |
| Merged world | `data/world/` | 3,692 nodes, 3,688 sourced edges, 50 predicted ties, over 50 countries |

The global seed holds 951 companies, 119 capital pools, 20 states (the G20 members and the EU), 19 central banks and other government bodies, and 1,841 people. Its edges are 1,678 board seats, 517 executive roles, 659 ownership links and 43 head of state or government links.

The merged world holds 2,433 people, 1,054 companies, 140 capital pools, 28 government bodies, 20 states, 8 networks, 3 holding structures and 6 gap nodes.

Other parts:

- `viz/NZ-SOCIETY-MAP-3D.html`: the 3D map of the NZ slice.
- `viz/WORLD-MAP-3D.html`: the 3D map of the merged world. Filter by country, type, direction and mass. Search for a node. Find the shortest sourced path between any two nodes. Predictions are a separate layer you can switch on. The same map is hosted at https://prf-world-model.vercel.app
- `global/GLOBAL-PLAN.md`: the plan for taking the model to global scale, with a small proof in `global/proof/`.
- `docs/WORLD-MODEL-SCHEMA.md`: the schema every folder follows.
- `docs/NZ-SOCIETY-MAP.md` and `docs/NZ-ROADMAP.md`: the write-up of the NZ slice and what comes next for it.
- `data/contrib/`: where contributions go.
- `scripts/`: the builders and the validator. See `scripts/README.md`.

## Quick start

You need Python 3. The global seed build, the validator and the world build use only the standard library. Rebuilding the NZ slice also needs the NetworkX package. You can skip that step, because the NZ files are already in the repo.

To explore, open `viz/WORLD-MAP-3D.html` in a browser. Nothing else is needed. The 3D view loads its libraries from a CDN. Offline, it falls back to a flat view that still filters and finds paths.

To rebuild, run these from the repo root, in this order:

```sh
PRF_PRESERVE_NZ_CSV=1 python3 scripts/build.py   # NZ slice (needs networkx; optional)
python3 scripts/seed/build_seed.py               # global seed from cached Wikidata results
python3 scripts/validate.py                      # check every input folder
python3 scripts/build_world.py                   # merge and write data/world/ and the world map
```

All four use cached inputs and make no network calls. Leave `PRF_LOCAL_DIR` unset.

## Add a country or a source

1. Make a folder: `data/contrib/<country-or-topic>/`.
2. Copy the header-only `nodes.csv` or `edges.csv` from `data/contrib/_template/`. A folder can hold nodes, edges or both.
3. Add your rows. Every row needs a source URL you opened, a date and a confidence.
4. Run `python3 scripts/validate.py`. Fix anything it reports.
5. Run `python3 scripts/build_world.py`, then open the world map and look for your rows.
6. Send a pull request.

The rules are in [CONTRIBUTING.md](CONTRIBUTING.md). The column details are in [data/contrib/README.md](data/contrib/README.md).

## Known gaps

Read the map with these in mind.

- **Mass is sparse for many anchors.** Only 244 of the 913 global anchors have a measured mass. 627 anchor companies and 23 anchor capital pools are UNMEASURED.
- **Some Wikidata values are stale.** 92 anchors carry a mass value that is old or undated. These rows are kept, flagged, and given low confidence. 128 company market caps and 76 net worth figures come straight from Wikidata and have not all been checked against a primary source.
- **Asia is under-covered.** 512 of the 913 anchors are in the US. Japan has 13, China 5, South Korea 5, Singapore 4, Indonesia 4 and India 3. Africa has fewer than ten anchors in total.
- **No revenue channel yet.** Company mass is market cap where known. Revenue is not loaded for the global seed.
- **NZ market caps are not redistributed.** NZX market data is licence-restricted, so 60 NZX companies show UNMEASURED and link to the source instead. The same applies to KiwiSaver provider assets.
- **People's mass is DERIVED and crude.** It is a sum of role weight × organisation score. It says how much organisational mass a person's public roles touch. It does not measure the person. An unmeasured organisation scores a flat 0.5, so sparse mass upstream distorts the people ranking.
- **Board lists need dating.** Wikidata role statements with an end date are dropped, but a missing end date does not prove a role is current.
- **A few currencies have no FX rate.** 8 entities keep their native value and have no USD score.
- **Predictions cover NZ only.** The 50 predicted ties come from the NZ slice. No backtest has been run yet, so there is no hit rate.

## Licences

- **Code:** MIT. See [LICENSE](LICENSE).
- **Data:** each source keeps its own licence or terms. See [DATA-SOURCES.md](DATA-SOURCES.md) for the list, the attribution required, and what was left out and why.

## Guardrails

- Public roles only. A person appears because of a public role, with a source.
- No contact details, home addresses or birth dates.
- No family or partner ties, unless a primary public source reports the tie in a public-role context.
- Every fact has a source URL and a date. Unknown values say UNMEASURED.
- Predictions live in their own files and are always labelled as predictions.
- The map is for understanding and for reaching people through their public roles. It is not for watching private lives.
