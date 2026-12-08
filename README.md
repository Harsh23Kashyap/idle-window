# Idle Window

A saved-schedule comparison tool for conditional power management between buffered inference requests, connected to the HyVox paper by Addy, Calle Ortiz, Shenoy and Nguyen. It uses reported idle power, exact rational arithmetic and explicitly hypothetical transition bounds. It does not execute an audio model or validate physical chip savings.

The conservative rule certifies sleep on 2,398 / 9,216 authored intervals, with no energy or timing violation among 38,368 parameter-corner checks. It trails the equally informed midpoint oracle in 236 / 1,152 contexts. See FINDINGS.md for controls, limits and negative cases.

Live application: https://harsh23kashyap.github.io/idle-window/

See QUALITY.md for observed browser checks and manual gaps; SOURCE_LEDGER.md for exact source coverage.

## Reproduce

Python 3.14, standard library only. Node is needed only for the JavaScript syntax check. No dataset, model download, GPU, API key or external runtime dependency.

```
python study/run.py --out replay
python study/summarize.py --out replay
python study/check.py --out replay
python study/preflight.py
python study/compare.py results replay
python study/build_site.py
python -m http.server 62639 --bind 127.0.0.1 --directory site
```

Each output directory must be new. Do not overwrite the original scientific results. The checker verifies the prospective input seal. `results` contains 1,152 complete cases plus index, summary, periodic accounting and utility counts. `study/summarize.py` generates the descriptive utility report after the primary producer. The two policy classes use different information and delay budgets; read the protocol before comparing them.

## Application

Filter saved contexts, compare five policies, inspect eight idle intervals, and export the selected case as JSON or a policy's eight rows as CSV. All results replay saved calculations. The exported JSON wrapper includes the selection and the original case-file hash; its own whole-file hash differs.

The paper PDF, web acquisitions, restricted links, correspondence and local execution history are excluded from publication. The original paper is linked, not redistributed. This is an independent companion and not an official UMass or lab website.
