# Evals for category-page-pain-audit

These are test cases for the skill. Each one has a request, input files and a list of behaviors a good answer must show. The files in `test-files/` are **fictional**: the store, product and reviews are invented for testing.

## How to run (manual)

There is no built-in runner. For each case in `evals.json`:

1. **Baseline:** run the request with the skill switched off. Note what is missing or wrong.
2. **With the skill:** run the same request with the skill installed.
3. **Score:** mark each `expected_behavior` as pass or fail. A case passes only if every line passes.
4. **Check across models:** repeat on a smaller and a larger model. A smaller model may need more detail in the skill, a larger one may need less.
5. **Record** the result below, then change the skill and run again.

## Results log

| Date | Model | Case | Passed | Notes |
|---|---|---|---|---|
| | | | | |

## Adding a case

Add real cases when you can: a page that failed, a review set that revealed something new. Keep personal data out of test files.
