---
name: product-page-optimiser
description: Checks and improves a single e-commerce product page for unanswered shopper objections and on-page SEO gaps, then rewrites the weakest elements. Use when the user shares a product page URL, pasted page text or customer reviews and asks why a product page is not converting or ranking, wants product page SEO or copy fixes, or wants the page to be easier for AI answers to cite. Researches shopper pains from first-party data and the public web, builds a business fact base before writing copy, and keeps structured data strictly to the product. Not for category pages (use category-page-optimiser), service pages or store-wide technical SEO.
---

# Product Page Optimiser

Find what a shopper is worried about at the product page, check whether the page answers it where the shopper will look, then fix the on-page elements that carry those answers. Pain first, checklist second.

## Scope

- In scope: one product page, including a variant page.
- Out of scope: category or listing pages, service pages, homepage, store-wide crawl or speed audits. For a category or listing page, say in one line that `category-page-optimiser` handles it. For the others, say this skill covers single product pages and offer to audit one product page. Do not stretch the audit to fit.

## Before you start

1. **Get the real page content.** Fetch the URL if you have a tool for it. Otherwise ask the user to paste the visible text plus the title tag, meta description, H1 and all JSON-LD. Never audit from what a page "probably" says.
2. **Check the business fact base.** Follow `references/business-fact-base.md`: read `business-facts.md` if it exists, otherwise draft one from the merchant's own pages. You may diagnose without it, but do not write replacement copy or structured data values until you have asked the user, in one grouped message, for the facts the fixes need. If the user skips the questions, use placeholders marked **[needs merchant confirmation]**.
3. **Ask for first-party evidence.** Reviews export, support questions, return reasons, Search Console or site search queries. Ask in the same message as the fact questions.

## Workflow

### 1. Research shopper pains

Follow `references/pain-research-protocol.md`. In short:
- Source order: first-party data, then the page's own reviews, then public web about this product, then public web about the category, then search features, then your own inference.
- Use the web search and fetch tools this session has. Write a search plan of 8 to 15 queries first. Read public pages only, record no personal data, keep quotes to 25 words with URL and date.
- Log every item with its source and whether it is about this product, a competitor or the category.
- Rate each theme Strong, Moderate, Weak or Hypothesis. Do not build a top fix on a Weak theme alone.
- If you have no web tools or a site is blocked, say so and ask the user for the material. Never invent a quote, thread, URL or statistic.

### 2. Cluster into objections

Group pains using the categories in `references/shopper-objections.md` (ten categories, including "better option elsewhere" and "what else do I need"). Rank by how often the pain appears and how close it sits to the buy decision (fit, price, delivery, returns and trust usually outrank everything else).

### 3. Map each top objection to the page

For each of the top five objections, record where the page answers it:
- **Answered near the buy button** - shopper sees it at the moment of decision
- **Answered lower down** - present, but easy to miss
- **Partly answered** - vague or incomplete (quote the line)
- **Missing**
- **Contradicted** - the page says one thing and customers report another (highest priority)

### 4. Check the on-page elements

Run `references/product-page-checklist.md`. Report only items that affect an objection or findability. Compress passing checks into one line.

Then check the page against the six blocks in `references/page-blueprint.md` (direct answer, differentiation, comparison, checkout reassurance, real-use proof, related items). Mark each **present**, **partial** or **missing**, and report only blocks that answer a top objection.

### 5. Check structured data

Follow `references/product-structured-data.md`. Strict scope:
- Allowed: `Product` with `Offer`, `ProductGroup` for variants, `aggregateRating` and `review` only for reviews shown on the page, product-specific shipping and return policy, `BreadcrumbList` matching the visible breadcrumb.
- Not on a product page: `Event`, `FAQPage`, `HowTo`, `LocalBusiness`, `Service`, `Article`, per-page `Organization` or `WebSite`, duplicate `Product` blocks. Recommend removing them.
- Every property needs a visible value on the page. A missing value means the property is left out and reported, never filled in.
- Fix the markup the platform or plugin already outputs rather than adding a second block. Do not promise rich results.

### 6. Make the page easy to cite (AEO)

Check whether the plain facts a person or an AI answer would lift are stated in crawlable text, not only in images, tabs that do not render, or script-only content:
- what the product is and who it is for, and who it is not for
- key specs with units
- price, currency, availability
- shipping and returns in one or two sentences
- compatibility, warranty, how it differs from sibling products
- seller identity and contact

Where real shopper questions exist, write each as a question heading with a one or two sentence direct answer first. Present all of this as recommendations to test. Nobody outside the AI engines knows their exact citation rules.

### 7. Prioritize and write the fixes

Give the top five fixes first. For each: the finding, the evidence, the fix, and exact replacement copy. State the expected effect as a hypothesis to test, not a promise.

## Reference routing

| When | Read |
|---|---|
| Finding pain evidence | `references/pain-research-protocol.md` |
| Clustering shopper pains | `references/shopper-objections.md` |
| Checking title, copy, images, structure | `references/product-page-checklist.md` |
| Checking the page layout and blocks | `references/page-blueprint.md` |
| Checking or writing JSON-LD | `references/product-structured-data.md` |
| Business facts, questions to ask | `references/business-fact-base.md` |
| Similar situations from real stores, to prompt questions, never as evidence | `references/ecommerce-scenarios.md` |

## Output format

```
## Product Page Review: [product name or URL]

### Bottom line
[Two sentences: the biggest gap and the fix with most upside.]

### Research summary
[Sources read, queries run, tools that were not available, source bias.]

### Pain map
| Objection | Evidence (quote, source, strength, or [Hypothesis]) | Where the page answers it |
|---|---|---|

### Page blocks
| Block | Status (present / partial / missing) | Objection it answers |
|---|---|---|

### Top fixes (highest impact first)
1. **[Fix title]** - Finding: ... | Evidence: ... | Fix: ...
   Before: "..."  After: "..."

### On-page notes
[Only what matters.]

### Structured data
| Property | Value | Visible on page where | Status |
|---|---|---|---|
[Then corrected JSON-LD with only sourced properties. Types to remove and why.]

### Could not verify
[Facts needing the merchant, marked [needs merchant confirmation]. Evidence or sources you could not reach.]

### Evidence log
[Every quote with source type, URL, date and level (product, competitor, category).]

### What to test
[One or two tests, each with the metric to watch.]
```

## Quality bar

- Every finding points to a page element or a sourced customer quote. Remove any finding that does not.
- Never invent a quote, URL, thread, review count, GTIN, SKU, price or date. If you did not open the source, it does not exist for this audit.
- Never state product facts you were not given: sizes, delivery times, warranty terms, certifications. Write the copy with a placeholder and mark it **[needs merchant confirmation]**.
- No filler advice such as "improve UX", "add more keywords" or "make it engaging". Say what to change and write the change.
- Do not explain basics such as what a title tag is. Apply the rules.
- Reduce uncertainty; do not manufacture pressure. Do not recommend fake scarcity, fake countdowns, fake reviews or hidden fees. Flag them if the page already uses them.
- Keep SEO claims modest. Do not promise rankings, rich results or AI citations.
- If the evidence is thin, say so plainly and label conclusions as hypotheses.
- Warnings, side effects, safety statements and accessory compatibility come from the merchant or product documentation. If you were not given them, mark **[needs merchant confirmation]**.
- Do not cite statistics about content performance unless the user supplies a source.
