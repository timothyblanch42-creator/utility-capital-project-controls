"""Educational scenario model. All inputs are fictional, not utility estimates."""
import csv
from pathlib import Path
ROOT = Path(__file__).resolve().parent

def pv_factor(rate, years):
    if years <= 0 or rate <= -1: raise ValueError('Invalid horizon or rate')
    return sum((1+rate)**-t for t in range(1, years+1))

def evaluate(row, rate=.06, years=20, cap_multiplier=1, energy_multiplier=1):
    n=int(row['customers']); cap=float(row['capital_usd'])*cap_multiplier
    system=float(row['annual_system_cost_usd']); energy=float(row['annual_customer_energy_usd'])*energy_multiplier
    emissions=float(row['annual_emissions_tco2e'])
    if n<=0 or min(cap,system,energy,emissions)<0: raise ValueError('Invalid scenario inputs')
    factor=pv_factor(rate,years)
    return dict(option=row['option'],discount_rate=rate,years=years,capital_multiplier=cap_multiplier,energy_multiplier=energy_multiplier,capital_usd=round(cap,2),system_pv_cost_usd=round(cap+system*factor,2),customer_energy_pv_usd=round(energy*factor,2),combined_pv_cost_usd=round(cap+(system+energy)*factor,2),annual_energy_per_customer_usd=round(energy/n,2),lifetime_emissions_tco2e=round(emissions*years,2),feasibility=row['feasibility'])

def main():
    with (ROOT/'data/scenarios.csv').open() as f: rows=list(csv.DictReader(f))
    results=[evaluate(r,rate,20,cap,energy) for rate in (.04,.06,.08) for cap in (.8,1,1.2) for energy in (.8,1,1.2) for r in rows]
    base=[r for r in results if r['discount_rate']==.06 and r['capital_multiplier']==1 and r['energy_multiplier']==1]
    for name,records in [('sensitivity',results),('base_case',base)]:
        with (ROOT/f'outputs/{name}.csv').open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=records[0].keys());w.writeheader();w.writerows(records)
    for r in base: print(r['option'],r['combined_pv_cost_usd'],r['lifetime_emissions_tco2e'])
if __name__=='__main__': main()
