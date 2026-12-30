# Ecommerce SEO Skills

One library of ecommerce SEO skills for AI agents. Customer research is part of it, because a page can only answer the doubts you know about: find the pain points first, then fix the product and category pages.

Most product page advice says "add a better title and schema." These skills first find the questions and doubts that stop a shopper from buying, check whether the page answers them where the shopper will look, and then fix the on-page elements that carry those answers.

## Who this is for

- Store owners and in-house marketers who run product and category pages
- SEOs and consultants who audit online stores
- Anyone using an AI agent that reads `SKILL.md` skills

Not for service pages or store-wide technical SEO.

## The skills

One install gives you all of them. Each skill does one job, and your agent picks the right one from what you ask.

### Customer research

| Skill | What it does | Status |
|---|---|---|
| [`customer-pain-points`](skills/customer-research/customer-pain-points) | Finds and ranks customer pain points from reviews, surveys, chats and calls, with a quote behind each one, then turns the strongest customer words into headlines and copy lines. Includes ecommerce and UK automotive guides | v0.1 |

### On-page SEO

| Skill | What it does | Status |
|---|---|---|
| [`product-page-optimiser`](skills/on-page/product-page-optimiser) | Checks one product page for unanswered shopper objections, page-structure gaps (direct answer, differentiation, comparison, checkout reassurance, proof, related items) and on-page SEO gaps, then rewrites the weakest elements | v0.1 |
| [`category-page-optimiser`](skills/on-page/category-page-optimiser) | Checks one category or collection page for what stops shoppers choosing: intro, choosing help, filters in shopper language, faceted URLs, pagination, internal links | v0.1 |

### AI search

| Skill | What it does | Status |
|---|---|---|
| `product-page-aeo` | Makes product facts easy for AI answers to cite | planned |

> **New name and folders in 0.4.0:** this repository was called `ecommerce-onpage-skills`. Old links still forward here. The skill names have not changed, but the plugin is now `ecommerce-skills`, so if you installed the old plugin, remove it and install again.
>
> **Renamed in 0.3.0:** `product-page-pain-audit` is now `product-page-optimiser`, and `category-page-pain-audit` is now `category-page-optimiser`. If you installed the old ones, remove them and install again.

## Built on real projects

The reference files include situations from Zeeshan Bashir's seven years of work in ecommerce and automotive. Clients are not named, and each file says what happened, what changed and what to check on your own store.

- [Ecommerce scenarios](skills/customer-research/customer-pain-points/references/industries/ecommerce-scenarios.md)
- [Automotive scenarios](skills/customer-research/customer-pain-points/references/industries/automotive-scenarios.md)

They help the skills ask better questions. They are never used as evidence about your customers.

## What makes it different

- **Pain first.** Every finding traces to a shopper quote or a page element. Findings without evidence are labeled as hypotheses.
- **No invented facts.** The skill will not make up delivery times, warranties, specs or reviews. It marks anything needing the merchant as `[needs merchant confirmation]`.
- **Honest persuasion.** It removes uncertainty. It does not recommend fake urgency, fake scarcity or fake reviews.
- **Tested.** The skill ships with test cases in `evals/` so changes can be checked, not guessed.

## Install

**Claude Code plugin (recommended)**

Install all the skills in one step (Claude Code 2.1.275 or later):

```
/plugin install ecommerce-skills --marketplace Zeeshanbashir-seo/ecommerce-skills
```

Or add the marketplace first, then install:

```
/plugin marketplace add Zeeshanbashir-seo/ecommerce-skills
/plugin install ecommerce-skills@zeeshanbashir-skills
```

The skills then run as `/ecommerce-skills:customer-pain-points`, `/ecommerce-skills:product-page-optimiser` and `/ecommerce-skills:category-page-optimiser`, or Claude picks them up when you ask about customer pain points or a page audit.

**Claude Code (copy the folders instead)**

Copy the skill folder into your project or personal skills folder:

```
cp -r skills/customer-research/customer-pain-points skills/on-page/product-page-optimiser skills/on-page/category-page-optimiser .claude/skills/
```

Personal skills for all projects live in `~/.claude/skills/`.

**Claude app (web or desktop)**

Zip the folder of the skill you want, such as `customer-pain-points` (the folder itself, with `SKILL.md` inside) and upload it in the app's Skills settings. Menu names change, so look under Settings for Skills or Capabilities.

**One command**

```
npx skills add Zeeshanbashir-seo/ecommerce-skills
```

To install one skill only, add its name:

```
npx skills add Zeeshanbashir-seo/ecommerce-skills --skill product-page-optimiser
```

**Other agents and Python workflows**

Skills are mostly plain-text instructions. `customer-pain-points` also has one small Python script that counts tagged comments. Agents that support the Agent Skills format can load the folder directly. If your tool does not, you can paste the contents of `SKILL.md` into the system prompt and give the agent access to the files in `references/`.

## Use it

Find the pain points:

```
Here are 40 answers from our exit poll. What is stopping people from buying?
[paste, with names and contact details removed]
```

Then fix the page:

```
Audit this product page for why it is not converting. Here is the page text and
our last 30 reviews: [paste]
```

For best results, add `business-facts.md` to your project using the template in `skills/on-page/product-page-optimiser/references/business-fact-base.md`. The skills ask for missing facts before writing copy.

## How the skills work

- **Research:** shopper pains come from your own data first (reviews, support questions, search queries), then public reviews and forum threads read with your AI tool's web search. Every quote keeps its source link and date, no personal data is collected, and nothing is invented. See `references/pain-research-protocol.md`.
- **Business facts:** copy only uses facts you confirm or that your own site states. Missing facts become placeholders.
- **Structured data:** strictly limited to the page type. Product pages get Product, Offer, variants, real reviews and breadcrumbs. Category pages get breadcrumbs. No Event, FAQ or other filler markup, and every value must be visible on the page.

## Checking quality

Test cases live in each skill's `evals/` folder. The test pages are fictional. See the evals README for how to run them.

## How skills are built and tested

Every skill follows the [skill framework](docs/skill-framework.md): one job, real work first, evidence before advice, and pass or fail test cases. You can use it for your own skills.

## Contributing

Industry experts, researchers, copywriters and developers are welcome, and accepted contributions are credited. Start with [CONTRIBUTING.md](CONTRIBUTING.md). Real before-and-after cases, new test files and corrections are welcome through issues and pull requests. Industry guides for `customer-pain-points` are especially useful: copy `skills/customer-research/customer-pain-points/references/industries/ecommerce.md` as a starting point. Please remove personal and customer data from anything you share, and only share comments you have the right to share.

## License

MIT. See [LICENSE](LICENSE).

## Author

Zeeshan Bashir - [zeeshanbashir.com](https://zeeshanbashir.com)
