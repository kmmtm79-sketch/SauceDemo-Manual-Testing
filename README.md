# SauceDemo Manual Testing Project

A hands-on manual QA portfolio project on the public [SauceDemo (Swag Labs)](https://www.saucedemo.com/) demo application.

## Project Overview

This project documents manual testing of the primary e-commerce journey: authentication, product listing, sorting, cart operations, checkout validation, order completion, account-specific behaviors, and regression testing.

- **Testing type:** Manual black-box / functional testing
- **Execution window:** December 23–24, 2026
- **Environment:** Desktop Chrome; exact browser and OS versions were not recorded
- **Test cases designed:** 17
- **Regression scenarios:** 10

## Testing Scope

- Login with valid and invalid credentials
- Product listing, product information, and sorting
- Add/remove products and cart behavior
- Reset App State
- Checkout form validation and account-specific behavior
- Checkout overview totals and successful order completion
- Exploratory tests for observed edge cases

## Current Deliverables

| Path | Description |
|---|---|
| [Test Plan](SauceDemo_Test_Plan_v1.0.docx) | Week 1 test objectives, scope, approach, environment, and exit criteria |
| [Week 1 Excel Report](SauceDemo_Manual_Testing_Final_Report_v2.xlsx) | Original test cases and execution report |
| [BUG-001 Report](SauceDemo_Bug_Report_BUG-001.docx) | Original detailed report for the product-image observation |
| [BUG-001 Screenshot](problem_user_product_images.png) | Screenshot showing the repeated dog image |
| [Bug Register](docs/BUG-REGISTER.md) | Consolidated Week 2 defect register and validation notes |
| [Regression Results](docs/REGRESSION-RESULTS.md) | Outcomes for the 10 regression scenarios |
| [Repro Minimization](docs/REPRO-MINIMIZATION.md) | Short reproduction paths for selected high-impact issues |
| [Evidence Index](docs/EVIDENCE-INDEX.md) | Evidence availability and known gaps |
| [Bug Register CSV](reports/BUG-REGISTER.csv) | Machine-readable Week 2 defect summary |
| [Regression Checklist CSV](reports/REGRESSION-CHECKLIST.csv) | Machine-readable Week 2 regression scenarios and results |

## Week 2 Defect Snapshot

| ID | Summary | Current status |
|---|---|---|
| BUG-001 | All six product cards show the same incorrect dog image for `problem_user`. | Confirmed – reproduced |
| BUG-002 | Reset App State clears the cart but leaves a product button as `Remove` until refresh. | Confirmed – reproduced 2/2 |
| BUG-003 | Checkout can complete with an empty cart and a $0.00 total. | Needs validation against an approved business rule |
| BUG-004 | Last Name does not accept keyboard input for `problem_user` and `error_user`; `standard_user` works in comparison. | Reproduced – account scope reported by tester |
| BUG-005 | Checkout button is missing from the cart for `visual_user` with a product present. | Confirmed – reproduced 2/2 |
| BUG-006 | Third product was not added after two products were added for `problem_user`. | Single observation – needs validation |
| BUG-007 | Finish did not complete checkout for `error_user` after Overview was reached. | Reproduced – recording supplied; attempt count not separately recorded |

BUG-004 and BUG-007 are tracked separately because they describe different symptoms: the Last Name input defect and the Finish-stage failure. BUG-003 is a reproduced behavior, not a confirmed defect, until the expected empty-cart business rule is established.

## Regression Snapshot

The Week 2 checklist contains 10 scenarios:

- 3 Passed
- 1 Passed – limited scope
- 5 Failed
- 1 Pending Requirement

A failed regression result means the expected behavior was not met in the observed application state. It does **not** mean a code fix was deployed and then failed. No corrected build was provided, so formal post-fix retesting remains outstanding.

## Evidence and Limitations

The existing repository contains the Week 1 product-image screenshot. Week 2 evidence was organized in the local Excel workbook and evidence package. The recording and selected stills for BUG-004, and selected screenshots for BUG-002 and BUG-005, are available in the accompanying project package; not every evidence file has been committed to this GitHub repository.

- Exact browser and OS versions were not recorded.
- BUG-003 requires an approved business rule before it can be classified as a defect.
- BUG-006 needs a controlled second reproduction and supporting evidence.
- Some account-specific scope details were reported by the tester and should be retested after a fix.
- No API, database, performance, security, or automated test suite is included.

## How to Review

1. Read the [Bug Register](docs/BUG-REGISTER.md).
2. Review [Regression Results](docs/REGRESSION-RESULTS.md).
3. Review [Repro Minimization](docs/REPRO-MINIMIZATION.md).
4. Use the [Evidence Index](docs/EVIDENCE-INDEX.md) to identify available proof and gaps.

## Disclaimer

This is an independent QA learning portfolio using a public demo application. It is not affiliated with or endorsed by Sauce Labs.
