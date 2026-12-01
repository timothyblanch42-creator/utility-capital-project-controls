# Integrated Energy Planning | Non-Pipeline Alternatives

**SIMULATED DATA. Educational portfolio prototype prepared for Timothy Blanch. Not a utility-approved tool or engineering recommendation.**

## Business question
Compare three hypothetical ways to serve the same 100 customers over 20 years: cast-iron gas main replacement, targeted electrification, and networked geothermal. This is a companion to the existing Version 7 urban open-cut estimator. The gas capital input here is a new illustrative placeholder, not an extracted result from V7.

## Run
Python 3.10+; no external dependencies.

```sh
python model.py
python -m unittest discover -s tests -v
```

Edit `data/scenarios.csv` to change assumptions. The model exports a base case and 81 sensitivity rows for Power BI or Excel. Rates are 4%, 6%, 8%; capital and customer energy costs vary independently from 80% to 120% of base values (common shocks across options). All dollars are constant illustrative dollars; annual costs are paid at year end. No escalation or terminal value is included.

## Base case (6%, 20 years)
| Option | Combined discounted cost | 20-year emissions (tCO2e) |
|---|---:|---:|
| Gas replacement | $4.866M | 8,400 |
| Targeted electrification | $5.222M | 3,800 |
| Networked geothermal | $6.435M | 2,200 |

Targeted electrification costs about $356k more in combined discounted costs and avoids 4,600 hypothetical tonnes of emissions relative to gas replacement. Geothermal costs about $1.569M more and avoids 6,200 tonnes. These are scenario outputs, not real-world forecasts. Gas is cheapest under base assumptions, but no option is approved or deemed feasible.

## Methodology and gates
Present cost = upfront capital + discounted annual costs. System and customer energy costs are reported separately; combined cost is an illustrative accounting boundary, not a formal societal or regulatory benefit-cost test. Customer annual energy expense is not a full bill or affordability measure. Assumed emissions are constant and operational only; no embodied carbon or grid evolution is modeled. Costs exclude incentives, financing, taxes, residual values, major equipment replacements and customer conversion costs unless embedded in the illustrative inputs. All options require engineering, safety, reliability, peak-load, customer participation, electric capacity, land/access and regulatory review before any investment recommendation. Do not use this tool to defer a required safety intervention.

## Dashboard
Import outputs/base_case.csv and outputs/sensitivity.csv into Power BI. Use option, rate and multipliers as slicers; plot system PV, customer energy PV, combined PV and emissions. Do not sum alternative scenarios as if they were simultaneous investments. See queries.sql for comparison examples. No PBIX is supplied.

## Portfolio use
Review, run, modify and explain the model before representing it as your own work. Disclose AI assistance as appropriate. Do not upload confidential employer materials.
