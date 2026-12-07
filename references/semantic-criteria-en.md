# Semantic criteria (English short-form)

The script layer counts surface patterns. These four checks need sentence
meaning; judge each candidate on its own, against the closed criteria below —
not on overall vibe. When unsure, use the fallback label. Never invent labels.

## 1. Template skeleton reuse (batch check)
Look at a whole batch of replies together. If the same skeleton recurs —
same opener slot, same bridge, same tail shape — with only the nouns swapped,
that is the single strongest AI tell in short-form work.
- Label: `skeleton-repeat` when one skeleton appears ≥3 times in a batch of ≤10.
- Fix: rewrite the repeats so each reply starts from the specific detail it
  answers. Do not rotate in a different stock skeleton; that is the same
  disease with new paint.

## 2. Hollow agreement
A reply that only agrees ("so true", "this.", "exactly") without adding a
concrete detail from the other person's post.
- Label: `hollow` when the reply contains no noun or fact traceable to the
  target post.
- Fix: keep the warmth, add one specific detail. Pure praise still gets a
  reply (house rule), but it must touch something real in their post.

## 3. Abstract tricolon
Script flags "X, Y, and Z". Judge the items: concrete things (eggs, keys,
the 6 train) are human; abstract nouns stacked for rhythm (growth, balance,
and harmony) are a tell.
- Label: `abstract-tricolon` when ≥2 of the 3 items are abstract nouns and
  the list adds rhythm but no information.
- Fix: keep the one item that matters, cut the other two, or replace with a
  concrete scene.

## 4. Uniform rhythm (whole-text only)
For posts longer than ~4 lines: near-identical sentence lengths and a
summary sentence at the end read as machine-made.
- Label: `uniform-rhythm` when sentence lengths vary by less than ~30%
  across the post AND it ends with a verdict/summary sentence.
- Fix: report only unless the author asks. Do not manufacture randomness;
  suggest merging or splitting one sentence at the real emphasis point.

## 5. Closing-verdict tails (batch check)
A reply that ends on a verdict about the detail instead of the detail
itself. One instance is ordinary speech — judge only when a batch repeats
the same tail shape.
- Label: `thats-tail-repeat` when ≥3 replies in a batch of ≤10 end on a
  "that's…" verdict ("that's the good side of this app", "that's backwards",
  "that's how bad it's gotten", "thats a saturday combo done right",
  "that's the part that actually matters" — 5 instances 2026-12-06,
  first 3 in one batch, QA observation family, not a case;
  +1 on 2026-12-07, family now 6: MU334 @joao_jr_oficial
  "and thats the boring part").
  Fix: end on the detail; cut the verdict.
- Label: `says-everything-repeat` when ≥2 replies in a batch repeat the
  "X says it all / says everything / tells you everything" verdict
  ("that crystal palace row in the table says everything about united
  right now", "the smile says everything", "that tiri kuwinner chat at
  19:57 says it all lol", "that gap tells you everything about how wild
  those yearly swings really are" — 4 instances 2026-12-06, QA family
  count 7, observation only; +2 on 2026-12-07, family now 9:
  MU334 @tedzcom_ "that nothing wey i never do for money line says
  it all", EN230 @CourageOFNow "and that obama shrug gif says it all").
  Fix: say what was actually seen; cut the verdict.
- The script layer does not count these tails: "that's…" and "says
  everything" are everyday speech, and a regex would fire on genuine
  human text. Count them here, by hand, per batch.
- Position decides: a mid-sentence "says everything" / "that's…" is
  not a closing tail — the tail is what the sentence ends on
  (2026-12-07: MU335 @EbimoRoyalty "that side eye on the rainbow dog
  says everything", tail "dodo is elite", not counted; MU336
  @Ababoy515 "thats the bit everyone skips", tail "when they complain
  about the top", not counted). "says a lot" is not family wording
  (MU335 @Saniartist1, not counted).

## 6. Quote-bridge variant families (batch check)
Two frame families the script counts (grade F, watch only); judge the
batch count here, against the QA rulings below. One instance is ordinary
speech — the tell is repetition inside one batch.
- Label: `is-the-kind-of-repeat` — "is / that's the … kind of …"
  (family 17 as of 2026-12-07; MU345 put 3 in one batch, the highest
  single-batch density on record: @LoX773 "that's the kind of sunday
  that makes the slow start easy to forget", @HReagash "is the kind of
  advice that actually sticks", @mrtimo221476 "is the kind of upset
  that makes a season"). Status: watch — if any line puts ≥2 in the
  next batch, QA opens a short-phrase-block case.
  Counting: "that's the kind of" counts (is contracted); bare "that
  kind of" without is does not. "its own kind of healing" (EN239
  @natalie87877981) and plural "very different kinds of bad news"
  (EN239 @Katakatahatiind) are not the form.
  Fix: rewrite the repeats so each reply starts from the specific
  detail it answers.
- Label: `is-the-part-that-repeat` — "is / thats the part that …"
  (family 15 as of 2026-12-07: core 9 + variant 6. The 6 variants:
  EN227 @AmitNationlist "is the part that stings most", EN228
  @mafftopia "is the part that should worry everyone", MU334
  @ShetolIslam "is the part that makes…", EN229 @puppet0582 "is the
  part that actually makes it click", EN231 @Fayglow145 "thats the part
  nobody puts in their morning routine posts", EN231 @AGIDaedalus "is
  the part that stings"). Cap: at most 1 per batch, counting
  mid-sentence occurrences too (main-dialogue ruling, 2026-12-07,
  QA 19,724). The relative "that" may be elided ("thats the part
  nobody puts…") — still the form. Since the ruling, every batch's
  frame check passed (EN232–EN241, MU337–MU345); explicitly 0 variants
  in EN235, MU339, EN239, MU345.
  Exclusions: "part" as subject ("part is what makes…"); partitive
  "is the hardest part of the whole thing" (MU336 @i_am_marvel__);
  "that part alone" as a subject phrase (EN231 @American_Shogun);
  "is the exact cost" (MU334 @hibee22, exact variant).
  Fix: react to the detail itself; do not frame it as a part.

## Not tells (rejected rules — report at most, never edit for these alone)
- Contractions, lowercase, small typos: human signals in our house style, keep.
- One em dash in a long post: a fingerprint of some models, not a defect.
  (In @Bagel8343 replies it is banned by house rule — that is a style rule,
  not an AI-tone finding.)
- Ending a post with a genuine question the author actually wants answered.
- The word "just" by itself.
- Comparative "says more than…" ("says more than any bio ever could") is
  not the says-everything family; it compares, it does not verdict.
- "part" as subject ("part is what makes…") is not the "is the … part"
  frame; the frame needs "is the … part" in that order.
- "the kind of thing" without "is" is not the "is the … kind of" variant.
- Mid-sentence "that's because…" is not a closing "that's…" tail.
- The adjective "honest" ("the only honest way") is not the adverb
  "honestly"; only the adverb repeats as a tell.
