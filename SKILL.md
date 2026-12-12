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

Catalog (v8, 2026-12-12): not-X-but-Y and it's-not-just families, em dash, stock filler
lexicon (delve, tapestry, landscape, testament to, in today's fast-paced
world…), hollow transition openers, generic cheer openers, quote-bridge
frames ("the part about…", "…is the best part") and their variants
("is/that's the … kind of" incl. "is exactly the kind of" — script
matches since 2026-12-08 — and "sound(s) like the … kind of", counted
semantically only; "the best kind of + noun" is excluded, QA 20,508;
"is/thats the part that …" — watch only, incl. contracted and that-elided forms), tbh tails (watch only), honestly repetition
(watch only), summary/toast tails, tricolon candidates, intensifier
stacking, that/those openers (watch only, @mention prefix skipped),
makes/made … feel … skeleton (watch only), way-to-start verdict skeleton ("is a [adj] way to start/greet the day/morning", watch only). The "is the … kind of" family
is now BANNED (two phrase-block cases on 2026-12-08, MU360/MU362).

## Layer 2 — semantic pass

Judge candidates against `references/semantic-criteria-en.md`: skeleton
reuse across a batch (incl. that-opener repeats, counted by the script's
F pattern), hollow agreement and its mirror echo-paraphrase (restating
the target post with nothing added), abstract tricolons, uniform rhythm,
closing-verdict tails ("that's…" / "says it all" / "stick with me"
families, batch check), makes-feel skeleton repeats.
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

- 2026-12-12 — Daily update from 2026-12-12 production evidence (QA ledger
  22,144–22,314, no tone cases today, one capital observation EN483;
  EN344–EN556, MU428–MU460 final reports to 12:39 Taipei, later batches
  unadopted with no reply IDs in results; posts 279–284; sweep formal
  finals still cloud-blocked, sweep clearances in results. Evidence
  note: results/QA carried reply IDs only, so a stratified sample was
  read back by ID — intact MU428/EN345/MU433/MU449/MU456/MU460,
  consecutive runs EN380–EN389/EN481–EN490/EN525–EN534 incl.
  intervening MU batches, all sweep-clearance IDs, posts 279–284:
  122 IDs, 105 read, 17 Fx 404 (several ledger IDs are rounded),
  81 English replies + 6 posts; human check: 25 replies under posts
  279–284, 23 English):
  (1) script +F `way-to-start` — "[detail] is a [adj] way to
  start/greet the day/morning", 4/81 sampled English replies
  (MU449 @AT__ETH1 "a sweet way to start the day", EN527
  @pereerewealth "a bright way to greet the morning", EN529
  @MasoomA79289624 "a fine way to start the day", EN531
  @Ntalebrian22 "a kind way to start the morning"), 3 inside the
  consecutive singleton run EN527–EN531 in ~12 minutes, 0/23 human
  replies. Semantic §1 worked case added; ≥3 in a batch or short
  consecutive run = `skeleton-repeat`. (2) semantic §6 kind-of
  human-sample evidence: family stays 24, 0 true-form own instances
  today (sole own hit MU428 @NSNV_Y_K "is the best kind of fuel",
  excluded form); human replies used true form once (@vocalmindset
  "That's the kind of luxury…") and excluded best-kind once
  (@0xbenz95) — single instance is ordinary speech, script stays
  F watch, ban is a house repetition rule. (3) semantic §5
  says-everything ~14→~15 (sweep @netosuto4444 "that face says it
  all lol"); thats-tail/stick-with-me/part-that 0 in QA + sample.
  (4) makes-feel recurred at lower density 5/81 (EN345 2/6,
  feel-extra ×1; one "makes … sound extra warm" watched, not
  matched); honestly ×3 in sample (EN345 opener + 2 sweep tails,
  each single in its group, family ~15→~18 sample-based, no case);
  tbh 0. (5) Not tells, human evidence: "sounds perfect" 3/23
  human vs 3/81 own, bare "good morning" greeting mirroring —
  added to semantic Not-tells. Watched only, not added:
  good/morning openers 10/81 own (greeting mirroring, human
  sample has it too); "is exactly" ×3 sweep sample (×2 singles
  2026-12-11); "officially" ×2 replies + post 283; "the whole …"
  ×4 replies + posts 281/282 but 2/23 human. EN483 capital
  multi-sentence reply was the sample's only capital opener
  (house-style break, QA observation; human replies are mostly
  capital-initial). Posts 279–284 clean (281's couch/leftovers/
  show tricolon is concrete). Verified: sample-input.txt output
  counts unchanged; sampled replies score way-to-start 4,
  makes-feel 5, honestly 3, quote-bridge-variant 1 (excluded
  best-kind), matching hand counts.
- 2026-12-11 — Daily update from 2026-12-11 production evidence (QA ledger
  21,948–22,121; EN300–EN340, MU396–MU424, posts 274–278; sweep
  cloud-blocked zero ops, no human samples. Evidence note: results/QA
  carried reply IDs only today, no reply text, so 10 batches
  (EN300/310/320/327/337, MU397/398/410/420/423; 57 replies, 43
  English, 1 Fx 404) were read back by ID — counts below are that
  sample plus QA cases, not a full-day census):
  (1) script +F `makes-feel` — "[detail] makes/made [scene] feel
  [verdict]" skeleton, 11/43 sampled English replies, 3 in EN310
  alone ("makes the happy friday greeting feel extra bright" etc.),
  "feel extra bright/calm/cozy/warm" ×4; "makes me/you/us feel"
  excluded as personal reaction. Semantic §1 worked case added;
  ≥3/batch = `skeleton-repeat`. (2) script `that-those-opener` now
  skips leading @mentions — posted replies carry the mention
  prefix and the old regex missed every one; EN310 again put 3
  "that …" openers in one batch (EN300/EN327 2 each). Capital
  openers clustered MU397/MU398 (4/4 sampled English replies;
  QA 11 sentence-initial-capital observations today, EN
  all-lowercase). (3) semantic §5 says-everything ~13→~14 (MU397
  @moonstacker0 "…says it all", QA observation); §6 part-that
  17→18 (EN327 @sensationalmo4u "is the part i needed to hear
  today", QA observation, within cap). No change: kind-of 0 in QA
  cases and sample (family stays 24, banned), thats-tail/stick-
  with-me/honestly/tbh 0 in sample and QA. Watched only, not
  added: "good morning" opener 3/6 in EN320 + 2 in EN337
  (greeting-post mirroring, QA did not flag); "is exactly …" ×2
  singles (EN300/MU423); "looks/sounds like" ×3 singles across
  batches. Posts 274–278 clean. Verified: sample-input.txt output
  counts unchanged; sampled replies score makes-feel 11,
  quote-bridge-variant 1, matching hand counts.
- 2026-12-10 — Daily update from 2026-12-10 production evidence (QA ledger
  20,803–21,928; EN287–EN296, MU383–MU392, CN223–CN230, posts 269–272;
  sweep finals still unreturned, no new human samples):
  (1) semantic §2 new label `echo-paraphrase` — reply restates the target
  post with nothing added, 3 instances today: EN294 @Gwen_EVra
  "paying full price only to see it on sale the very next day stings
  in a way nothing else does." vs the post's own wording (QA 21,792,
  delete-queue candidate 23, zero added content); MU389 @TheAmazeX
  near-transcription + "is a gift" frame (QA 21,807, observation);
  EN295 @papodebolabr near-gist + "escape" (QA 21,847, observation).
  QA's grading encoded: zero added = candidate-grade, one framing
  layer = observation; phrase reuse + original reaction is not echo.
  (2) semantic §1 that-opener worked case: MU380 3× "That …" on
  2026-12-09 + MU391 4× capital-"That" English openers today
  (QA 21,912, fixed-opener relapse); ≥3/batch = `skeleton-repeat`,
  2/batch watch only (MU387/MU388/EN294 today). Script already counts
  it (F `that-those-opener`, case-insensitive — verified), no script
  change. (3) semantic §6 kind-of family 22→24: MU385 @CACAa807
  "is the kind of kindness that stays with you" (candidate 17) +
  EN292 @Mr_IrfanM "is the kind of debate" (candidate 18), singles,
  no new phrase-block case; banned frame still recurring ~2/day.
  (4) semantic §5 says-everything ~13 (+EN290 @Only_micha4l tail
  "really says it all", observation). No change: part-that stays 17,
  stick-with-me stays 7, thats-tail stays 6, honestly 0 today (team
  count holds 13; this file's 15 from 2026-12-09 counts two singles
  the team count does not — discrepancy noted, not reconciled),
  tbh tails 0. Watched only, not added: EN291 "really does/do/is"
  3/6 in one batch (ordinary intensifier, QA did not flag);
  "sounds/looks like…" and "is a … way to…" pairs inside single
  batches (MU387/MU388). Posts 269–272 clean; 271's "not supposed
  to be an ice cream night but…" is narrative contrast carrying real
  information, not the not-X-but-Y tell. Chinese-line echo candidate
  (CN228 @yonggandexin21) is out of scope for this English skill.
- 2026-12-09 — Daily update from 2026-12-09 production evidence (QA ledger
  20,454–20,772; EN271–EN286, MU365–MU382, CN208–CN222, posts 262–267;
  sweep finals 661–813, 815–913 still unreturned, no new human samples):
  (1) semantic §5 new label `stick-with-me-repeat` — "X stayed / stuck /
  sticks with me" resonance verdict, family 7: 3 in MU363 on 2026-12-08
  ("stayed with me because", QA observation-only) + 4 today (EN277
  @vjkumar411 "stuck with me", reply 2130449518672134164; EN280
  @PramestiHilya "made that clip stick with me", reply
  2130495849285505467; MU376 @NguynThmzv0e "will stick with me longer
  than the lesson", reply 2130500102246772817; MU365 @vanheneth "The
  line about drowning in options stuck with me, since the AI giving us
  more choices is exactly what makes deciding harder, not easier.",
  reply 2130311754425250088, posted 2026-12-08 22:41, surfaced via 补链
  2026-12-09 01:35). Threshold ≥2/batch; observation family, no case —
  QA notes each instance as observation only. (2) semantic §6 kind-of
  exclusion + script hint: "the best kind of + noun" as a bare
  superlative noun phrase is not the form — EN272 @kaypresso "a
  tuesday with no classes on it is the best kind of free day to just
  be online" (QA 20,508, ruled non-violation, family stays 22); the
  script still matches it (F watch only), judge by hand. (3) honestly
  13→15: MU365 @PinpinEats "is honestly the most relatable plot armor
  ever" (QA 20,467, 1 in batch, within cap) + EN280 ×1, no case.
  (4) Watched only, not added: "Haha" opener ×3 in MU365 continuation
  window (QA 20,467/20,469 — repeat-opener observation, "Haha" not a
  banned family, not in delete queue; covered by §1 skeleton-repeat);
  "[eval], since [reason]" bridge 3/3 in MU365 front window (@Larkvi,
  @ToiLaAi258, @vanheneth, surfaced via 补链 2026-12-09 01:30–01:35,
  QA 20,488 passed 6/6 without flagging it — §1 skeleton-repeat
  observation, single batch so far). (5) No change: kind-of stays 22
  (BANNED), part-that stays 17, says-everything stays 12, thats-tail
  stays 6, tbh tails 0 today (the 9 "tbh" hits in results are the
  handle @rajatbh316), "says more about" 0 today. Posts 262–267 clean
  (265's "three restaurants, two group polls, one person…" is a
  concrete tricolon, §3 human). Chinese-line families are out of scope
  for this English skill.
- 2026-12-08 — Daily update from 2026-12-08 production evidence (QA ledger
  20,032–20,413; EN248–EN270, MU348–MU365, sweep 814 final 48, mentions
  sweep 22/22, posts 259–260):
  (1) script `quote-bridge-variant` now matches "is exactly the kind of"
  — the old regex required "is the" adjacent, so it missed all 3 of
  today's instances (MU353 @buildwithpb "is exactly the kind of silent
  break", MU362 @Lucas_Nguyen686 "is exactly the kind of mismatch…",
  @zan422 "is exactly the kind of hole…") plus 4 historical ones
  (results 11630/12704/12754/13015); verified on today's samples
  (quote-bridge-variant 3→6) and 11 regression checks, 0 failures;
  sample-input.txt output unchanged. (2) semantic §6 kind-of family
  17→22, status watch → BANNED: MU360 ×2 ("sound like the kind of
  place" @MouteiM36287 + "is the kind of ending" @daisylusalita,
  QA 20,247) and MU362 ×2 (QA 20,349, ruling confirmed QA 20,320)
  both fired the ≥2-in-a-batch rule; 4 replies to the delete queue
  (user ruling pending). "sound like the kind of" counts in the family
  but the script does not match it yet (1 example, pending a second).
  (3) semantic §6 part-that family 15→17: MU353 @Ifanyima "the clean
  house is the part I'd happily give up a lie-in to keep" + MU362
  @HarrisDebo93039 "Drag is the part the render skips", both
  that-elided, each within the 1/batch cap, no case. (4) semantic §5
  says-everything ×12 (+EN251 @Ministerr "says everything", QA
  20,100; 9→11 step is QA's running count); "says more about" ×3
  today (MU351 @icikiwir498078, MU362 @0x_abd, EN267 @natgurl_) still
  not family wording. (5) Not-tells: "makes the feed feel lighter"
  (MU364 @sonali99990, QA 20,409) is a feed-effect evaluation, not an
  arrival announcement. Watched only, not added: "stayed with me
  because" skeleton 3/6 in MU363 (QA observation-only, not a case);
  "landed right at the top of my feed" arrival-bridge analogy #2
  (EN268 @_spectrexca); sweep-814 same-post detail reuse in 6 replies
  (one target post, not a cross-batch template); honestly 12→13
  (MU360 @OonaFreckles, within ≤1/batch cap); tbh tail ×1 (EN269);
  that's-tail 0 today (family stays 6); post 260's "that's already
  one win" is mid-post, not a closing tail. Chinese-line families
  (引述桥 CN194 ×2, 「再说」×2, 「（再/回）来看看」) are out of scope
  for this English skill.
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
