# Skill framework

How skills in this repository are built, used and tested. Use it for your own skills too.

Influenced by [BenAI's open-source skill creator](https://github.com/naveedharri/benai-skills) (MIT). The wording and the evidence rules here are ours. BenAI has not reviewed or endorsed this framework.

## Principles

1. **One job.** Say what the skill does in one sentence. If it takes "and" to be accurate, it is two skills.
2. **Real work first.** Do the task by hand, then write the skill from what happened, including the judgement calls and the mistakes.
3. **Evidence before advice.** Every finding points to a customer's words, a page element or a confirmed fact. Guesses are labelled.
4. **Small main file.** `SKILL.md` holds the trigger, the steps and which file to open. Detail lives in `references/`, one purpose per file.
5. **A person decides.** The skill stops for approval where a wrong turn would be costly, and before anything is sent, published or deleted.
6. **Tested, not assumed.** Each skill ships with test cases, and failures are recorded.
7. **Reusable.** No client names, private data or steps that only work for one business. Business details go in a file the user fills in.

## Build

1. **Choose the job.** Pick something you repeat, or keep correcting AI on. Write the one sentence.
2. **Do it once for real** with the person who knows the work best. Note every correction.
3. **Write the steps** in the order they happened. Mark where a person must approve.
4. **Move detail out** into reference files, and say in the step when to open each one.
5. **Cut.** Delete any line that would not change what the AI does. Keep each rule in one place only.
6. **Test** using the section below.

## Use

1. Start with real material, such as comments, page text or an export. Remove personal details.
2. Say what decision you need to make.
3. Check the evidence before the advice.
4. Correct it out loud. Good corrections become rules, once a person approves them.
5. Save strong results as examples, if you have the right to share them.

## Test (evals)

Put 3 or more cases in `evals/evals.json`. Include:
- **A normal case:** good input, a clear request
- **A thin case:** little or no evidence. It should say so and not invent any
- **A trap:** a request it should refuse or redirect, or misleading input

For each case, write what a good answer must do as pass or fail lines. "Ranks laptop fit first, with 4 people" can be checked. "Gives a good analysis" cannot.

1. **Baseline:** run the request without the skill. If the result is just as good, the skill is not needed.
2. **Fresh chat:** run it again with the skill, in a new chat with nothing carried over.
3. **Score** every line. A case passes only if every line passes.
4. **Check the process:** did it follow the steps and open the right files?
5. **Fix one thing, then run again.**
6. **Record** the date, model and result in the skill's `evals/README.md`, including failures.

## Ready to share

- [ ] The job fits in one sentence
- [ ] The description says what it does, when to use it and when not to
- [ ] Every reference file is opened by a step
- [ ] It says "I don't know" when evidence is missing
- [ ] At least 3 test cases, with one recorded run
- [ ] No personal, client or copyrighted material
- [ ] Contributors and sources are credited
