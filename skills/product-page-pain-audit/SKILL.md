---
name: product-page-pain-audit
description: Audits a single e-commerce product page for unanswered shopper objections and on-page SEO gaps, then rewrites the weakest elements. Use when the user shares a product page URL, pasted page text or customer reviews and asks why a product page is not converting or ranking, wants product page SEO or copy fixes, or wants the page to be easier for AI answers to cite. Also checks decision-support content, checkout reassurance and related items. Not for category pages (use category-page-pain-audit), service pages or store-wide technical SEO.
---

# Product Page Pain Audit

Find what a shopper is worried about at the product page, check whether the page answers it where the shopper will look, then fix the on-page elements that carry those answers. Pain first, checklist second.

## Scope

- In scope: one product page, including a variant page.
- Out of scope: category or listing pages, service pages, homepage, store-wide crawl or speed audits. For a category or listing page, say in one line that `category-page-pain-audit` handles it. For the others, say this skill covers single product pages and offer to audit one product page. Do not stretch the audit to fit.

## Before you start

1. If `ecommerce-context.md` exists in the project, read it. If not, ask only for what is missing, at most four questions: platform, product type and price range, who buys and why, and what customer evidence exists (reviews, support questions, return reasons, search queries). A blank template is in `references/context-template.md`.
2. Get the real page content. Fetch the URL if you have a tool for it. Otherwise ask the user to paste the visible text plus the title tag, meta description, H1 and any JSON-LD. Never audit from what a page "probably" says.

## Workflow

### 1. Collect pain evidence

Use this order of trust:
1. Customer language the user provides: reviews, tickets, chat logs, return reasons, questions.
2. Reviews and Q&A already on the page.
3. Competitor reviews, if the user provides them.
4. Your own inference, last.

Quote exact customer phrases. Tag each pain **[Evidence]** (from customer language) or **[Hypothesis]** (inferred). Never invent a quote, review or statistic.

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

Follow `references/product-schema-notes.md`. Compare the markup with the visible page and list mismatches. Do not promise that rich results will appear.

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
| Clustering shopper pains | `references/shopper-objections.md` |
| Checking title, copy, images, structure | `references/product-page-checklist.md` |
| Checking the page layout and blocks | `references/page-blueprint.md` |
| Checking JSON-LD | `references/product-schema-notes.md` |
| No store context file yet | `references/context-template.md` |

## Output format

```
## Product Page Pain Audit: [product name or URL]

### Bottom line
[Two sentences: the biggest gap and the fix with most upside.]

### Pain map
| Objection | Evidence (exact quote or [Hypothesis]) | Where the page answers it |
|---|---|---|

### Page blocks
| Block | Status (present / partial / missing) | Objection it answers |
|---|---|---|

### Top fixes (highest impact first)
1. **[Fix title]** - Finding: ... | Evidence: ... | Fix: ...
   Before: "..."  After: "..."

### On-page and schema notes
[Only what matters. Mismatches between markup and visible content.]

### Could not verify
[Facts needing the merchant, marked [needs merchant confirmation]. Evidence you did not have.]

### What to test
[One or two tests, each with the metric to watch.]
```

## Quality bar

- Every finding points to a page element or a customer quote. Remove any finding that does not.
- Never state product facts you were not given: sizes, delivery times, warranty terms, certifications. Write the copy with a placeholder and mark it **[needs merchant confirmation]**.
- No filler advice such as "improve UX", "add more keywords" or "make it engaging". Say what to change and write the change.
- Do not explain basics such as what a title tag is. Apply the rules.
- Reduce uncertainty; do not manufacture pressure. Do not recommend fake scarcity, fake countdowns, fake reviews or hidden fees. Flag them if the page already uses them.
- Keep SEO claims modest. Do not promise rankings, rich results or AI citations.
- If the evidence is thin, say so plainly and label conclusions as hypotheses.
- Warnings, side effects, safety statements and accessory compatibility come from the merchant or product documentation. If you were not given them, mark **[needs merchant confirmation]**.
- Do not cite statistics about content performance unless the user supplies a source.
