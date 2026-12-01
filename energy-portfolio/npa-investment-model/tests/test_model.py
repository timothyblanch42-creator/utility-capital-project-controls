import unittest
from model import pv_factor,evaluate
class ModelTests(unittest.TestCase):
    def test_zero_rate(self): self.assertEqual(pv_factor(0,20),20)
    def test_discount(self): self.assertAlmostEqual(pv_factor(.06,20),(1-1.06**-20)/.06)
    def test_cost(self):
        r=dict(option='test',customers=10,capital_usd=100,annual_system_cost_usd=10,annual_customer_energy_usd=20,annual_emissions_tco2e=3,feasibility='unverified')
        x=evaluate(r,0,2);self.assertEqual(x['combined_pv_cost_usd'],160);self.assertEqual(x['lifetime_emissions_tco2e'],6)
        self.assertGreater(evaluate(r,0,2,1.2)['combined_pv_cost_usd'],160)
    def test_invalid(self):
        with self.assertRaises(ValueError): pv_factor(.06,0)
if __name__=='__main__': unittest.main()
