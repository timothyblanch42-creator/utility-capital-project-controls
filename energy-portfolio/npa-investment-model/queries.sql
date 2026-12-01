-- Import outputs/base_case.csv as base_case and outputs/sensitivity.csv as sensitivity.
-- Column "option" is quoted because OPTION is a reserved word in T-SQL. CAST guards against text imports sorting alphabetically.
SELECT "option", combined_pv_cost_usd, lifetime_emissions_tco2e
FROM base_case ORDER BY CAST(combined_pv_cost_usd AS REAL);
SELECT discount_rate, capital_multiplier, energy_multiplier, "option", combined_pv_cost_usd
FROM (SELECT *, RANK() OVER (PARTITION BY discount_rate, capital_multiplier, energy_multiplier ORDER BY CAST(combined_pv_cost_usd AS REAL)) AS cost_rank FROM sensitivity) ranked
WHERE cost_rank=1;
