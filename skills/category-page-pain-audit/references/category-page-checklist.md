# Category page checklist

Check each element against the browsing needs found. Report only what matters. Compress passing items into one line.

Contents:
1. Search listing elements
2. Above the grid
3. The grid and filters
4. Pagination and loading
5. Internal links
6. Behavioral cautions

## 1. Search listing elements

- **Title tag:** names the category in the words shoppers search, plus a distinguishing qualifier where it fits (type, audience, key attribute). Avoid stuffing variants.
- **Meta description:** states the range and the top reassurance (choice, price range, delivery or returns), only with facts the page backs up.
- **H1:** one H1 matching the main query for the category.
- **URL:** short, readable, stable, without session or tracking parameters.

## 2. Above the grid

- A one or two sentence direct answer (see `category-page-blueprint.md`).
- Subcategory links where the category has clear types.
- On mobile, the first products appear without long scrolling.

## 3. The grid and filters

- Filters cover the attributes shoppers choose on, named in shopper language, with counts.
- Sort includes price and a real popularity or rating option where data exists.
- Cards show price, the deciding attribute, real rating where available, and stock status.
- No empty-result filter options shown as clickable.
- Product names on cards are links in crawlable HTML (`<a href>`), not script-only click handlers.

## 4. Pagination and loading

- Products beyond the first set are reachable through crawlable links (paginated URLs or a fallback), not only through "load more" or infinite scroll scripts.
- Each paginated page has a unique URL. Nonexistent page numbers return 404.

## 5. Internal links

- Breadcrumb to the parent category.
- Links to sibling and child categories.
- Links to a buying guide where one exists.
- Related categories below the grid.

## 6. Behavioral cautions

- Help shoppers choose; do not add pressure.
- Flag fake "selling fast" or stock badges, countdowns that reset, or invented best-seller labels.
- Do not hide shipping or fees until checkout; a one-line summary on the category page is enough.
