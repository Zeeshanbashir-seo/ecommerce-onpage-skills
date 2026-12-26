# E-commerce On-Page Skills

Agent skills for e-commerce on-page optimization of product pages and category pages that start from what shoppers are worried about, not from a checklist.

Most product page advice says "add a better title and schema." These skills first find the questions and doubts that stop a shopper from buying, check whether the page answers them where the shopper will look, and then fix the on-page elements that carry those answers.

## Who this is for

- Store owners and in-house marketers who run product and category pages
- SEOs and consultants who audit online stores
- Anyone using an AI agent that reads `SKILL.md` skills

Not for service pages or store-wide technical SEO.

## What is included

| Skill | What it does | Status |
|---|---|---|
| [`product-page-pain-audit`](skills/product-page-pain-audit) | Audits one product page for unanswered shopper objections, page-structure gaps (direct answer, differentiation, comparison, checkout reassurance, proof, related items) and on-page SEO gaps, then rewrites the weakest elements | v0.1 |
| [`category-page-pain-audit`](skills/category-page-pain-audit) | Audits one category or collection page for what stops shoppers choosing: intro, choosing help, filters in shopper language, faceted URLs, pagination, internal links | v0.1 |
| `product-page-aeo` | Making product facts easy for AI answers to cite | planned |

## What makes it different

- **Pain first.** Every finding traces to a shopper quote or a page element. Findings without evidence are labeled as hypotheses.
- **No invented facts.** The skill will not make up delivery times, warranties, specs or reviews. It marks anything needing the merchant as `[needs merchant confirmation]`.
- **Honest persuasion.** It removes uncertainty. It does not recommend fake urgency, fake scarcity or fake reviews.
- **Tested.** The skill ships with test cases in `evals/` so changes can be checked, not guessed.

## Install

**Claude Code plugin (recommended)**

Install both skills in one step (Claude Code 2.1.275 or later):

```
/plugin install ecommerce-onpage-skills --marketplace Zeeshanbashir-seo/ecommerce-onpage-skills
```

Or add the marketplace first, then install:

```
/plugin marketplace add Zeeshanbashir-seo/ecommerce-onpage-skills
/plugin install ecommerce-onpage-skills@zeeshanbashir-skills
```

The skills then run as `/ecommerce-onpage-skills:product-page-pain-audit` and `/ecommerce-onpage-skills:category-page-pain-audit`, or Claude picks them up when you ask for a product or category page audit.

**Claude Code (copy the folders instead)**

Copy the skill folder into your project or personal skills folder:

```
cp -r skills/product-page-pain-audit skills/category-page-pain-audit .claude/skills/
```

Personal skills for all projects live in `~/.claude/skills/`.

**Claude app (web or desktop)**

Zip the `product-page-pain-audit` folder (the folder itself, with `SKILL.md` inside) and upload it in the app's Skills settings. Menu names change, so look under Settings for Skills or Capabilities.

**One command (after this repo is published)**

```
npx skills add Zeeshanbashir-seo/ecommerce-onpage-skills --skill product-page-pain-audit
```

**Other agents and Python workflows**

Skills are plain-text instructions, not Python code. Agents that support the Agent Skills format can load the folder directly. If your tool does not, you can paste the contents of `SKILL.md` into the system prompt and give the agent access to the files in `references/`.

## Use it

```
Audit this product page for why it is not converting. Here is the page text and
our last 30 reviews: [paste]
```

For best results, add `business-facts.md` to your project using the template in `skills/product-page-pain-audit/references/business-fact-base.md`. The skills ask for missing facts before writing copy.

## How the skills work

- **Research:** shopper pains come from your own data first (reviews, support questions, search queries), then public reviews and forum threads read with your AI tool's web search. Every quote keeps its source link and date, no personal data is collected, and nothing is invented. See `references/pain-research-protocol.md`.
- **Business facts:** copy only uses facts you confirm or that your own site states. Missing facts become placeholders.
- **Structured data:** strictly limited to the page type. Product pages get Product, Offer, variants, real reviews and breadcrumbs. Category pages get breadcrumbs. No Event, FAQ or other filler markup, and every value must be visible on the page.

## Checking quality

Test cases live in `skills/product-page-pain-audit/evals/`. The test pages are fictional. See the evals README for how to run them.

## Contributing

Real before-and-after cases, new test files and corrections are welcome through issues and pull requests. Please remove personal and customer data from anything you share.

## License

MIT. See [LICENSE](LICENSE).

## Author

Zeeshan Bashir - [zeeshanbashir.com](https://zeeshanbashir.com)
