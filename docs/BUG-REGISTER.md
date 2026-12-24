# Week 2 Bug Register

The Excel workbook and this register capture tester-observed behavior. Status labels distinguish reproduced behavior from defects whose expected requirement is not yet confirmed.

| ID | Title | Severity | Priority | Status |
|---|---|---|---|---|
| BUG-001 | All six product cards display the same incorrect dog image with `problem_user`. | Medium | P2 | Confirmed – reproduced |
| BUG-002 | Reset App State clears the cart but leaves a product button as `Remove` until refresh. | Low | P3 | Confirmed – reproduced 2/2 |
| BUG-003 | Checkout allows completing an order with an empty cart. | Provisional Medium | Provisional P2 | Needs validation |
| BUG-004 | Last Name field does not accept keyboard input with `problem_user` and `error_user`. | Medium | P2 | Reproduced – account scope reported by tester |
| BUG-005 | Checkout button is missing from the cart for `visual_user` when a product is present. | High | P2 | Confirmed – reproduced 2/2 |
| BUG-006 | Third product cannot be added with `problem_user` after two products are added. | Not assessed | Not assessed | Single observation – needs validation |
| BUG-007 | Finish action does not complete checkout for `error_user` after Overview is reached. | High | P2 | Reproduced – recording supplied; attempt count not recorded |

## Key Findings

### BUG-001 — Product Image Mapping

All six product cards displayed the same dog image for `problem_user`. The tester confirmed product names, descriptions, prices, and Add to Cart behavior were correct. The image mismatch was not observed with `standard_user`.

### BUG-002 — Reset App State UI State

After adding Sauce Labs Bike Light and selecting Reset App State, the cart was empty but the product button remained `Remove`. A page refresh restored `Add to cart`. Reproduced in 2 of 2 attempts.

### BUG-003 — Empty Cart Checkout

The tester completed checkout with an empty cart, Item Total $0.00, Tax $0.00, and Total $0.00 in two attempts. The expected business rule has not been established, so this is a reproduced behavior but not yet a confirmed defect.

### BUG-004 — Last Name Input

With `problem_user` and `error_user`, Last Name did not accept keyboard input, including after mouse focus and Tab navigation. First Name and Postal Code accepted input. `standard_user` accepted Last Name input in comparison. Preserve the two different observed Continue outcomes: one attempt showed “Error: Last Name is required”; the supplied recording showed Overview reached with Last Name blank.

### BUG-005 — Missing Checkout Action

With `visual_user`, the cart was initially empty. After manually adding Sauce Labs Backpack, Your Cart showed QTY 1 and a cart badge of 1, but Checkout was missing. It remained missing after remove/re-add. The tester confirmed Checkout was visible with `standard_user`. Reproduced 2/2 with `visual_user`.

### BUG-006 — Third Product Not Added

The tester reported Backpack and Bike Light were added, but Bolt T-Shirt was not added and its button remained `Add to cart`. Only one observation was recorded. Do not assign severity or priority until a controlled reproduction confirms it.

### BUG-007 — Finish Does Not Complete

In the supplied `error_user` recording, Continue reached Checkout: Overview while Last Name remained blank. Clicking Finish did not show Checkout: Complete. This is separate from BUG-004 because it describes the Finish-stage outcome.

## Severity vs Priority

Severity describes impact; priority describes urgency. Current values are tester assessments. BUG-003 values are provisional, and BUG-006 remains unassessed pending validation.
