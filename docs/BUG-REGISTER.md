# Bug Register

This document summarizes tester-observed behavior. The consolidated [Week 2 Excel workbook](../SauceDemo_Manual_Testing_Week2_FINAL_REVIEWED_2026-12-26.xlsx) is the detailed source for environments, preconditions, steps, expected/actual results, severity, priority, and evidence references.

| ID | Title | Severity | Priority | Status | Evidence |
|---|---|---:|---:|---|---|
| BUG-001 | All six product cards display the same incorrect dog image with `problem_user`. | Medium | P2 | Confirmed – reproduced | Screenshot in repository root |
| BUG-002 | Reset App State clears the cart but leaves the product button as `Remove` until refresh. | Low | P3 | Confirmed – 2/2 | Screenshots in handoff package |
| BUG-003 | Checkout allows completing an order with an empty cart. | Provisional Medium | Provisional P2 | Observed – pending business-rule validation | Completed-order screenshot embedded in Week 2 workbook; expected business rule not confirmed |
| BUG-004 | Last Name field does not accept keyboard input with `problem_user` and `error_user`. | Medium | P2 | Reproduced – account scope reported by tester | Three stills and MP4 in handoff package |
| BUG-005 | Checkout button is missing from the cart for `visual_user` when a product is present. | High | P2 | Confirmed – controlled comparison | `visual_user` and `standard_user` comparison screenshots embedded in Week 2 workbook |
| BUG-006 | Third product cannot be added with `problem_user` after two products are added. | Medium | P2 | Reproduced – 2/2 | Products and Cart screenshots embedded in Week 2 workbook |
| BUG-007 | Finish action does not complete checkout for `error_user` after Overview is reached. | High | P2 | Recording supplied – attempt count not separately recorded | Recording and still in handoff package |

## Key Findings

### BUG-001 — Product Image Mapping

All six product cards displayed the same dog image for `problem_user`. The tester confirmed product names, descriptions, prices, and Add to Cart behavior were correct. The image mismatch was not observed with `standard_user`.

### BUG-002 — Reset App State UI State

After adding Sauce Labs Bike Light and selecting Reset App State, the cart was empty but the product button remained `Remove`. A page refresh restored `Add to cart`. Reproduced in 2 of 2 attempts.

### BUG-003 — Empty Cart Checkout

The tester completed checkout with an empty cart, Item Total $0.00, Tax $0.00, and Total $0.00. The completed-order screenshot is embedded in the Week 2 workbook. The expected business rule has not been established, so this remains observed behavior rather than a confirmed defect. The Overview screenshot is not available as a separate evidence file.

### BUG-004 — Last Name Input

With `problem_user` and `error_user`, Last Name did not accept keyboard input, including after mouse focus and Tab navigation. First Name and Postal Code accepted input. `standard_user` accepted Last Name input in comparison. Preserve the two different observed Continue outcomes: one attempt showed “Error: Last Name is required”; the supplied recording showed Overview reached with Last Name blank.

### BUG-005 — Missing Checkout Action

With `visual_user`, the cart was initially empty. After manually adding Sauce Labs Backpack, Your Cart showed QTY 1 and a cart badge of 1, but Checkout was missing. It remained missing after remove/re-add. In the controlled comparison, Checkout was visible with `standard_user`. The comparison screenshots are embedded in the Week 2 workbook.

### BUG-006 — Third Product Not Added

With `problem_user`, Backpack and Bike Light were added, but Bolt T-Shirt was not added and its button remained `Add to cart`. The cart badge remained 2 and the cart contained only the first two products. The behavior was reproduced in 2 of 2 controlled attempts. Severity and priority are recorded as Medium/P2 in the Week 2 workbook.

### BUG-007 — Finish Does Not Complete

In the supplied `error_user` recording, Continue reached Checkout: Overview while Last Name remained blank. Clicking Finish did not show Checkout: Complete. This is separate from BUG-004 because it describes the Finish-stage outcome. The exact reproduction count was not separately recorded.

## Severity vs Priority

Severity describes impact; priority describes urgency. Current values are tester assessments. BUG-003 values are provisional pending confirmation of the empty-cart business rule. BUG-007's reproduction count remains unspecified; do not infer a count from the recording.
