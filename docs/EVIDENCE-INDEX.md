# Evidence Index

This index distinguishes evidence embedded in the Week 2 Excel workbook from files retained in the separate handoff package. The workbook is available at the repository root: [Week 2 Excel Report](../SauceDemo_Manual_Testing_Week2_FINAL_REVIEWED_2026-12-26.xlsx).

| Evidence | Location | Supports |
|---|---|---|
| BUG-001 screenshot | Repository root: `problem_user_product_images.png` | Same dog image across all six product cards for `problem_user`. |
| BUG-002 screenshots | Separate handoff package | Inventory button remains `Remove` after Reset App State while cart is empty. |
| BUG-003 completed-order screenshot | Week 2 workbook, **Week 2 Evidence** sheet | Empty-cart checkout completion and $0.00 total. The separate Checkout: Overview screenshot is not available as an uploaded image file. |
| BUG-004 stills and recording | Separate handoff package | Last Name input failure and the recorded `error_user` checkout sequence. |
| BUG-005 comparison screenshots | Week 2 workbook, **Week 2 Evidence** sheet | Populated cart for `visual_user` with Checkout missing, compared with `standard_user` where Checkout is visible. |
| BUG-006 screenshots | Week 2 workbook, **Week 2 Evidence** sheet | Products page and cart showing only two products after the third-product add attempt. |
| BUG-007 recording and still | Separate handoff package | `error_user` reaches Overview with Last Name blank; Finish does not show Checkout: Complete. |

## Evidence Gaps and Notes

- BUG-003: the completed-order screenshot is available in the Week 2 workbook; a separate Overview screenshot is not available as an uploaded image file. The expected empty-cart business rule is still unconfirmed.
- BUG-007: the recording is available in the handoff package, but the exact reproduction count was not separately recorded.
- BUG-002 and BUG-004 supporting files remain in the separate handoff package rather than as individual repository files.
- The supplied screen recording is retained in the handoff package because of its size.

The Week 2 workbook contains the embedded visual evidence noted above. Do not describe evidence as a standalone repository file unless it has actually been added to the repository.
