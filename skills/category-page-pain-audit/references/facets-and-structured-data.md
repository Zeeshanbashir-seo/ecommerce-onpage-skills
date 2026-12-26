# Facets and structured data

Sources: Google Search Central, "Managing crawling of faceted navigation URLs" (page dated 18 December 2025, checked 12 December 2026), "Merchant listing structured data" and "Product snippet structured data" (checked December 2026), and "Changes to HowTo and FAQ rich results" (August 2023). Google changes these pages, so re-check the live documentation before relying on any detail.

## Faceted navigation: decide first

For each filter combination, decide whether it deserves to be indexed. Index a filtered page only when the evidence shows real search demand for that combination (for example "waterproof backpacks") and it has enough products to be useful. Everything else should be kept out of crawling.

## If filtered URLs should not be crawled

- Google's suggestion is to block them in robots.txt by parameter, while allowing the unfiltered page.
- Filters after a `#` fragment are generally not crawled or indexed by Google.
- `rel="canonical"` pointing to the unfiltered page and `rel="nofollow"` on filter links can help, but Google describes both as less effective long term. Nofollow only helps if every link to that URL carries it.

## If filtered URLs should be indexed

- Use `&` to separate parameters. Commas, semicolons and brackets are not reliably read as separators.
- For path-based filters, keep the order consistent and prevent duplicate filters.
- Return HTTP 404 for combinations with no results, duplicate or nonsensical filters, and nonexistent pagination pages. Do not redirect them to a generic not-found page.
- Give an indexable filtered page its own title, H1 and short intro so it is not a near-duplicate of the parent.

## Structured data on category pages: strict scope

A category page lists products; it does not sell one. Keep its markup minimal and accurate.

**Allowed**
- `BreadcrumbList`, only if the page shows a breadcrumb, and matching it exactly.
- Nothing else by default. Site-wide `Organization` and `WebSite` markup belong on the homepage, once.

**Not on a category page.** Recommend removing these if present, and never add them:

| Type | Why not |
|---|---|
| `Product`, `Offer`, `AggregateRating` for listed items | Google advises adding product markup to product pages, not to pages that list products or a category |
| `ItemList` for products | Not added by default. Google has run limited or regional list carousels; consider only if the user shows current Google documentation that covers their market and page |
| `FAQPage` | Google limited FAQ rich results to a small set of authoritative sites in August 2023. Put buying questions in visible text |
| `Event`, `HowTo`, `LocalBusiness`, `Service`, `Article` | Wrong page type. Common AI-generated additions |
| Duplicate blocks from theme plus plugin | Keep one source |

**Rules**
- Every value must match what the page shows. A missing value means the property is left out and reported.
- Fix the markup the platform or plugin already outputs rather than adding a second block.
- Do not promise rich results.

## Audit checks

1. Sample five filter URLs. Are they crawlable? Indexable? Canonicalized? Do empty combinations return 404?
2. Which filter combinations match queries in the evidence? Recommend those as candidates for indexable pages; recommend keeping the rest out.
3. List every structured data block and what outputs it. Flag Product, FAQPage, Event or any other type from the table above, and duplicates.
4. Does the breadcrumb markup match the visible breadcrumb?
