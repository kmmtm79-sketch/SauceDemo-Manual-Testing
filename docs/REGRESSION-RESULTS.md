# Regression Test Results

The workbook contains 10 regression scenarios. The current recorded baseline outcomes are:

| Test ID | Scenario | Account | Result | Linked issue |
|---|---|---|---|---|
| REG-001 | Login and open product inventory | `standard_user` | Passed | Core flow |
| REG-002 | Product image mapping | `problem_user` | Failed – same image repeated | BUG-001 |
| REG-003 | Add three different products | `problem_user` | Failed – third item did not add; reproduced 2/2 | BUG-006 |
| REG-004 | Remove item and verify cart count | `standard_user` | Passed – limited scope | Core flow |
| REG-005 | Reset App State updates cart and product controls | `standard_user` | Passed in the recorded regression run; see reconciliation note below | BUG-002 |
| REG-006 | Last Name accepts input | `problem_user` | Failed | BUG-004 |
| REG-007 | error_user checkout input and completion | `error_user` / `standard_user` | Failed for `error_user`; comparison passed for `standard_user` | BUG-004 / BUG-007 |
| REG-008 | Checkout action available from a populated cart | `visual_user` | Failed – Checkout missing; controlled comparison showed Checkout for `standard_user` | BUG-005 |
| REG-009 | Complete a valid standard checkout | `standard_user` | Passed | Core flow |
| REG-010 | Empty-cart checkout rule | `standard_user` | Pending requirement – checkout completed at $0.00, but expected business rule is unconfirmed | BUG-003 |

## Result Distribution

- Passed: 3
- Passed – limited scope: 1
- Failed: 5
- Pending requirement: 1
- Not run: 0

## Reconciliation Note

The workbook's recorded REG-005 result is Passed, while BUG-002 is separately documented as reproduced in 2 of 2 attempts. These records appear inconsistent for the Reset App State/product-button behavior. The baseline count above preserves the workbook's recorded status rather than silently changing it. REG-005 should be rerun and its result reconciled before presenting the regression baseline as fully consistent.

REG-003 and REG-008 descriptions now include the latest controlled observations. REG-010 remains Pending Requirement despite the observed $0.00 completion; confirm the accepted empty-cart business rule before assigning Pass or Fail.

## Interpretation

These results describe observed application behavior and form a **pre-fix baseline**. A Failed test means the expected behavior was not met during the recorded execution; it does not mean a code fix was tested and rejected. REG-004 was executed with one cart item; the two-item remaining-item condition was not exercised.

No corrected build was provided. Formal post-fix retesting remains outstanding.

## Retesting After Fixes

When a corrected build is available, rerun every failed scenario and the linked core-flow checks. Record the build/version, execution date, tester, actual result, and evidence. Do not change a result to Passed based on a proposed fix alone.
