# v4.0

- Expanded FEA lookup from 7 selected cases to the complete 27 precomputed cases with comparative slices.
- Added warpage peak-to-valley and mean von Mises stress indicators.
- Added an adjustable hypothetical comparison-device thermal-resistance multiplier.
- Added a separate GRT Regression Lab with T–Rg / P–Rg data input, validation, correction options, A/B comparison, regression graphs, and CSV export.
- Retained the CAD, process model and GRT demonstration model. **No new FEA or experimental GRT measurements were performed.**

# v3.0

- Contact-based force approximation `F = k_eff × δ`, zero load before tip/sample contact, effective pressure display.
- Separated heater warm-up from sample heating upon contact and added distinct temperature histories.
- Added process CSV export for temperature, force and contact state.
- Included existing 10/30/50 N FEA points (not new solves).
- Added a modeled 50 → 75 → 100 → 125°C GRT calibration ramp with sample recording, regression and CSV export.
- Browser tests passed in the documented environment; WebGL rendering and physical hardware were not validated.

# Further validation needed

- CAD clearance/contact geometry and probe pad position
- Identification of thermal capacitance, contact resistance and mechanical stiffness parameters
- Experimental GRT calibration and correction validation
- FEA mesh convergence and actual bonding layers
- 3D WebGL tests on end-user Chrome/Edge
