# Tagging guide

Turns raw comments into tags, then groups, then themes.

## 1. Set the lens
The lens is the research question from step 1. The same comment gives different tags under different lenses.

"I don't see why this costs so much when I can get it cheaper elsewhere" could be:
- **Price:** the amount
- **Value:** the reason for the amount is not clear
- **Competition:** a rival looks like the better deal

Use every tag the words support. One comment can carry several.

## 2. Round one: tag
Give each comment:
- **Lens:** perception, behaviour, motivation or anxiety
- **Type:** friction or doubt (see section 9)
- **Issue:** 2 to 5 plain words, close to the customer's own
- **Strength:** blocked, hesitated or asked (see section 5)

Do not start from a fixed list. Let the comments create the tags, then compare them with the industry file.

## 3. Round two: group
Merge tags that mean the same thing. Look for:
- what repeats
- what differs between groups of buyers
- what tends to appear together
- what comes first and what follows

Do not merge tags just to make a bigger number.

**Recount after merging.** The top tag is often not the top group, because one idea can be split across several small tags. Count people in the group, not the sum of its tags: someone who mentioned both "style" and "meaning" is one person.

## 4. Round three: themes
Write one sentence per group: "Buyers need to ___ before they will ___."
Then ask how the themes relate: which must be settled first, and which only matters afterwards? That order suggests what a page should answer first.

Label it inferred. Go back to the comments and look for any that disagree.

## 5. Strength

| Strength | Evidence needed |
|---|---|
| **Blocked** | They say they left, stopped or chose someone else because of it |
| **Hesitated** | They say it nearly stopped or delayed them |
| **Asked** | They raised it, with no sign it affected the decision |

Angry wording alone does not make a doubt "blocked".

## 6. Split "too expensive"
Never leave price as one tag when the comments allow more detail:

| What it may be | Clue |
|---|---|
| Value not clear | "Why does it cost this much?" |
| Unsure it will work | "Not sure it's worth the risk" |
| Extra costs | Delivery, fees, admin, interest |
| Cheaper elsewhere | Names or hints at another seller |
| Cannot afford it | Talks about budget or monthly limits |

No clue: tag "price, reason unknown" and suggest a follow-up question.

## 7. Keep the odd ones
Put rare, surprising or contradictory comments in a separate "small signals" list. Never delete them for being rare. A minor complaint can point to a bigger page problem that nobody describes directly.

## 8. Table format

| ID | Quote | Source and date | Exposure | Stage | Intent | Lens | Type | Issue | Group | Strength | Seen or inferred |
|---|---|---|---|---|---|---|---|---|---|---|---|

For online stores, add Trigger, Alternative and Feeling columns when comments mention them (section 6 of `industries/ecommerce.md`).

One row per comment per issue. Fill in Group in round two. Keep the same ID across rows so people are counted once.

## 9. Friction or doubt

| Type | The buyer is saying | Example | What it needs |
|---|---|---|---|
| **Friction** | "I can't do it" | The finance form will not submit | A page fix |
| **Doubt** | "I'm not sure I should" | Unsure what the final payment means for them | Proof or information |

- If one comment holds both, give it two rows.
- If it could be either, tag it "unclear" and say what would settle it.

## 10. Behaviour notes
Behaviour notes come from user tests, session recordings, heatmaps and analytics. Log them in a separate table: what happened, where, how many sessions or people, source and date.

- Use them to support or challenge a doubt that someone has put into words.
- Never create a doubt from behaviour alone. A recording shows where people stop, not what they were thinking.
- Behaviour with no matching comment goes under "What we don't know", with a poll question for that spot.
- Clear friction seen in behaviour, such as an error, can be reported as friction without a comment.

## 11. Three kinds of doubt
In the Type column, write the kind after "doubt". Each needs a different answer.

| Kind | The buyer is thinking | What settles it |
|---|---|---|
| **Fear** | "Something bad could happen" | Protection: guarantee, returns, warranty |
| **Unknown** | "I don't have the information" | A clear answer on the page |
| **Disbelief** | "I don't believe that" | Proof from someone other than the seller |

More information does not fix disbelief. Repeating a claim more loudly can make it worse.

## 12. Keep a person in the loop
Tagging needs judgement, so it should not be left to software or to this skill alone.
- Ask the user to read at least 20 raw comments, or all of them if there are fewer, before they approve the tags.
- For important decisions, have a second person tag the same 20 without seeing the first set. Where they disagree, the tag is unclear: rewrite it.
- With more than about 400 comments answering one question, tag a random 300 to 400 first. Add more only if new groups are still appearing.
