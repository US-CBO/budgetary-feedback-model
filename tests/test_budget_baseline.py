"""Reconcile bundled revenue components with independently supplied deficits."""
import csv
from decimal import Decimal
from pathlib import Path
import unittest

class BudgetBaselineTests(unittest.TestCase):
    def test_revenues_reconcile_with_primary_and_total_deficits(self):
        path=Path(__file__).resolve().parents[1]/'input'/'budget_baseline.csv'
        checked=0
        with path.open(newline='') as f:
            for row in csv.DictReader(f):
                if not row['date']:
                    continue
                with self.subTest(date=row['date']):
                    value=lambda name: Decimal(row[name].replace(',',''))
                    revenues=sum(value(k) for k in ('Individual income taxes','Payroll taxes','Corporate income taxes','Other revenues'))
                    primary_outlays=value('Mandatory outlays')+value('Discretionary outlays')
                    # Inputs are individually rounded to 0.01 billion USD.
                    self.assertLessEqual(abs(revenues-primary_outlays-value('Primary deficit (-)')),Decimal('.03'))
                    self.assertLessEqual(abs(revenues-primary_outlays-value('Net interest outlays')-value('Total deficit (-)')),Decimal('.04'))
                    checked+=1
        self.assertEqual(checked,12)

if __name__=='__main__':
    unittest.main()
