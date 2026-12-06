# Budget baseline revenue aggregation

`budget_baseline.csv` uses four revenue categories. Its `Other revenues` column
includes customs duties as well as excise taxes, estate and gift taxes, Federal
Reserve remittances, and miscellaneous fees. This broader aggregation is required
because `bfm/data_management.py` sums only those four categories into total revenue.
The revenue-change rules, including the separate CUSTOMS rule, are not modified.

Correction source: CBO February 2026 revenue detail, `rev_customs`, FY2025–FY2036:
https://github.com/US-CBO/cbo-data/blob/c22d416f24055a05cbdf0b49dde4b99f66be66e2/data/budget/revenue_detail/annual_fy_2026-02.csv

The prior values excluded customs. Added amounts (billions USD, rounded to the
input's two-decimal precision): 2025 194.87; 2026 418.39; 2027 421.10; 2028 423.59;
2029 417.46; 2030 412.43; 2031 405.24; 2032 389.31; 2033 382.31; 2034 381.59;
2035 390.10; 2036 402.36.

The sum of individual rounded inputs may differ slightly from independently
rounded published totals. The regression test checks reconciliation with the
primary and total deficits already present in this file, allowing only the
rounding tolerance (0.03/0.04 billion), not a missing revenue category.

Run: `python -m unittest discover -s tests -v`.

Correction and validation: Xamit Kadirbekov (GERO), with AI assistance.
