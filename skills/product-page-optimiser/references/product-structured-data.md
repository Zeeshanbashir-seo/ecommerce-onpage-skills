# Product page structured data

Structured data has one job here: describe the single product on this page accurately so search engines and shoppers get correct facts. Add only the types below, only with values the page shows, and nothing for show.

Sources: Google Search Central "Merchant listing (Product, Offer) structured data", "Product snippet structured data", "Product variant structured data" (variants page dated 8 September 2026), and "Changes to HowTo and FAQ rich results" (August 2023). Checked December 2026. Google changes these pages, so re-check the live documentation before relying on a detail.

Contents:
1. The rules
2. Allowed types, in priority order
3. Not on a product page
4. Audit steps
5. Output

## 1. The rules

1. **One page, one product.** Markup describes the product (or the variants of one product) the page sells. Nothing about other pages, the whole site or the business in general.
2. **Visible source for every value.** Each property must match something a visitor can see on this page: price, currency, availability, rating, specs. If you cannot point to it on the page, leave the property out.
3. **No invented values.** No made-up GTINs, SKUs, ratings, review counts, prices, dates or policies. A missing value is a gap to report, not a gap to fill.
4. **Fix, do not stack.** Most stores already output Product markup from the platform or an SEO plugin. Fix that source. Do not add a second Product block beside it.
5. **No promises.** Correct markup makes a page eligible for rich results. It does not guarantee them or any ranking change.

## 2. Allowed types, in priority order

**1. `Product` with `Offer`** (always, if the product can be bought on the page)
- Required for merchant listings: `name`, `image`, `offers` with `price` and `priceCurrency`.
- Add when the page shows them: `availability`, `itemCondition`, `url`, `brand.name`, `sku`, `gtin` or `mpn`, `description`, `color`, `size`, `material`.
- `priceValidUntil` only for a real end date on the page. A past date may stop the snippet from showing.

**2. `ProductGroup` with variant `Product`s** (only if the page sells variants such as size or colour)
- `ProductGroup` needs `name`. Add `productGroupID`, `variesBy` and `hasVariant`, or point each variant to the group with `isVariantOf`.
- Each variant needs its own ID (`sku` or `gtin`) and must be selectable by its own URL showing the right image, price and availability.
- Single-page variants: one canonical URL for the group. Multi-page variants: full markup on each page, no group `url`.
- Do not use `AggregateOffer` to describe a set of variants.

**3. `aggregateRating` and `review`** (only if reviews are shown on this page)
- Values must match the visible rating and count exactly.
- Reviews must be real customer reviews. No ratings for reviews that are not on the page, and no reviews written by the store.

**4. `shippingDetails` and `hasMerchantReturnPolicy`** (only when this product's policy differs)
- Google recommends one store-wide policy in `Organization` markup, usually on the homepage. Put Offer-level policy markup on a product page only when that product has its own rules.
- Values must match the policy text shoppers can see.

**5. `BreadcrumbList`** (only if the page shows a breadcrumb)
- Must match the visible breadcrumb trail.

## 3. Not on a product page

Recommend removing these if present, and never add them:

| Type | Why not |
|---|---|
| `Event` | A product is not an event. Common AI-generated mistake |
| `FAQPage` | Google limited FAQ rich results to a small set of authoritative sites in August 2023. Answer questions in visible text instead |
| `HowTo` | Google removed HowTo rich results. Put setup steps in visible text |
| `LocalBusiness`, `Service` | Describe a business or service, not this product |
| `Organization`, `WebSite` | Belong on the homepage, once, site-wide. Do not repeat per product |
| `Article`, `BlogPosting`, `Recipe`, `Course`, `JobPosting` | Wrong page type |
| `SpeakableSpecification` | Not for product pages |
| A second `Product` block | Duplicates from theme plus plugin confuse parsers. Keep one |

`VideoObject` is the one exception: allow it only when a real product video is embedded on the page, with its real title, thumbnail and upload date.

## 4. Audit steps

1. List every structured data block on the page and what outputs it (theme, platform, plugin, custom code).
2. Flag types from section 3 and duplicates.
3. For each property of the allowed types, find the visible value on the page. Flag mismatches (price, currency, availability, rating count) first.
4. Check `priceCurrency`, any past `priceValidUntil`, and variant handling.
5. List properties that are missing only if the page or the fact base has the value.
6. Recommend testing with Google's Rich Results Test and the Schema Markup Validator after changes.

## 5. Output

Give a source table, then the corrected JSON-LD.

| Property | Value | Visible on page where | Status |
|---|---|---|---|
| offers.price | 89.00 | Price under the H1 | OK |
| aggregateRating.ratingValue | 4.6 | Page shows 4.1 | Mismatch: use 4.1 |

The JSON-LD contains only properties with a visible source. List left-out properties under "Could not verify" with what the merchant needs to supply.
