# Less AI Tone — English

An English adaptation of [Lieflat Less AI Tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone) （去AI味）, rebuilt for English **short-form** writing: X posts, replies, and other short social text.

The original skill is excellent — and Chinese-only. Its corpus (5.2M characters), its detector patterns, and its rule catalog were all measured on Chinese prose; its English README is a documentation translation, not a working English version. This adaptation keeps the original's method and rebuilds the catalog for English.

## What carries over (the method)

1. **Detect first, edit later.** A script pass flags what regex can count; a semantic pass judges what needs meaning. The output is a readable report with located examples and a concrete fix per item — then it stops.
2. **Rewrite only after confirmation.** Minimal edits, facts and voice preserved, nothing deleted just to sound natural.
3. **Re-run and compare.** Before/after counts, with kept items and their reasons still on record.

## What is new (the English short-form catalog)

- **Script layer** (`scripts/detect_en.py`): not-X-but-Y and it's-not-just constructions, em dashes, stock filler lexicon (delve, tapestry, in today's fast-paced world…), hollow transition openers, generic cheer openers, quote-bridge frames ("the part about…", "…is the best part"), summary/toast tails, tricolon candidates, intensifier stacking.
- **Semantic layer** (`references/semantic-criteria-en.md`): skeleton reuse across a batch of replies, hollow agreement with no concrete detail, abstract tricolons, uniform rhythm — plus an explicit list of *rejected* rules (things that are not tells, e.g. contractions and lowercase are human signals here).

Grades: **A** mechanical pattern, fix by default · **B** strong short-form tell, propose a fix · **F** fingerprint/watch item, report only — batch-level repetition is what makes an F item real.

See `examples/` for a sample input and its detector report.

## Install

Ask an AI assistant that supports Agent Skills to install this repo, or clone it into your skills directory:

```bash
git clone https://github.com/yy8343/less-ai-tone-en.git
```

Then give the assistant a finished English draft (one post/reply per line works best). It will report first; reply "apply the suggestions" to proceed.

## Scope and honesty notes

- Calibrated for short-form text (1–10 lines). For long-form English prose the catalog helps but thresholds are uncalibrated — the skill says so in its own reports.
- A pattern match is a screening signal, not proof of machine authorship.
- Counts from this detector are **not** comparable to the Chinese original's.

## Attribution and license

Derived from [larashero3-dotcom/lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone) under CC BY-NC 4.0. Changes: rule catalog rebuilt for English short-form text, new detector script, new semantic criteria, method and report workflow retained. This adaptation is likewise licensed [CC BY-NC 4.0](LICENSE) — non-commercial use with attribution. For commercial use of the original work, see the original author's licensing page.
