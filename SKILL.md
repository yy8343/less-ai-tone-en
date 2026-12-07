---
name: less-ai-tone-en
description: English adaptation of Lieflat Less AI Tone （去AI味 v2), rebuilt for English short-form text (X posts and replies). Script pass flags countable patterns (not-X-but-Y, em dashes, filler lexicon, stock openers, quote-bridge frames), semantic pass judges skeleton reuse, hollow agreement, abstract tricolons and rhythm. Report first with located examples and concrete fixes; rewrite only after the user confirms; re-run detection and show before/after. Adapted 2026-12-05 at the user's order after verifying the original skill ships no functional English version (its corpus, rules and detector are Chinese-only; README.en.md is documentation translation only).
---

# Less AI Tone — English (adaptation)

Derived from Lieflat Less AI Tone (larashero3-dotcom/lieflat-less-ai-tone,
CC BY-NC 4.0). The original's method transfers; its rule catalog does not —
it was measured on 5.2M characters of Chinese prose. This adaptation keeps
the method and rebuilds the catalog for English short-form writing, which is
where our AI-tone problem actually lives (short posts and replies: fixed
openers, skeleton replies, repeated tails).

## Method (unchanged from the original)

1. **Detect first, edit later.** Run the script pass, then the semantic pass.
   Deliver a readable report: what was found, where (quoted, locatable),
   how many, and a concrete fix per item. End the turn there.
2. **Wait for confirmation.** No rewriting before the user replies. "Apply
   the suggestions" is enough; the user may also narrow the scope.
3. **Rewrite minimally.** Smallest change that removes the tell. Preserve
   facts, qualifiers and the author's voice. Never delete information to
   make a sentence sound natural.
4. **Re-run and compare.** Detection again on the rewrite; report
   before/after counts.

Discipline carried over: a research-level pattern is a screening signal, not
proof about a single text; per-instance counts stay in the record even when
an item is kept, with the reason for keeping it; whole-text distribution
measures (rhythm) are reported as values, never dressed up as per-line errors.

## Layer 1 — script pass

```bash
python3 scripts/detect_en.py <file|-> [--json]
```

Grades: A = mechanical pattern, propose fix by default. B = strong
short-form tell, propose fix with the located example. F = fingerprint /
watch item, report only (batch-level repetition is what makes F items real).

Catalog (v3, 2026-12-07): not-X-but-Y and it's-not-just families, em dash, stock filler
lexicon (delve, tapestry, landscape, testament to, in today's fast-paced
world…), hollow transition openers, generic cheer openers, quote-bridge
frames ("the part about…", "…is the best part") and their variants
("is/that's the … kind of", "is/thats the part that …" — watch only, incl.
contracted forms), tbh tails (watch only), honestly repetition
(watch only), summary/toast tails, tricolon candidates, intensifier
stacking, that/those openers (watch only).

## Layer 2 — semantic pass

Judge candidates against `references/semantic-criteria-en.md`: skeleton
reuse across a batch, hollow agreement, abstract tricolons, uniform rhythm,
closing-verdict tails ("that's…" / "says it all" families, batch check).
Closed labels only; unsure → fallback label; keep the per-item record.

## Example house integration (one team's style rules, on top of detection)

The catalog above is general. A team can pin its own style rules on top;
this is the set the originating team uses for its English X account —
treat it as an example to adapt, not as part of the method:
- Replies: one sentence, one concrete detail, lowercase casual, contractions
  welcome, small imperfections fine. Em dash banned outright.
- No fixed openers; openers rotate by hand, every time. Same phrase block at
  most once per batch.
- No quote-bridge frames, no summary tails.
- A flagged batch is not closed by saying it was fixed: originals are
  spot-checked next round.

## Scope and limits

- Built for posts and replies (1–10 lines). For long-form English prose the
  catalog still helps but thresholds are uncalibrated — say so in the report.
- Published as an open adaptation under the original's CC BY-NC 4.0 terms,
  with attribution (see README). It is not the original skill and its counts
  are not comparable to the Chinese version's.

## Changelog

- 2026-12-07 — Daily update from 2026-12-07 production evidence (QA ledger
  19,700–20,031; EN225–EN247, MU331–MU347, sweep batch 2, posts 249–253):
  (1) script `quote-bridge-variant` now matches contracted forms —
  "that's the kind of" (MU345 @LoX773, 1 of the batch's 3 kind-of cases)
  and "thats the part that" (EN231 @Fayglow145) were missed by the old
  regex; family counts now kind-of 17 (MU345 3 in one batch, highest
  single-batch density, watch — ≥2 in the next batch opens a
  short-phrase-block case, QA 19,939–19,940) and part-that 15 (core 9 +
  variant 6, cap 1/batch incl. mid-sentence, main-dialogue ruling QA
  19,724); (2) semantic criteria §6 new — quote-bridge variant families
  with batch rules, examples and exclusions ("its own kind of healing",
  "kinds of" plural, bare "that kind of", partitive "is the hardest part
  of…", "that part alone", "is the exact cost"); (3) semantic §5 tallies
  updated — that's-tail ×6 (+MU334 "and thats the boring part"),
  says-everything ×9 (+MU334 "that nothing wey i never do for money line
  says it all", +EN230 "and that obama shrug gif says it all"); position
  rule added (mid-sentence "says everything" / "that's…" is not a closing
  tail; "says a lot" is not family wording). No change: honestly 0 and
  tbh tails 0 across all of today's batches; no new pattern reached the
  ≥2-example bar. Chinese-line families ("再来看看" ×3, "刷到"桥,
  "我在这儿" ×8) are out of scope for this English skill.
- 2026-12-06 — Daily update from 2026-12-06 production evidence (QA ledger
  item-61 families; EN199/EN202/EN204/EN211/EN218, MU293/MU296/MU298/MU300/
  MU324): (1) script +F `tbh-tail` — EN211 batch, 4/6 replies end in "tbh";
  (2) script +F `honestly-repeat` — family count 11, team now caps honestly
  at ≤1/batch; (3) script +F `quote-bridge-variant` ("is the … kind of" /
  "is the part that …") — "is the best kind of partner" (EN204) +
  "is the kind of stat that ends arguments by itself" (EN218, family #13) +
  "is the part that hits hardest" (MU324, frame family #9); (4) semantic
  criteria §5 closing-verdict tails — "that's…" tail ×5 and
  "says it all / says everything / tells you everything" ×4, both QA
  observation families, judged at batch level only; precision exclusions
  added (comparative "says more than…", subject "part is what makes",
  "the kind of thing" without "is", mid-sentence "that's because…",
  adjective "honest"). Not added, watched only: "caught my eye" (family 2,
  ordinary idiom), "would be the … part" (1 instance), "lol" tail (2 in
  EN211, too common in human text). Chinese-line families ("你这儿",
  路过桥, 到访宣告) are out of scope for this English skill.
