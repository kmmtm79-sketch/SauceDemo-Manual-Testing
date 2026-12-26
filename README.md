# SauceDemo Manual Testing Portfolio

A hands-on manual QA portfolio project using the public [SauceDemo (Swag Labs)](https://www.saucedemo.com/) demo application.

## Project Overview

This project documents manual black-box testing of a demo e-commerce journey, including authentication, product display, cart behavior, checkout validation, order completion, account-specific behavior, and regression checks.

- **Testing approach:** Manual functional, negative, edge-case, and exploratory testing
- **Execution window:** December 23–26, 2026
- **Environment:** Desktop Chrome; exact browser and operating-system versions were not recorded
- **Original test cases:** 17
- **Regression scenarios:** 10
- **Defect records:** 7 (including one provisional finding requiring business-rule validation)

## Project Scope

1. Login and access to the inventory page.
2. Product images, names, descriptions, and prices.
3. Add-to-cart, remove-from-cart, and cart count behavior.
4. Reset App State.
5. Checkout information fields and required-field validation.
6. Checkout totals and successful order completion.
7. Account-specific behavior across the demo users.

## Repository Contents

| Path | Description |
|---|---|
| [Test Plan](Test%20Plan%20-%20SauceDemo.docx) | Initial scope, objectives, approach, and exit criteria |
| [Week 1 Excel Report](SauceDemo_Manual_Testing_Final_Report_v2.xlsx) | Original test cases and execution report |
| [Week 2 Excel Report](SauceDemo_Manual_Testing_Week2_FINAL_REVIEWED_2026-12-26.xlsx) | Updated workbook containing the bug log, execution records, evidence references, repro minimization, and regression checklist |
| [Bug Report](Bug%20Report%20-%20SauceDemo.docx) | Original detailed bug report |
| [BUG-001 Screenshot](problem_user_product_images.png) | Screenshot showing the repeated dog image |
| [Bug Register](docs/BUG-REGISTER.md) | Seven observed issue records and validation notes |
| [Regression Results](docs/REGRESSION-RESULTS.md) | Outcomes for the 10 regression scenarios |
| [Repro Minimization](docs/REPRO-MINIMIZATION.md) | Short reproduction paths for selected issues |
| [Evidence Index](docs/EVIDENCE-INDEX.md) | Available evidence and remaining evidence gaps |
| [Bug Register CSV](reports/BUG-REGISTER.csv) | Machine-readable defect summary |
| [Regression Checklist CSV](reports/REGRESSION-CHECKLIST.csv) | Machine-readable regression scenarios and results |
| [Demo Script](docs/DEMO-SCRIPT.md) | Suggested portfolio walkthrough |
| [Automation README](automation/README.md) | Selenium and Pytest automation setup and execution instructions |

The screen recording is kept in the accompanying evidence package rather than committed to this repository because of its size.

## Week 2 Defect Snapshot

| ID | Summary | Current status |
|---|---|---|
| BUG-001 | All six product cards show the same incorrect dog image for `problem_user`. | Confirmed – reproduced |
| BUG-002 | Reset App State clears the cart but leaves a product button as `Remove` until refresh. | Confirmed – reproduced 2/2 |
| BUG-003 | Checkout can complete with an empty cart and a $0.00 total. | Observed – pending business-rule validation |
| BUG-004 | Last Name does not accept keyboard input for `problem_user` and `error_user`. | Reproduced – account-specific behavior |
| BUG-005 | Checkout button is missing from the cart for `visual_user` when a product is present. | Confirmed – controlled comparison with `standard_user` |
| BUG-006 | Third product was not added after two products were added for `problem_user`. | Reproduced 2/2 |
| BUG-007 | Finish did not complete checkout for `error_user` after Overview was reached. | Recording supplied – attempt count not separately recorded |

BUG-004 and BUG-007 are tracked separately because they describe different symptoms in the checkout journey: the Last Name input defect and the Finish-stage failure.

BUG-003 is a reproduced behavior, not a confirmed defect until the expected empty-cart business rule is established.

## Regression Snapshot

The 10-scenario checklist currently records:

- 3 Passed
- 1 Passed – limited scope
- 5 Failed
- 1 Pending Requirement

A **Failed** regression result means the expected behavior was not met in the observed application state. It does not mean a fix was deployed and then failed.

No corrected build was provided, so formal post-fix retesting remains outstanding.

## Limitations and Open Items

- BUG-003 requires an approved business rule before it can be classified as a confirmed defect.
- BUG-007 has supporting recording evidence, but the exact reproduction count was not separately recorded.
- Exact browser and operating-system versions were not captured.
- This is a manual UI testing project; API, database, performance, and security testing are outside the recorded scope.
- Post-fix retesting remains outstanding until a corrected build is available.

## How to Review

1. Start with the [Bug Register](docs/BUG-REGISTER.md).
2. Review [Regression Results](docs/REGRESSION-RESULTS.md).
3. Review [Repro Minimization](docs/REPRO-MINIMIZATION.md).
4. Use the [Evidence Index](docs/EVIDENCE-INDEX.md) to understand which findings have supporting evidence.
5. Review the Week 2 Excel workbook for detailed execution and evidence records.
6. Follow the [Demo Script](docs/DEMO-SCRIPT.md) for a short project walkthrough.

## Automation Testing

This repository also includes a Selenium and Pytest automation project focused on the SauceDemo login functionality.

- **Automated scenarios:** 4
- **Latest recorded result:** 4 passed
- **Tools:** Python, Selenium WebDriver, Pytest

See the [Automation README](automation/README.md) for setup instructions, test scenarios, and execution commands.

## Disclaimer

This is an independent QA learning portfolio using a public demo application. It is not affiliated with or endorsed by Sauce Labs.