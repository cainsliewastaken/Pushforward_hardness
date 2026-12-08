# KG3. The root test's error at edge and solver points is not validated (open)
Area: setup

The "2–9%" (orders 24 vs 32) is the drift at the seven stage-1a points (F10/F12; 9.3% at `ceiling`), not a bound. Convention: 1a uses $(\hat\rho_{24}-\hat\rho_{32})/\hat\rho_{24}$; gaps below use $\hat\rho_{24}/\hat\rho_{32}-1$ (F18's 12.5% is 11.1% on 1a's; 1a's 9.3% is 10.2% on this one). At edge and solver points: F18 end points 1.1% / 4.5% / 12.5% / 6.0%; F19's $d_{(1)}$ 2.3%; F20's corners 5.0–11.8%. A theory note (`active/audits/check_theory.md` n3, not merged) expects $\{\hat\rho_{32}>1\}$ to reach a few percent past R at the edge (up to about 3–10% in step size). So a "lowest found in the region" may lie outside R and is not a guaranteed lower bound on the attainable decrease inside R.
