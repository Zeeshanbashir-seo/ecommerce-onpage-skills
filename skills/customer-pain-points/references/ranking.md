# Ranking and report

## 1. Rank in this order
Pain points come as doubts and friction (see `tagging-guide.md`). Rank the doubts. List friction separately, because it needs a page fix and not an answer.

1. **Strength:** "blocked" first, then "hesitated", then "asked". A doubt holds a level only if at least 2 people reach it.
2. **People:** within each level, the number of separate people at that level or stronger, then the total. Count a person once per doubt.
3. **Spread:** more than one source or method ranks above a single source.
4. **Recency:** newer first if still tied.

If intent has shifted, rank only comments made after the shift.

A doubt raised by one person goes to small signals, however strongly they put it.

For more than 30 comments, save the tags as a CSV with the columns id, source, type, issue, group and strength, then run `scripts/count_tags.py`. Adjust its confidence by hand for behaviour notes and for evidence against the doubt.

Behaviour notes that match a doubt count as one extra source. They never add to the number of people. If behaviour contradicts a doubt, say so beside it and lower the confidence one level.

Do not invent a combined score. Show the order and the reason for it.

A doubt raised by many but only ever "asked" may still matter. Flag it if it sits just before the page action.

## 2. Set confidence

| Confidence | Needs |
|---|---|
| **High** | 5 or more people, from 2 or more sources, with no strong evidence against it |
| **Medium** | 5 or more people from one source, or 3 or 4 people from several |
| **Low** | Anything less |

These are working thresholds, not statistics. With fewer than 200 answers, do not claim how common a doubt is among all buyers.

## 3. Turn each top doubt into something to test
"Because [evidence], we think [change] will help [buyer situation] to [action]. We will know by [measure]."

A well-supported doubt can still be the wrong thing to fix. Answering an objection does not always change behaviour. If tests on the top doubts fail, go back to motivations and small signals before trying more versions of the same fix.

Choose a measure that fits the business. It may be order value, repeat purchase or enquiry quality rather than conversion rate.

## 4. Report format

### Answer
[Two sentences: the doubt to deal with first, and how sure we are.]

### Based on
[Number of people, sources, methods, dates. Who is missing.]

### Ranked pain points: doubts
| Rank | Doubt | Strength | People | Sources | Confidence | Best quote |
|---|---|---|---|---|---|---|

### For the top three
- **They want to:** the goal or job, or "unknown"
- **They said:** quote with source and date
- **It may mean:** labelled inferred
- **Kind:** fear, unknown or disbelief
- **Who:** buyer situation, if known
- **What would settle it:** the information or proof they need
- **To test:** using the sentence in section 3

### What has changed
[Any shift in intent, with dates and evidence. Otherwise "No shift found" or "Not enough dated comments to tell".]

### Pain points: friction to fix
| Problem | Where | Evidence | People or sessions |
|---|---|---|---|

### Small signals
[Rare or contradictory comments worth watching.]

### What we don't know
[Gaps, and the one question to ask next.]

Keep the report to one page plus the evidence table.

### Quote bank, only if asked
For each ranked doubt, up to 5 exact quotes that say it best, each with ID, source and date. Add quotes about triggers, alternatives and what buyers loved under their own headings. Mark each one "private" or "permission given". Private quotes can guide copy but cannot be published as testimonials.

## 5. Final check
- Every doubt has a real quote with a source.
- Counts match the evidence table.
- Seen and inferred are not mixed.
- Friction is not in the doubt ranking, and no doubt rests on behaviour alone.
- No personal details remain.
- A percentage never appears without the number of people.
