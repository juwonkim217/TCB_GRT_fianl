# TCB–GRT 교육용 Research Lab v4.0

Educational Thermocompression Bonding (TCB) and Gate Resistance Thermometry (GRT) digital-twin simulator for GaN-on-Si CMOS integration.

## Run

Download `TCB_GRT_Final_v4.0.html` and open it with Chrome or Edge. The standalone HTML embeds Plotly and CAD meshes; a 2D fallback is available without WebGL.

## Features

- Contact-based bonding-head force model; separate heater/sample temperatures; bonding, cooling, probe-access interlocks; process CSV export.
- Full lookup of **27 precomputed FEA cases** (temperature × force × dwell time), with variable-wise comparisons, displacement, stress and warpage indicators. **No new FEA is solved in-browser**.
- GRT Thermal Lab: modeled temperature calibration at 50, 75, 100 and 125°C, self-heating power sweep and effective thermal-resistance estimation.
- **GRT Regression Lab**: paste two-column T–Rg and P–Rg series for samples A and B (at least 3 points each); OLS slope, R², thermal resistance, width normalization, ΔT and CSV export. Synthetic example data are explicitly labeled as such.
- An assumed correction k may be multiplied, divided or omitted for each series. The k = W/(W + 38 µm) correction is hypothetical, not experimentally validated.

## Suggested walkthrough

1. Set temperature 300°C, force 30 N, dwell 5 s, effective contact area 100 mm².
2. Run the process and check heater/sample temperatures, head contact and force, cooling and probe-access logic.
3. Export the process CSV.
4. In GRT Thermal Lab choose gate width 100 µm and run Calibration → Power sweep → Rth extraction.
5. In FEA compare force 10/30/50 N while holding temperature and time fixed.
6. In Regression Lab load a synthetic example or paste your own authorized experimental measurements, then analyze and export CSV.

## Files

- `TCB_GRT_Final_v4.0.html`: standalone simulator
- `analysis/3D_FEA_27_cases.csv`: precomputed specimen-analysis results
- `cad/TCB_GRT_3D_CAD_Assembly.step`: CAD geometry
- `validation/test_v4.py`: Playwright/Chromium browser test
- `validation/test_results_v4.json`: 23 prior successful checks
- `validation/preview_regression.png`: UI screenshot
- `CHANGELOG.md`: project updates

## Validation

The 23 checks reported in `validation/test_results_v4.json` passed in a Chromium + Playwright environment with WebGL disabled, by loading the HTML into a browser page. This does **not** verify real 3D rendering, hardware actuation or experimental measurement. The included test script uses `/usr/bin/chromium` and may need path changes on Windows.

## Physical assumptions and limitations

- Educational control/thermal/mechanical model only, **not** connected to actual heater, load cell, machine or GRT instrumentation.
- The built-in calibration and power-sweep resistance values are **synthetic reconstructions using regression coefficients from a separate HEMT dataset**, not measurements on the simulated bonded specimen.
- Effective Rth = (dRg/dP)/(dRg/dT) assumes consistent corrections and linearity and does not equal the maximum channel temperature.
- The precomputed FEA results describe a simplified bilayer specimen, not a full machine/contact/bond-layer analysis; mesh convergence and residual warpage require further validation.
- Demonstration interlocks and timing are **not certified operational limits**.
- Verify laboratory permissions before publishing nonpublic experimental datasets or research files.

## Video

Add the final narrated demonstration video URL here once available.
