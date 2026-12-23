# SauceDemo Manual Testing Project

## Project Overview

This project documents a guided manual functional testing exercise on
the public SauceDemo (Swag Labs) demo application.

**Application:** https://www.saucedemo.com/\
**Testing type:** Manual functional testing\
**Execution date:** 23 December 2026

## Scope

The tested workflow covered: - Login with valid and invalid
credentials - Product listing and product information - Sorting by
product name and price - Adding and removing cart items - Checkout
navigation and required-field validation - Completing a demo checkout -
Resetting application state

Out of scope: real payment processing, backend/API and database testing,
performance/load testing, penetration testing, and formal
cross-browser/mobile compatibility testing.

## Test Execution Summary

  Metric                               Result
  ---------------------------------- --------
  Test cases designed and executed         17
  Passed                                   17
  Failed                                    0
  Blocked / Not Run                         0
  Observed issues logged                    1
  Confirmed product defects                 0

Execution results are based on the tester's observations reported during
the guided manual test session.

## Observed Issue: BUG-001

When logged in with the `problem_user` demo account, all six product
cards displayed the same dog image. The tester reported that the
mismatch remained after refreshing the page. The tester also confirmed
that product images appeared correctly with `standard_user`.

**Status:** Observed -- Needs Validation

This is documented as an account-specific observed issue, not a
confirmed product defect. The `problem_user` account is a deliberately
problematic demo account, so the behavior must be assessed against the
application's intended behavior before classifying it as a confirmed
defect.

## Project Files

-   `SauceDemo_Test_Plan_v1.0.docx` --- test objectives, scope,
    environment, approach, entry/exit criteria, risks, and deliverables.
-   `SauceDemo_Manual_Testing_Final_Report_v2.xlsx` --- 17 test cases,
    execution log, bug log, and summary.
-   `SauceDemo_Bug_Report_BUG-001.docx` --- detailed observed-issue
    report with screenshot evidence.
-   `evidence/problem_user_product_images.png` --- screenshot evidence
    for BUG-001.

## How to Review

1.  Read the Test Plan.
2.  Review the Test Cases and Execution Log sheets in the Excel report.
3.  Review BUG-001 and its evidence.
4.  Note the validation status before treating the observation as a
    confirmed defect.

## Limitations

This is a practice project on a public demo application. No source-code,
API, database, security, or performance testing was performed. Test
execution was manual; no automated test suite is included.
