# ACCCA Salary Survey 2024-25: administrator pay comparison (admin-pay.html)

Source: ACCCA Salary Survey 2024-25, single-college and multi-college district workbooks
(https://accca.org/benefits/accca-salary-survey/).

- `parse.py` reads both workbooks (column D, "Maximum Annual Salary", without doctorate or longevity).
- Survey summary rows (Minimum/Median/Mean/Maximum) are removed.
- `accca_2024_25_admin_salaries.csv` maps 21 multi-college positions to their single-college
  equivalents. Single-college CEO is the comparator for both chancellor and college president;
  single-college CBO for both the district vice chancellor and the college VP of admin services.
- The page computes medians and ranks in the browser from the embedded rows. Default comparison is all responding districts (multi + single pooled); a filter switches to multi-college or single-college only.

Built December 2, 2026.
