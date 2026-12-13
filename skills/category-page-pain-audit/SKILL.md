---
name: category-page-pain-audit
description: Audits a single e-commerce category, collection or listing page for unmet shopper needs while browsing and choosing, plus on-page SEO and faceted-URL gaps, then writes the fixes. Use when the user shares a category or collection page URL, pasted page text, filter URLs or search queries and asks why the page is not ranking or converting, wants category page SEO, intro copy, filters or internal links fixed, or wants the page easier for AI answers to cite. Not for single product pages (use product-page-pain-audit), service pages or store-wide technical SEO.
---

# Category Page Pain Audit

A shopper on a category page has not chosen yet. Their pain is "which one is right for me?" and "can I find it fast?". Find what blocks that choice, check whether the page helps where the shopper looks, then fix the elements that carry the help. Pain first, checklist second.

## Scope

- In scope: one category, collection, or listing page, including its filter and sort URLs.
- Out of scope: single product pages (hand off to `product-page-pain-audit` in one line), service pages, homepage, store-wide crawl or speed audits. Do not stretch the audit to fit.

## Before you start

1. If `ecommerce-context.md` exists in the project, read it. If not, ask only for what is missing, at most four questions: platform, what the category sells and its price range, who browses it and why, and what evidence exists (site search terms, Search Console queries, reviews, support questions). A blank template is in `references/context-template.md`.
2. Get the real page content: visible text, title tag, meta description, H1, filter names, sort options, product count, a sample of filter URLs and any JSON-LD. Fetch it if you can, otherwise ask the user to paste it. Never audit from what a page "probably" says.

## Workflow

### 1. Collect choice-blocking evidence

Order of trust:
1. Search queries the user provides (Search Console, site search, keyword tool exports).
2. Customer language: reviews across the category's products, support questions, return reasons.
3. What the page itself shows (filters, counts, empty results).
4. Your own inference, last.

Quote exact phrases. Tag each pain **[Evidence]** or **[Hypothesis]**. Never invent queries, search volumes, quotes or statistics. If no volume data was given, say so; do not estimate it.

### 2. Cluster into browsing needs

Group pains using `references/browsing-objections.md`. Rank by how often they appear and how hard they block the choice.

### 3. Map each top need to the page

For each of the top five needs, record where the page answers it: **Answered above the grid**, **Answered by a filter or sort**, **Answered below the grid**, **Partly answered** (quote it), **Missing**, or **Contradicted** (highest priority).

Then check the six blocks in `references/category-page-blueprint.md`. Mark each **present**, **partial** or **missing**, and report only blocks that answer a top need.

### 4. Check the on-page elements

Run `references/category-page-checklist.md`. Report only items that affect a need or findability. Compress passing checks into one line.

### 5. Check facets and structured data

Follow `references/facets-and-structured-data.md`. Decide which filter combinations deserve their own indexable page (only those with real search demand in the evidence and enough products) and which should not be crawled. Do not promise rich results.

### 6. Make the page easy to cite (AEO)

Check that the plain facts a person or an AI answer would lift are in crawlable text: what the category covers, the main types and who each suits, the key choosing criteria, price range, and shipping and returns in one line. Where real shopper questions exist, write each as a question heading with a one or two sentence answer first. Present these as recommendations to test.

### 7. Prioritize and write the fixes

Give the top five fixes first. For each: finding, evidence, fix, and exact replacement copy or the exact filter, link or URL rule. State the effect as a hypothesis to test.

## Reference routing

| When | Read |
|---|---|
| Clustering browsing pains | `references/browsing-objections.md` |
| Checking layout and blocks | `references/category-page-blueprint.md` |
| Checking title, intro, grid, filters, links | `references/category-page-checklist.md` |
| Filter URLs, canonicals, JSON-LD | `references/facets-and-structured-data.md` |
| No store context file yet | `references/context-template.md` |

## Output format

```
## Category Page Pain Audit: [category name or URL]

### Bottom line
[Two sentences: the biggest gap and the fix with most upside.]

### Need map
| Shopper need | Evidence (exact quote or query, or [Hypothesis]) | Where the page answers it |
|---|---|---|

### Page blocks
| Block | Status (present / partial / missing) | Need it answers |
|---|---|---|

### Top fixes (highest impact first)
1. **[Fix title]** - Finding: ... | Evidence: ... | Fix: ...
   Before: "..."  After: "..."

### Filters and indexing
[Which filter pages to index, which to keep out, and why. Markup issues.]

### Could not verify
[Facts needing the merchant, marked [needs merchant confirmation]. Data you did not have.]

### What to test
[One or two tests, each with the metric to watch.]
```

## Quality bar

- Every finding points to a page element, a query or a customer quote. Remove any finding that does not.
- Keep the intro short and above the grid only if it helps choosing. Longer guidance goes below the grid or to a linked buying guide. Never push products below the first screen on mobile with copy.
- Never state facts you were not given: delivery times, return terms, product counts, specs. Use a placeholder marked **[needs merchant confirmation]**.
- Do not recommend Product markup for the listed items on the category page.
- No filler such as "add more content" or "add keywords". Say what to change and write it.
- Reduce uncertainty; do not manufacture pressure. No fake "selling fast" badges, fake countdowns or invented best-seller labels.
- Do not cite statistics about content performance unless the user supplies a source. Do not promise rankings, rich results or AI citations.
- If the evidence is thin, say so plainly and label conclusions as hypotheses.
