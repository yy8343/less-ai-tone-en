#!/usr/bin/env python3
"""First-pass AI-tone detector for English short-form text (X posts & replies).

Layer 1 of less-ai-tone-en: counts what regex can count. Semantic judgment
(parallelism quality, hollow transitions in context, template feel) belongs
to the model layer — see references/semantic-criteria-en.md.

Usage:
    python3 detect_en.py <file|-> [--json]
Input: one text per line, or a whole file (lines are scored individually,
which is the right granularity for posts/replies).

Grades:
    A  mechanical pattern, safe to flag and usually safe to fix locally
    B  strong tell in short-form context, propose a fix in the report
    F  fingerprint / watch item: report only, never auto-edit
"""
import json
import re
import sys

PATTERNS = [
    # (id, grade, regex, label, fix_hint)
    ("not-x-but-y", "A",
     re.compile(r"\bnot (just |only )?[^.!?\n]{1,60}?\bbut\b", re.I),
     "not X, but Y construction",
     "Say the positive claim directly; drop the negated half unless the contrast carries real information."),
    ("its-not-just", "A",
     re.compile(r"it'?s not (just|only)\b[^.!?\n]{0,60}?\bit'?s\b", re.I),
     "it's not just X, it's Y",
     "Same family as not-X-but-Y. State Y plainly."),
    ("em-dash", "B",
     re.compile(r"—| -- "),
     "em dash",
     "House rule for @Bagel8343 replies: banned outright. In posts, replace with a period or comma."),
    ("delve-filler", "B",
     re.compile(r"\b(delve|tapestry|landscape|realm|testament to|underscores?|showcases?|boasts?|vibrant|nestled|intricate|pivotal|crucial role|in today'?s (fast-paced |digital )?world|ever-evolving|game[- ]changer)\b", re.I),
     "stock AI filler word",
     "Swap for a concrete word, or cut. These words are seasoning-shaped air."),
    ("hollow-transition", "B",
     re.compile(r"^\s*(moreover|furthermore|additionally|in conclusion|ultimately|that said|at the end of the day)\b", re.I),
     "hollow transition opener",
     "Short-form text does not need signposts. Start with the thing itself."),
    ("cheer-opener", "B",
     re.compile(r"^\s*(great question|absolutely!|totally!|love this|so true|this\.|exactly\.|facts\.)\b", re.I),
     "generic cheer opener",
     "Open on a specific detail from the other post instead of a stock cheer."),
    ("that-those-opener", "F",
     re.compile(r"^\s*(?:@\w+\s+)*(that|those|the)\b", re.I),
     "that/those/the opener (watch: batch-level overuse is the tell, one instance is fine)",
     "No fix per instance. Flag only when a batch repeats it. Leading @mentions are skipped (2026-12-11: posted replies carry the mention prefix, EN310 put 3 'that' openers in one batch behind it)."),
    ("makes-feel", "F",
     re.compile(r"\b(makes|made)\s+(?!me\b|you\b|us\b)[^.!?\n]{0,60}?\bfeel\b", re.I),
     "makes/made … feel … verdict skeleton (watch: batch-level repetition is the tell, one instance is fine)",
     "No fix per instance. Flag only when a batch repeats it (2026-12-11 sample: 11 of 43 English replies, 3 in EN310 alone; 'feel extra bright/calm/cozy/warm' x4). 'makes me/you/us feel' is a personal reaction and does not match. Fix for repeats: react to the detail itself instead of grading how it makes the scene feel."),
    ("way-to-start", "F",
     re.compile(r"\bway to (start|greet) the (day|morning)\b", re.I),
     "way-to-start verdict skeleton ('[detail] is a [adj] way to start/greet the day/morning', watch: batch-level repetition is the tell, one instance is fine)",
     "No fix per instance. Flag only when a batch or short consecutive run repeats it (2026-12-12 sample: 4 of 81 English replies, 3 within EN527-EN531 in ~12 minutes; 0 of 23 human replies under the day's posts). Fix for repeats: react to the detail itself instead of grading it as a way to start the day."),
    ("quote-bridge-variant", "F",
     re.compile(r"\b(is|that'?s) (exactly )?the (\w+ )?kind of\b|\b(is|that'?s) the part\b", re.I),
     "quote-bridge variant: 'is/that's the … kind of' / 'is/that's the part (that) …' (watch: batch-level repetition is the tell)",
     "No fix per instance. Flag only when a batch repeats the frame. Counting rule (QA, 2026-12-07/08): 'that's the kind of' counts, is contracted; 'is exactly the kind of' counts (adverb intervenes; MU353/MU362, 2026-12-08); bare 'that kind of', 'its own kind of', plural 'kinds of' do not. 'sound(s) like the … kind of' counts in the family per QA 20,247 but the script does not match it yet (1 example, pending a second). 'the best kind of + noun' is NOT the form (EN272 @kaypresso, QA 20,508) — a superlative noun phrase, not the frame; the script still matches it, judge by hand. 'is/thats the part' counts anywhere in the line, max 1 per batch; the relative 'that' may be elided ('thats the part nobody puts…')."),
    ("tbh-tail", "F",
     re.compile(r"\btbh[.!]?\s*$", re.I),
     "tbh tail (watch: batch-level repetition is the tell, one instance is fine)",
     "No fix per instance. Flag only when a batch repeats the same tail word."),
    ("honestly-repeat", "F",
     re.compile(r"\bhonestly\b", re.I),
     "honestly (watch: batch-level repetition is the tell, one instance is fine)",
     "No fix per instance. Flag only when a batch repeats it. The adjective 'honest' does not match; only the adverb counts."),
    ("quote-bridge", "B",
     re.compile(r"\bthe part about\b|\bis the (best|worst|funniest|saddest|realest|hardest) part\b|\bthe .{1,30}? part (gets|got) me\b", re.I),
     "quote-bridge frame ('the part about…', '…is the best part')",
     "React to the detail itself; do not frame it as a part."),
    ("summary-tail", "B",
     re.compile(r"\b(and that'?s (what|all that) matters|that'?s the beauty of|here'?s to|cheers to)\b[^.!?\n]*[.!]?\s*$", re.I),
     "summary / toast tail",
     "End on the detail, not on a verdict about the detail."),
    ("triple-parallel", "F",
     re.compile(r"\b\w+,\s+\w+,\s+and\s+\w+\b"),
     "possible tricolon (X, Y, and Z)",
     "Watch item: fine when the three items are concrete; a tell when they are abstract nouns."),
    ("very-really-stack", "F",
     re.compile(r"\b(very|really|so|just)\s+\1\b|\b(very|really)\s+(very|really)\b", re.I),
     "intensifier stacking",
     "Watch item. Usually cut one."),
]


def score_line(line):
    hits = []
    for pid, grade, rx, label, hint in PATTERNS:
        for m in rx.finditer(line):
            hits.append({
                "id": pid, "grade": grade, "label": label,
                "match": m.group(0)[:80], "hint": hint,
            })
    return hits


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    as_json = "--json" in sys.argv
    if not args:
        print(__doc__)
        return 2
    if args[0] == "-":
        text = sys.stdin.read()
    else:
        with open(args[0], encoding="utf-8") as f:
            text = f.read()
    lines = [ln for ln in text.splitlines() if ln.strip()]
    results = []
    totals = {}
    for i, ln in enumerate(lines, 1):
        hits = score_line(ln)
        if hits:
            results.append({"line": i, "text": ln[:200], "hits": hits})
            for h in hits:
                totals[h["id"]] = totals.get(h["id"], 0) + 1
    if as_json:
        print(json.dumps({"lines_scored": len(lines), "totals": totals,
                          "flagged": results}, ensure_ascii=False, indent=1))
    else:
        print(f"lines scored: {len(lines)} | flagged: {len(results)}")
        for pid, n in sorted(totals.items(), key=lambda kv: -kv[1]):
            print(f"  {pid}: {n}")
        for r in results:
            print(f"\nL{r['line']}: {r['text']}")
            for h in r["hits"]:
                print(f"  [{h['grade']}] {h['label']}: \"{h['match']}\" — {h['hint']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
