# Store context template

Save a filled-in copy as `ecommerce-context.md` in your project. Skills read it so the agent does not ask the same questions every time. Keep answers short and factual.

```
# Store context

Store name and URL:
Platform (Shopify, WooCommerce, other):
Main product types:
Typical price range and currency:
Markets and countries served:

## Customers
Who buys (and why, in one line):
Top customer questions we hear:
Common reasons for returns:
Common complaints in reviews:

## Policies (exact facts only)
Shipping cost and time:
Return window and who pays:
Warranty:
Contact options:

## Constraints
Claims we cannot make (legal or regulated):
Brand voice in three words:
```

Anything left blank is treated as unknown. The skill will mark copy that depends on it as [needs merchant confirmation].
