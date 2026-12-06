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
  first 3 in one batch, QA observation family, not a case).
  Fix: end on the detail; cut the verdict.
- Label: `says-everything-repeat` when ≥2 replies in a batch repeat the
  "X says it all / says everything / tells you everything" verdict
  ("that crystal palace row in the table says everything about united
  right now", "the smile says everything", "that tiri kuwinner chat at
  19:57 says it all lol", "that gap tells you everything about how wild
  those yearly swings really are" — 4 instances 2026-12-06, QA family
  count 7, observation only).
  Fix: say what was actually seen; cut the verdict.
- The script layer does not count these tails: "that's…" and "says
  everything" are everyday speech, and a regex would fire on genuine
  human text. Count them here, by hand, per batch.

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
