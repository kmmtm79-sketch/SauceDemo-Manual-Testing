# Regression Test Results

The workbook contains 10 regression scenarios. The current recorded outcomes are:

| Test ID | Scenario | Account | Result | Linked issue |
|---|---|---|---|---|
| REG-001 | Login and open product inventory | `standard_user` | Passed | Core flow |
| REG-002 | Product image mapping | `problem_user` | Failed – same image repeated | BUG-001 |
| REG-003 | Add three different products | `problem_user` | Failed – third item did not add | BUG-006 |
| REG-004 | Remove item and verify cart count | `standard_user` | Passed – limited scope | Core flow |
| REG-005 | Reset App State updates cart and product controls | `standard_user` | Passed in the recorded run | BUG-002 |
| REG-006 | Last Name accepts input | `problem_user` | Failed | BUG-004 |
| REG-007 | error_user checkout input and completion | `error_user` / `standard_user` | Failed for `error_user`; comparison passed for `standard_user` | BUG-004 / BUG-007 |
| REG-008 | Checkout action available from a populated cart | `visual_user` | Failed – Checkout missing | BUG-005 |
| REG-009 | Complete a valid standard checkout | `standard_user` | Passed | Core flow |
| REG-010 | Empty-cart checkout rule | `standard_user` | Pending requirement | BUG-003 |

## Result Distribution

- Passed: 3
- Passed – limited scope: 1
- Failed: 5
- Pending requirement: 1
- Not run: 0

## Interpretation

These results describe the current observed application behavior. A failed test means the expected behavior was not met during the recorded execution; it does not mean a code fix was tested and rejected. REG-004 was executed with one cart item; the two-item remaining-item condition was not exercised. REG-010 was executed twice and completed at $0.00; confirm the accepted empty-cart business rule before assigning Pass or Fail.

## Retesting After Fixes

When a corrected build is available, rerun every failed scenario and the linked core-flow checks. Record the build/version, execution date, tester, actual result, and evidence. Do not change a result to Passed based on a proposed fix alone.
