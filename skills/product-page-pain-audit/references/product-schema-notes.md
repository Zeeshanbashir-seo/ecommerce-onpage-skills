# Product structured data notes

Source: Google Search Central, "Product snippet (Product, Review, Offer) structured data". Checked 11 December 2026. Google changes these pages, so re-check the live documentation before relying on any detail.

## Required and recommended

- `name` is required.
- You also need at least one of `review`, `aggregateRating` or `offers`. The Rich Results Test may warn if `offers` is present without `review` or `aggregateRating`.
- `aggregateRating` and `review`: follow Google's review snippet guidelines. A reviewer name must be a real `Person` or `Team`, not a promotional phrase.

## Offer properties

- `price` is required (or `priceSpecification.price`).
- `priceCurrency`: three-letter ISO 4217 code. Recommended for product snippets and required for merchant listings. Always include it.
- `availability`: one schema.org ItemAvailability value, for example `https://schema.org/InStock` or `https://schema.org/OutOfStock`.
- `priceValidUntil`: ISO 8601 date. A date in the past may stop the snippet from displaying.
- For price drop eligibility, use `Offer`.
- `AggregateOffer` requires `lowPrice` and `priceCurrency`, and recommends `highPrice` and `offerCount`.

## Page types and variants

- Product snippets suit pages about a single product. Google advises against using them for category or listing pages.
- If shoppers can buy the product on the page, Google suggests adding merchant listing markup as well. In Search Console, the Merchant listings report covers purchasable pages and the Product snippets report covers other product pages.
- A page should focus on one product or several variants of the same product. Each variant should have its own URL. Do not use `AggregateOffer` to describe a set of variants.
- For products sold in several currencies, use a distinct URL per currency.

## Audit checks

1. Is there JSON-LD (or equivalent) for the product? List which properties are present.
2. Does every value match what a visitor sees on the page (price, currency, availability, rating count)? Mismatches are the first thing to fix. Matching visible content comes from Google's general structured data guidelines, which this note does not reproduce.
3. Is `priceCurrency` present? Is any `priceValidUntil` in the past?
4. Are ratings in the markup backed by reviews actually shown on the page?
5. Is product markup wrongly placed on a category page?

Never recommend adding rating or review markup for reviews that do not exist on the page.
