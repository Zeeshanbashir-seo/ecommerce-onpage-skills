# Business fact base

The page can only promise what the business can back up. Before writing any replacement copy or structured data values, check the fact base. Diagnosis (the pain map and the gaps) can start without it. Fixes cannot.

Contents:
1. Where facts come from
2. Building the fact base
3. Asking the user
4. Using facts in copy and markup
5. Template

## 1. Where facts come from

Use these sources, in this order of trust:

1. **Confirmed by the merchant:** facts the user states in the conversation, or documents they share (spec sheets, policy pages, supplier data, brand guide, a saved `business-facts.md`).
2. **From the merchant's own site:** facts on the store's own pages (the product page, shipping, returns, warranty, FAQ, about, contact). Record the URL. Treat these as unconfirmed until the user confirms them, because pages go out of date.
3. **Missing:** anything else. Never fill it from memory, from a competitor's page, or from what is "typical" for the product type.

Facts from other websites (manufacturer pages, marketplaces) can be noted as leads for the merchant to confirm, never used as confirmed facts.

## 2. Building the fact base

1. Look for `business-facts.md` in the project (older projects may have `ecommerce-context.md`). If it exists, read it and check its date.
2. If there is no file, draft one. Fetch the merchant's own product, shipping, returns, warranty and contact pages if you have a tool for it, and fill in what they state, with the URL beside each fact.
3. Compare the facts with the page under audit and the customer evidence. Contradictions (the page says 2-3 day delivery, reviews say 12 days) go to the top of the questions.
4. Mark each fact **Confirmed**, **From site** (with URL) or **Missing**.

## 3. Asking the user

- Ask before recommending, not after. Ask once, in one grouped message, only for facts the planned fixes need and that are Missing or contradicted.
- Group questions by topic (product specs, delivery, returns, proof, claims you cannot make). Keep each answerable in a line.
- Invite documents: "If you have a spec sheet, policy page or review export, share it instead."
- If the user wants to skip the questions, continue. Use placeholders marked **[needs merchant confirmation]** and list them under "Could not verify".
- At the end, offer to save the confirmed facts as `business-facts.md` so the next audit does not ask again.

## 4. Using facts in copy and markup

- Replacement copy uses Confirmed facts, and From site facts only where the report names the source page.
- Missing facts become placeholders in copy, for example "Fits laptops up to [needs merchant confirmation] inches".
- Structured data uses only Confirmed or From site values that also appear on the page. A missing value means the property is left out, not filled with a placeholder.
- Regulated claims (health, safety, side effects, environmental claims, certifications) need Confirmed status and the merchant's own wording.

## 5. Template

```
# Business facts
Last updated:  |  Updated by:

## Store
Name and URL:
Platform:
Markets served and currency:
Contact options:

## Product facts (one block per product or range)
Name, model, SKU, GTIN or MPN:
Variants (size, colour, material) and whether each has its own URL:
Key specs with units:
Materials:
Compatibility (devices, sizes, parts):
What it is for, and who it is not for:
Care and maintenance:
Certifications or test results (with evidence):
Warnings or limits:

## Offer
Price logic (tax, shipping included or not):
Active discounts and their real terms:

## Delivery
Cost or free-shipping threshold:
Dispatch and delivery times by region:

## Returns and warranty
Return window, condition, who pays, how to start:
Warranty length and what it covers:

## Proof
Where reviews are collected, current count and average:
Awards or press (verifiable only):

## Positioning
How we differ from our closest competitors (facts, not adjectives):
Claims we cannot make:
Brand voice in three words:
```

Anything blank is Missing.
