# Repro Minimization

The following are short reproduction paths for three high-impact checkout-related issues. They describe observed behavior in the current demo environment; no defect should be marked fixed until retested against a corrected build.

## BUG-005 — Checkout Button Missing (`visual_user`)

1. Log in as `visual_user`.
2. Confirm the cart is empty.
3. Add Sauce Labs Backpack.
4. Open Your Cart.
5. Confirm QTY 1 and inspect available actions.

**Expected:** Checkout is visible.  
**Observed:** Checkout is missing; Continue Shopping is visible. The user reproduced this after removing and re-adding the item. `standard_user` showed Checkout.

## BUG-004 — Last Name Does Not Accept Input (`problem_user`, `error_user`)

1. Log in as `problem_user` (repeat with `error_user`).
2. Add a product and open Checkout.
3. On Your Information, focus Last Name by mouse and then by Tab.
4. Type a value such as `Mosleh`.
5. Verify First Name and Postal Code accept text.
6. Compare with `standard_user`.

**Expected:** Last Name accepts keyboard input for an eligible checkout session.  
**Observed:** Last Name did not accept typing for `problem_user` and `error_user`; First Name and Postal Code accepted text; `standard_user` accepted Last Name.

## BUG-007 — Finish Does Not Complete Checkout (`error_user`)

1. Log in as `error_user`.
2. Add a product and open Checkout.
3. Attempt to enter checkout information; Last Name does not accept input.
4. In the recorded run, Continue reaches Overview with Last Name blank.
5. Click Finish and inspect the result.

**Expected:** The application should validate required information consistently and should not fail silently at Finish.  
**Observed:** No Checkout: Complete confirmation appeared after Finish in the supplied recording. The attempt count was not separately recorded.
