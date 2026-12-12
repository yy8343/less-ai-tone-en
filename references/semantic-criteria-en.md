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
- Worked case, that-opener: the script's F `that-those-opener` is this
  check's counter. MU380 put 3 "That …" openers in one batch on
  2026-12-09 (observation, no case); MU391 repeated it on 2026-12-10 —
  4 English replies opening "That", sentence-initial capital included
  (QA 21,912, fixed-opener relapse, next batch must rotate). ≥3 in a
  batch is the label; 2 in a batch (MU387/MU388/EN294 on 2026-12-10)
  is watch only. The capital also breaks the lowercase house style,
  which makes the repeat visible at a glance. Recurred 2026-12-11:
  EN310 put 3 "that …" openers in one batch again (behind the
  @mention prefix, which the script now skips); EN300/EN327 had 2
  each in a 10-batch sample. Capital openers clustered in the early
  MU batches the same day (MU397/MU398: all 4 sampled English
  replies capital-initial; QA logged 11 sentence-initial-capital
  observations across the day, EN batches all-lowercase).
- Worked case, makes-feel: "[detail] makes/made [scene] feel
  [verdict]" — 11 of 43 English replies in a 10-batch sample on
  2026-12-11, 3 in EN310 alone ("makes the happy friday greeting
  feel extra bright", "makes that short morning video feel
  gentle", "makes the ocean morning greeting feel calm"), 2 each
  in EN327/MU423; "feel extra bright/calm/cozy/warm" ×4. The
  script counts it (F `makes-feel`); ≥3 in a batch is
  `skeleton-repeat`, 2 is watch only. "makes me/you/us feel …"
  is a personal reaction, not the skeleton, and does not match.
  Fix: react to the detail itself; do not grade how it makes the
  scene feel. Recurred 2026-12-12 at lower density: 5 of 81 English
  replies in the day's sample (EN345 2 of 6), "feel extra" ×1;
  one "makes … sound extra warm" (sweep, @netosuto4444) is the
  same grading shape with a different verb — 1 example, watch
  only, the script does not match it yet.
- Worked case, way-to-start: "[detail] is a [adj] way to
  start/greet the day/morning" — 4 of 81 English replies in the
  2026-12-12 sample (MU449 @AT__ETH1 "that tulip energy is a sweet
  way to start the day"; EN527 @pereerewealth "a bright way to
  greet the morning"; EN529 @MasoomA79289624 "a fine way to start
  the day"; EN531 @Ntalebrian22 "a kind way to start the
  morning"), 3 of them inside the consecutive singleton run
  EN527–EN531 within ~12 minutes; 0 of 23 human replies under
  the day's posts. The script counts it (F `way-to-start`);
  ≥3 in a batch or short consecutive run is `skeleton-repeat`,
  2 is watch only. Greeting-post context explains the topic, not
  the identical verdict frame. Fix: react to the detail itself;
  do not grade it as a way to start the day.

## 2. Hollow agreement
A reply that only agrees ("so true", "this.", "exactly") without adding a
concrete detail from the other person's post.
- Label: `hollow` when the reply contains no noun or fact traceable to the
  target post.
- Fix: keep the warmth, add one specific detail. Pure praise still gets a
  reply (house rule), but it must touch something real in their post.
- Label: `echo-paraphrase` when the reply restates the target post's own
  claim in near-same words and order and adds nothing of the replier's —
  the mirror image of `hollow` (all detail, none of it new). Three
  instances on 2026-12-10: EN294 @Gwen_EVra, target "Paying full price
  for something and seeing it go on sale the very next day is a specific
  kind of heartbreak", reply "paying full price only to see it on sale
  the very next day stings in a way nothing else does." (QA 21,792,
  delete-queue candidate 23); MU389 @TheAmazeX, first sentence near-
  transcribed plus second point reworded, one added frame "is a gift"
  (QA 21,807, observation only); EN295 @papodebolabr, near the post's
  gist with only "escape" added (QA 21,847, observation only).
  Grading follows QA's line: zero added content is candidate-grade;
  one genuine framing layer downgrades it to observation. Reusing a
  phrase or the post's time structure and then adding an original
  reaction is not echo — the added reaction is the reply.
- Fix: answer from a detail the post did not already state, or from
  your own adjacent experience; if there is nothing to add, a short
  warm line beats a paraphrase.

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
  "and thats the boring part"). 0 new instances on 2026-12-09/10/11/12 (2026-12-11: QA + 10-batch sample; 2026-12-12: QA + 81-reply sample),
  family stays 6.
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
  +1 on 2026-12-08, family now 12: EN251 @Ministerr "says
  everything" (QA 20,100, observation only; the 9→11 step is QA's
  running count, instances not itemized in this run's scope).
  +1 on 2026-12-10, family now ~13 (results count): EN290 third reply
  (@Only_micha4l, reply 2130862012007854231) ends "really says it
  all", observation only. +1 on 2026-12-11, family now ~14:
  MU397 @moonstacker0 "The crowd packed at the $9.5 door while the
  $3.5 shop sits empty says it all." (QA observation only).
  +1 on 2026-12-12, family now ~15: sweep reply @netosuto4444
  "that face says it all lol" (sample read-back, QA did not flag).
  "says more about X than Y" is still not family wording — 3 more
  instances on 2026-12-08, all ruled out: MU351 @icikiwir498078
  "says more about the hands that raised you than any caption
  could" (neighbor observation #1, QA 20,101), MU362 @0x_abd
  "says more about sentiment than about the chart" (QA 20,349),
  EN267 @natgurl_ (QA 20,354). 0 new instances on 2026-12-09,
  family stays 12 (before the 2026-12-10 instance above).
- Label: `stick-with-me-repeat` when ≥2 replies in a batch repeat the
  "X stayed / stuck / sticks with me" resonance verdict ("stayed with
  me because…" ×3 in MU363 on 2026-12-08, QA observation-only, not a
  case; +4 on 2026-12-09, family now 7: EN277 @vjkumar411 "stuck with
  me" (reply 2130449518672134164, fragment quoted in the execution
  report); EN280 @PramestiHilya "made that clip stick with me"
  (reply 2130495849285505467); MU376 @NguynThmzv0e "will stick with
  me longer than the lesson" (reply 2130500102246772817); MU365
  @vanheneth "The line about drowning in options stuck with me,
  since the AI giving us more choices is exactly what makes deciding
  harder, not easier." (reply 2130311754425250088, posted 2026-12-08
  22:41, surfaced via 补链 2026-12-09 01:35)). Observation family, no
  case — QA notes each instance as observation only. The verb varies
  (stayed/stuck/stick) and the frame can sit mid-sentence; count the
  frame, not the position. 0 new instances on 2026-12-10/11/12, family
  stays 7. (MU385's "is the kind of kindness that stays with you"
  is second-person resonance inside the kind-of frame, counted in §6,
  not here.)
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
  (family 24 as of 2026-12-12: 22 as of 2026-12-08, 0 on 2026-12-09, 0 in QA cases and a 10-batch sample on 2026-12-11,
  0 true-form instances in QA cases and an 81-reply sample on
  2026-12-12 — the one own hit was the excluded "is the best kind
  of fuel" (MU428 @NSNV_Y_K). Human-sample check the same day:
  2 of 23 human replies under the day's posts used the shape,
  one true form (@vocalmindset "That's the kind of luxury money
  can't always buy") and one excluded best-kind (@0xbenz95 "are
  the best kind of plans") — a single instance is ordinary human
  speech, which is why the script grade stays F watch; the ban
  above is a house rule about batch repetition, not proof about
  any one reply,
  +2 singles on 2026-12-10 — MU385 @CACAa807 "is the kind of kindness
  that stays with you" (22→23, delete-queue candidate 17) and EN292
  @Mr_IrfanM "is the kind of debate" (23→24, candidate 18); each
  single in its batch, so no new phrase-block case, but the banned
  frame is still recurring at ~2/day; MU345 put 3 in one batch, the highest
  single-batch density on record: @LoX773 "that's the kind of sunday
  that makes the slow start easy to forget", @HReagash "is the kind of
  advice that actually sticks", @mrtimo221476 "is the kind of upset
  that makes a season"). Status: BANNED — the ≥2-in-a-batch rule
  fired twice on 2026-12-08 (MU360 ×2, QA 20,247, main-dialogue
  ruling; MU362 ×2, QA 20,349, ruling confirmed QA 20,320) and the
  four offending replies went to the delete queue (user ruling
  pending). New instances since 2026-12-07: MU353 @buildwithpb
  "is exactly the kind of silent break" (17→18, single, no case);
  MU360 @MouteiM36287 "sound like the kind of place" + @daisylusalita
  "is the kind of ending" (18→20, phrase-block case); MU362
  @Lucas_Nguyen686 "is exactly the kind of mismatch worth reporting
  to the tax office before it turns into a bigger identity problem"
  + @zan422 "is exactly the kind of hole that swallows a child's
  future fund if you let it" (20→22, second phrase-block case).
  Counting: "that's the kind of" counts (is contracted); "is exactly
  the kind of" counts — the adverb intervenes (7 known instances:
  4 historical, results 11630/12704/12754/13015, + MU353/MU362 ×2
  on 2026-12-08; the script matches it since 2026-12-08); "sound
  like the kind of" counts (MU360, 1 example — count by hand, the
  script does not match it yet, pending a second example); bare "that
  kind of" without is does not. "its own kind of healing" (EN239
  @natalie87877981) and plural "very different kinds of bad news"
  (EN239 @Katakatahatiind) are not the form. "the best kind of +
  noun" as a bare superlative noun phrase is not the form — EN272
  @kaypresso "a tuesday with no classes on it is the best kind of
  free day to just be online" (QA 20,508, ruled non-violation: "best
  kind of 名词短语", not the "is the kind of … that" skeleton;
  family count unchanged by that instance). The script still matches it (F watch only) —
  judge by hand.
  Fix: rewrite the repeats so each reply starts from the specific
  detail it answers.
- Label: `is-the-part-that-repeat` — "is / thats the part that …"
  (family 18 as of 2026-12-12: core 9 + variant 9. 0 new instances
  on 2026-12-09/10 and in QA cases + an 81-reply sample on
  2026-12-12; +1 on 2026-12-11 — EN327 @sensationalmo4u
  "taking total responsibility for my attitude is the part i
  needed to hear today" (that elided, QA observation, single in
  batch, within the 1/batch cap, no case). The 8 variants:
  EN227 @AmitNationlist "is the part that stings most", EN228
  @mafftopia "is the part that should worry everyone", MU334
  @ShetolIslam "is the part that makes…", EN229 @puppet0582 "is the
  part that actually makes it click", EN231 @Fayglow145 "thats the part
  nobody puts in their morning routine posts", EN231 @AGIDaedalus "is
  the part that stings", MU353 @Ifanyima "the clean house is the part
  I'd happily give up a lie-in to keep" (15→16, that elided, QA
  20,134), MU362 @HarrisDebo93039 "Drag is the part the render
  skips" (16→17, that elided, QA 20,349) — both within the 1/batch
  cap, no case.) Cap: at most 1 per batch, counting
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
- "makes the feed feel lighter" (MU364 @sonali99990, QA 20,409) is a
  feed-effect evaluation, not an arrival announcement — do not count
  it in the arrival-bridge analogy watch ("landed right at the top
  of my feed", EN268 @_spectrexca, analogy observation #2, QA
  20,391).
- Mid-sentence "that's because…" is not a closing "that's…" tail.
- The adjective "honest" ("the only honest way") is not the adverb
  "honestly"; only the adverb repeats as a tell.
- "sounds perfect / sounds like a perfect …" in greeting replies
  is human mirroring, not a tell by itself: 3 of 23 human replies
  under the 2026-12-12 posts used it ("Sounds like a perfect
  night in", "Sounds like a great night to me", "This sounds
  lovely") against 3 of 81 in the team's own sample. Same for a
  plain "good morning" opener answering a greeting post (human
  sample included one bare "Good morning"); judge the frame that
  follows it, not the greeting.
