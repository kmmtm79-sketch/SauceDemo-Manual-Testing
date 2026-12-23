# SauceDemo Manual Testing Project

## Project Overview

A hands-on Manual Software Testing project on the public [SauceDemo (Swag Labs)](https://www.saucedemo.com/) demo application.

The project focuses on testing the main e-commerce user journey, identifying unexpected behavior, documenting test results, and reporting observed issues.

**Testing Type:** Manual Functional Testing  
**Execution Date:** December 23, 2026  
**Application:** SauceDemo

## Testing Scope

The following areas were covered:

- Login with valid and invalid credentials
- Product listing and product information
- Product sorting by name and price
- Adding and removing products from the cart
- Cart functionality
- Checkout navigation and form validation
- Completing a demo order
- Resetting the application state

### Out of Scope

- Real payment processing
- API and database testing
- Performance and load testing
- Security and penetration testing
- Formal cross-browser and mobile compatibility testing

## Test Execution Summary

| Metric | Result |
|---|---:|
| Total Test Cases | 17 |
| Passed | 17 |
| Failed | 0 |
| Blocked / Not Run | 0 |
| Observed Issues | 1 |
| Confirmed Product Defects | 0 |

**Execution Result:** All 17 test cases passed based on the observed expected results.

## Test Coverage

| Test Category | Test Cases |
|---|---:|
| Happy Path | 5 |
| Edge Cases | 7 |
| Negative Testing | 5 |
| **Total** | **17** |

## Observed Issue – BUG-001

**Title:** All six product cards display the same incorrect dog image when logged in as `problem_user`.

**Steps to Reproduce:**
1. Open SauceDemo.
2. Log in using `problem_user`.
3. Navigate to the Products page.
4. Inspect the product images.
5. Refresh the page and inspect them again.

**Expected Result:** Each product should display its corresponding image.

**Actual Result:** All six product cards display the same dog image. The mismatch remained after refreshing the page.

**Additional Observation:** Product images appeared correctly when using `standard_user`.

**Status:** Observed – Needs Validation.

This issue is documented as an account-specific observation and is not classified as a confirmed product defect, since `problem_user` is a deliberately problematic demo account.

### Evidence

![BUG-001 Screenshot](problem_user_product_images.png)

## Project Deliverables

| File | Description |
|---|---|
| [Test Plan](SauceDemo_Test_Plan_v1.0.docx) | Testing objectives, scope, approach, environment, and exit criteria |
| [Final Excel Report](SauceDemo_Manual_Testing_Final_Report_v2.xlsx) | Test cases, execution log, bug log, and summary |
| [Bug Report](SauceDemo_Bug_Report_BUG-001.docx) | Detailed documentation of the observed issue |
| [Screenshot Evidence](problem_user_product_images.png) | Screenshot supporting BUG-001 |

## Testing Approach

The application was tested manually by executing predefined test cases and comparing actual results with expected results.

Testing included positive scenarios, negative scenarios, and edge cases.

## Limitations

- Testing was performed on a public demo application.
- No source-code, API, database, security, or performance testing was performed.
- No automated test scripts were developed as part of this project.
- The exact browser and operating system versions were not recorded.

## Conclusion

This project demonstrates practical experience in manual test planning, test case design, test execution, functional and negative testing, and bug reporting with supporting evidence.
