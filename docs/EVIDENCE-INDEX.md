# Evidence Index

| Evidence | Location in handoff package | Supports |
|---|---|---|
| BUG-001 screenshot | `evidence/BUG-001/` | Same dog image across all six product cards for `problem_user`. |
| BUG-002 screenshots | `evidence/BUG-002/` | Inventory button remains `Remove` after Reset App State while cart is empty. |
| BUG-004 stills and recording | `evidence/BUG-004/` | Last Name input failure and the recorded `error_user` checkout sequence. |
| BUG-005 screenshot | `evidence/BUG-005/` | Cart contains Backpack but no visible Checkout action for `visual_user`. |

## Evidence Gaps

- BUG-003: the two successful empty-cart checkout attempts were reported by the tester, but a screenshot of the completed empty-cart order is not included in the handoff package.
- BUG-006: only one observation was recorded; no screenshot or second controlled reproduction was supplied.
- BUG-005: the `standard_user` comparison was confirmed by the tester, but a comparison screenshot was not supplied.

The repository currently includes the original BUG-001 screenshot. Additional Week 2 evidence is included in the handoff ZIP rather than committed here. The 36 MB screen recording is kept in the ZIP due to size; Git LFS can be used if the repository owner wants to version it in GitHub.
