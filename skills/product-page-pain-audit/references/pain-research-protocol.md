# Pain research protocol

How to find real shopper needs and pains before auditing a page. The skill does not ship a scraper. It uses the research tools the user's own AI platform provides (for example web search and page fetch in Claude), plus anything the user supplies. If a tool is missing or a site is blocked, say so and ask the user for the material. Never fill the gap from memory.

Contents:
1. Source order
2. Ground rules
3. Search plan
4. Recording evidence
5. Evidence strength
6. Stopping
7. When research is not possible

## 1. Source order

Work down this list. Earlier sources outrank later ones when they disagree.

1. **First-party data from the user.** Ask for it first: review exports, support tickets, chat logs, return reasons, pre-sale questions, Search Console queries, site search terms. This is the store's own customers talking.
2. **The page itself.** Reviews and Q&A on the page under audit.
3. **Public web, same product.** Reviews of this exact product on marketplaces and retailer sites, forum and Reddit threads about it, video comments that discuss it.
4. **Public web, same category.** Threads and reviews about competing products or the category in general ("which daypack for a 15 inch laptop").
5. **Search features.** Autocomplete suggestions and "People also ask" questions for the product type, when your tools can see them.
6. **Your own inference.** Last, and always tagged [Hypothesis].

## 2. Ground rules

- Read only public pages. Do not log in, use someone else's account, or get around paywalls, robots.txt, rate limits or blocks. If a site refuses access, record that and move on. Do not retry through other routes.
- Collect no personal data. Do not record usernames, names, photos, locations or anything that identifies a person. Keep the words, not the author.
- Quote short excerpts only (25 words or fewer) and link to the source. Summarize the rest in your own words.
- Keep the date of every item. Prefer the last 24 months. Mark anything older as [older].
- Note the source's bias. Reddit and forums skew toward problems and enthusiasts. Marketplace reviews skew toward extremes. Say so in the summary.
- Keep product-level and category-level evidence apart. A complaint about a competitor's bag is evidence about the category, not about this product.
- Never invent a quote, a URL, a thread, a review count or a statistic. If you did not open the source, it does not go in the log.

## 3. Search plan

Write the plan before searching: 8 to 15 queries, each different. Replace the brackets with the real product, brand, model and use case.

**Product page queries**
- `[brand] [model] review`
- `[brand] [model] problems` or `complaints`
- `[product type] reddit` and `site:reddit.com [product type] [use case]`
- `[model] vs [sibling or competitor]`
- `is [product type] worth it`
- `[product type] sizing` or `fit` or `compatible with [device]`
- `[brand] returns` or `delivery` (trust and policy pains)
- `[product type] for [use case]` (who it is for and not for)

**Category page queries**
- `best [category] for [use case]`
- `how to choose [category]`
- `[type A] vs [type B]` (for example `daypack vs trekking pack`)
- `what size [category]`
- `[category] reddit` and `site:reddit.com [category] recommendation`
- `[category] mistakes` or `regret`

## 4. Recording evidence

Keep an evidence log. Every row needs a source you actually opened.

| Theme | Quote (25 words max) | Source type | URL | Date | Level |
|---|---|---|---|---|---|
| Laptop fit | "my 15 inch laptop barely fits" | Product review | ... | 2026-05 | Product |

- **Source type:** first-party, on-page review, marketplace review, forum, Reddit, video comment, search feature.
- **Level:** Product (this exact product), Competitor (a named alternative), or Category.

Then group the rows into themes and count independent sources per theme.

## 5. Evidence strength

| Strength | Rule |
|---|---|
| **Strong** | 3 or more independent sources, or 5 or more separate mentions, at least one first-party or product-level |
| **Moderate** | 2 independent sources |
| **Weak** | 1 mention. Report it, but do not build a top fix on it alone |
| **Hypothesis** | No source. Your inference only |

Several posts in one thread count as one source. First-party data outweighs public web data on the same theme.

## 6. Stopping

Stop searching when two queries in a row add no new theme, or when the plan is used up. Do not run more than 15 queries without telling the user why. Report how many sources you read and which queries you ran.

## 7. When research is not possible

- **No web tools in this session:** say so in one line. Ask the user to paste reviews, threads, support questions or exports. Continue with what you have and label the result as limited.
- **Site blocked or empty results:** record it in "Could not verify". Do not fill the gap.
- **The user says no research:** audit from the page and first-party data only, and tag everything else [Hypothesis].
