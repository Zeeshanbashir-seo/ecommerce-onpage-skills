# Facets and structured data

Sources: Google Search Central, "Managing crawling of faceted navigation URLs" (page dated 18 December 2025, checked 12 December 2026) and "Product snippet structured data" (checked 11 December 2026). Google changes these pages, so re-check the live documentation before relying on any detail.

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

## Structured data on category pages

- Do not add Product markup for the listed products to the category page. Google advises that product snippets suit single product pages, not category or listing pages. If the page already has it, flag it.
- Breadcrumb markup that matches the visible breadcrumb is a reasonable addition.
- Any markup must match what visitors see on the page.
- Do not promise rich results.

## Audit checks

1. Sample five filter URLs. Are they crawlable? Indexable? Canonicalized? Do empty combinations return 404?
2. Which filter combinations match queries in the evidence? Recommend those as candidates for indexable pages; recommend keeping the rest out.
3. Is Product markup present on the category page? Flag it.
4. Does the breadcrumb markup match the visible breadcrumb?
