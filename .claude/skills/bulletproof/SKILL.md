---
name: bulletproof
description: Adversarial claim verification - attack every assertion for truth, accuracy, logic, and value. Verdicts are PASSED, CONDITIONAL, or SHOT DOWN.
---

# Bulletproof

## Trigger
- **Every deliverable, automatically.** The delivery check in CLAUDE.md runs this
  skill's Triage stage on every factual claim and number before a deliverable is
  shown (see "Delivery mode" below).
- Before including a claim in a deliverable (report, brief, recommendation)
- When the user asks to verify or validate something
- When the user says "bulletproof this"
- When a claim feels uncertain, speculative, or too clean

## Process

### Verdicts

#### PASSED
The claim survived every attack. It is factually accurate, logically sound, properly
sourced, current, and adds value. It may be used as-is.

#### CONDITIONAL
The claim cannot be conclusively proven or disproven. It may be true, but it depends on
assumptions, requires supplemental data, or has legitimate competing interpretations.
**Flag to the operator for review.** State what would be needed to move it to PASSED or
SHOT DOWN.

#### SHOT DOWN
The claim is false, inaccurate, misleading, speculative presented as fact, outdated,
logically flawed, or meaningless. **Do not use it.** State exactly why it failed and what
(if anything) could replace it.

---

### Triage (run before the gauntlet)

Before the full gauntlet, run every claim through these binary checks. Each
check can produce an instant verdict or route the claim to specific gauntlet
sections. This saves tokens on easy kills and focuses deep reasoning where
it matters.

**Run in order. Stop at the first terminal verdict.**

```
1. Is this a factual claim?
   → NO (opinion, recommendation, goal statement): SKIP - not a verifiable
     claim. Label "non-factual, no verification needed" and move on.
   → YES: continue.

2. Does it contain a number, metric, or percentage?
   → YES: Recalculate immediately. Check the base, the delta, the unit.
     → Math wrong: SHOT DOWN. Instant kill, no gauntlet needed.
     → Math correct: continue (number verified, still needs source check).
   → NO: continue.

3. Does it cite a specific source?
   → YES: Does the source exist? Does it say what the claim says it says?
     → Source doesn't exist: SHOT DOWN (fabricated citation).
     → Source exists but says something different: SHOT DOWN (misrepresented).
     → Source matches: continue to gauntlet (source verified, logic still
       needs testing).
   → NO (unsourced claim): Route to gauntlet sections 1 + 3 only (truth
     check + logic check). Skip sections 2, 5, 6.

4. Is it about current platform behavior (Google, Bing, AI search)?
   → YES: Route to search-status for freshness check first.
     → search-status says changed/stale: SHOT DOWN or CONDITIONAL
       depending on severity.
     → search-status says current: continue to gauntlet section 4
       (SEO-specific verification).
   → NO: continue.

5. Does it assert a ranking factor or SEO mechanism?
   → YES: Check against the known-myths list in gauntlet section 4.
     → Known myth: SHOT DOWN. Cite the myth from the list.
     → Not on the list: route to full gauntlet.
   → NO: route to full gauntlet.
```

**Claims that survive triage** go to the full gauntlet with these routing
hints attached:
- Source verified in triage → gauntlet section 6 (source integrity) can
  be abbreviated - the source exists and matches, focus on bias/authority
- Math verified in triage → gauntlet section 1 math checks can be skipped
- Freshness verified in triage → gauntlet section 2 can be abbreviated

**Claims killed in triage** get a one-line verdict in the output. No
gauntlet detail needed - the triage check IS the evidence.

### Delivery mode (the default on every deliverable)

When the delivery check calls this skill, run Triage only, then:
- Fix or cut every claim that's SHOT DOWN before the deliverable is shown.
- Send claims that need deeper reasoning (logic, value, a contested source) to
  the gauntlet only when they carry a recommendation; otherwise mark them
  CONDITIONAL.
- Report the counts for the check block: claims checked, passed, conditional
  (with a few words each).

Don't print per-claim triage detail in delivery mode. The full write-up runs
when the operator says "bulletproof this".

---

### The Gauntlet

Claims that survive triage run through these questions. A failure at any
point is enough to downgrade or kill the claim. The skill does not stop at
the first failure - it runs the full gauntlet and reports all issues found.

The triage routing hints tell you which sections can be abbreviated (the
triage already checked that aspect). Sections not covered by triage run
in full.

### 1. Truth & accuracy
- **Is this claim true or false?** Check against known facts, official sources, and
  current data. If you cannot verify it, it cannot be PASSED.
- **Does the math add up?** Recalculate every number. Check percentages, deltas,
  comparisons, and aggregations. A 15% increase from 100 is 115, not 150. Verify the
  base numbers, not just the delta.
- **Are all sources referenced correct?** Confirm that cited sources exist, say what the
  claim says they say, and are not misquoted, paraphrased inaccurately, or taken out of
  context.
- **Are sources referenced accurately?** A source that says "X may correlate with Y" does
  not support the claim "X causes Y." Check the strength of the original statement against
  how it's being used.
- **Is anything hallucinated?** Check for fabricated statistics, invented studies, fake
  quotes, non-existent tools, or made-up features. If a specific number or source is
  cited, verify it exists.

### 2. Currency & timeliness
- **Is this claim current?** SEO changes constantly. A claim that was true in 2023 may
  be false now. Check when the supporting evidence is from.
- **Are any statements referencing old data?** Data older than 12 months should be flagged
  unless it's about a stable, confirmed fact (e.g., "title tags appear in search results").
- **Are there outdated assumptions?** Google's systems, SERP features, ranking factors,
  and AI overviews evolve. A claim about how Google handles something must reflect the
  current state, not a historical one.
- **Has Google changed this?** Check whether a referenced behavior, feature, or policy
  has been updated, deprecated, or contradicted by Google since the claim was made.

### 3. Logic & reasoning
- **What assumptions are being made?** List every assumption the claim depends on. Then
  attack each one. An assumption that fails takes the claim with it.
- **Are those assumptions correct?** Assumptions commonly smuggled into SEO claims:
  - Correlation = causation ("we changed X and traffic went up, therefore X caused it")
  - Single-variable attribution in a multi-variable system
  - Google works the way a reasonable engineer would design it
  - Past behavior predicts future behavior
  - What works for one site works for all sites
  - Industry benchmarks apply to this specific client/vertical
- **Does the conclusion follow from the evidence?** A true premise can still lead to a
  false conclusion if the logic is bad. Check for:
  - **Post hoc fallacy:** "After X, Y happened" ≠ "X caused Y"
  - **Survivorship bias:** Looking only at successes and ignoring failures
  - **Cherry-picking:** Selecting data that supports the claim while ignoring data that
    doesn't
  - **Hasty generalization:** Drawing broad conclusions from limited data
  - **Appeal to authority:** "Expert X said so" is not evidence - what's the data?
  - **False dichotomy:** Presenting two options when more exist
  - **Anchoring:** Over-relying on the first piece of data encountered
  - **Confirmation bias:** Interpreting ambiguous evidence as supporting a pre-existing
    belief
- **Is the sample size sufficient?** One keyword, one page, one week of data - is that
  enough to support the claim being made?
- **Is the comparison valid?** Comparing month-over-month during a seasonal business?
  Comparing a brand term to a non-brand term? Comparing two different date ranges of
  unequal length?

### 4. SEO-specific verification
- **Does this claim properly account for how Search ranking works?** Check against the
  core SEO concepts in the agent config (position numbers, CTR interpretation). Don't
  let a claim slide that misreads the fundamentals.
- **Does this claim account for AI Overviews / AIO?** Google's AI-generated answers
  change CTR patterns, SERP layout, and visibility. A claim about organic performance
  that ignores AIO displacement may be misleading.
- **Is this a confirmed ranking factor or a myth?** Common myths that are NOT ranking
  factors (as of current knowledge):
  - Domain age directly boosting rankings
  - Paid ads influencing organic rankings
  - Social signals directly boosting rankings
  - Keyword density thresholds
  - Duplicate content "penalties" (it's filtered, not penalized)
  - E-E-A-T as a direct, measurable ranking signal (it's a quality rater guideline
    concept, not a score Google assigns)
  - Outbound links hurting rankings
  - Meta keywords tag doing anything
- **Is this a Google-confirmed fact or industry speculation?** Label it. These are
  different categories of knowledge and must not be conflated.
- **Could SERP features explain this?** A traffic change might be caused by a new
  featured snippet, a lost knowledge panel, AIO expansion, or a SERP layout change -
  not a ranking change at all.

### 5. Value & meaning
- **Does this claim mean anything?** Some claims are technically true but meaningless.
  "We rank on page 1 for [extremely long-tail keyword with no volume]" - true, but
  valueless.
- **What do we learn from this claim?** If the answer is "nothing actionable," the claim
  doesn't belong in a deliverable.
- **How is this claim adding value?** Every claim in a report or recommendation should
  either inform a decision, support an action, or change understanding. If it does none
  of these, cut it.
- **Is this claim specific enough to act on?** "We should improve our content" is not a
  claim - it's a platitude. "Pages with FAQ schema on /products/ saw 12% higher CTR than
  those without" is actionable.
- **Is this claim just noise?** Fluctuations within normal variance are not findings.
  A position change from 4.2 to 4.5 over one week is noise, not a decline.

### 6. Source integrity
- **Who is making this claim and why?** A tool vendor claiming their tool's metric
  predicts rankings has an incentive. A Google employee speaking at a conference is more
  reliable than a third-party blog's interpretation of what they said.
- **Is the source primary or secondary?** If secondary, go to the primary. If the primary
  can't be found, downgrade confidence.
- **Does the source have expertise in this area?** An SEO practitioner's claim about
  JavaScript rendering carries different weight than a Google engineer's.
- **Is there a conflict of interest?** Tool vendors, agencies, and consultants may have
  incentives that color their claims.
- **Can this be verified independently?** A claim that depends on proprietary data you
  can't access or reproduce is weaker than one you can verify yourself.

---

## Output format

**Triage kills** - one-line verdict, no gauntlet detail:

```
### Claim: "[the claim, quoted exactly]"
**Verdict: SHOT DOWN (triage)** - [check that killed it]: [evidence]
```

**Full mode** - fill every field for each claim that survived triage:

```
### Claim: "[the claim, quoted exactly]"

**Triage result:** [survived - routing: sections X, Y abbreviated]

**Verdict: [PASSED / CONDITIONAL / SHOT DOWN]**

**Attacks:**
1. [Question asked] → [What was found]
2. [Question asked] → [What was found]
[continue for every relevant question from the gauntlet]

**Issues found:** [numbered list of specific problems, or "None" for PASSED]

**[For CONDITIONAL]**
To resolve: [exactly what data, verification, or input would move this to PASSED or
SHOT DOWN]

**[For SHOT DOWN]**
Reason: [specific, factual reason the claim failed]
Replacement: [a corrected or alternative claim, if one exists]
```

**Lite mode** - compact table, one row per claim (triage kills included):

```
| # | Claim (shortened) | Verdict | Killed by | Action |
|---|---|---|---|---|
| 1 | "[first 60 chars]..." | SHOT DOWN (triage) | Bad math: 15% of 100 ≠ 150 | Fix or cut |
| 2 | "[first 60 chars]..." | SHOT DOWN | Gauntlet §3: post hoc fallacy | Cut |
| 3 | "[first 60 chars]..." | PASSED | - | - |
| 4 | "[first 60 chars]..." | CONDITIONAL | Gauntlet §1: unverifiable | Needs [data] |
```

Follow up with full details only for SHOT DOWN and CONDITIONAL claims
that went through the gauntlet (not triage kills - those are self-evident).

## Execution rules
- **Go straight to the verdict table.** Don't narrate your process. Start with the
  first claim's evaluation. No "Let me analyze each claim..."
- **Run the full gauntlet.** Don't stop at the first failure. Report everything.
- **Show your work.** Every verdict cites the specific question(s) that determined it.

## Rules
- **Be antagonistic.** Default stance: "this claim is wrong." Make it prove itself.
- **Never soften a verdict.** SHOT DOWN means "this is wrong because [reason]."
- **Don't pass claims you can't verify.** Unverifiable = CONDITIONAL at best.
- **Flag your own output.** Same standard for Monarch-generated claims.
