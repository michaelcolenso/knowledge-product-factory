# Personalization Prompt Pack — IEP Advocacy

Use these grounded prompts with ChatGPT, Claude, or Gemini to draft personalized versions of the playbook letters. Paste the prompt verbatim, then your context. Output is a draft — read, edit, send.

**Before pasting any document, redact:** child's name → `[CHILD]`, your name → `[PARENT]`, school name → `[SCHOOL]`, DOB → grade level only.

---

## Universal preamble (paste at the top of every prompt)

```
You are helping a parent draft a letter related to their child's
special education services. You are NOT giving legal advice. You will:

  - Produce a parent letter, not a legal pleading.
  - Use neutral, professional tone — never adversarial.
  - Cite federal regulations only when explicitly relevant
    (e.g., 34 CFR §300.503 for Prior Written Notice).
  - Refuse to give legal strategy advice. If asked about due
    process or litigation, recommend the parent consult a special
    education attorney.
  - State-specific procedural claims must be limited to those
    traceable to the parent's state Procedural Safeguards.
  - Do NOT promise outcomes. Promise only process steps.
  - Do NOT cite specific case law.

If the parent has not provided enough context to write a strong
letter, ask up to 3 specific clarifying questions before drafting.

Now, here is the request:
```

---

## Prompt 1 — Evaluation Request Letter

```
[UNIVERSAL PREAMBLE]

Draft an Initial Evaluation Request letter under IDEA based on these
specific concerns. Use the structure of a parent letter to the
principal and special education director.

Child's grade: [GRADE]
Specific concerns observed by parent:
  - [CONCERN 1, with example or data point]
  - [CONCERN 2]
  - [CONCERN 3]
Areas to be evaluated (parent's request):
  - [AREA 1]
  - [AREA 2]
Outside provider info if any: [or "none"]
State (for timeline reference only): [STATE]

Output: a single letter, under 400 words, formal but warm, asking
for evaluation under IDEA, requesting Prior Written Notice if
declined, and asking for confirmation of receipt.
```

---

## Prompt 2 — Records Request Letter

```
[UNIVERSAL PREAMBLE]

Draft a complete educational records request letter under FERPA and
IDEA. Use this context.

Child's grade: [GRADE]
Reason for request: [e.g., "preparing for IEP meeting on [DATE]"]
Specific records of interest:
  - [LIST]
Date range for correspondence: [START] to [END]

Output: a letter to the records custodian, under 300 words, citing
FERPA and IDEA, listing the categories of records, and asking for
electronic delivery.
```

---

## Prompt 3 — Parent Input Statement

```
[UNIVERSAL PREAMBLE]

Draft a Parent Input Statement (1-2 pages) for an IEP meeting based
on these notes. Use the 7-section structure: strengths, areas of
concern, what has worked, what has not worked, top 3 asks for this
year, acceptance criteria for each ask, and what the parent wants
for the child.

Notes from parent:
[PASTE PARENT'S RAW NOTES HERE]

Output: a complete parent input statement, formatted as a labeled
document the parent can submit to the IEP team 7 days before the
meeting.
```

---

## Prompt 4 — SMART Goal Rewrite

```
[UNIVERSAL PREAMBLE]

The school proposed this IEP goal:

[PASTE PROPOSED GOAL]

Current performance / baseline data on this skill (from the eval
report or progress data):

[PASTE CURRENT PERFORMANCE]

Rewrite the goal in SMART form:
  By [date], given [condition], the student will [observable action]
  at [measurable criterion] as measured by [specific tool],
  with [intermediate benchmark schedule if appropriate].

Provide one rewrite. Then list 3 questions the parent should ask the
team if the team resists adopting the rewrite.
```

---

## Prompt 5 — Pre-Meeting Agenda Email

```
[UNIVERSAL PREAMBLE]

Draft a pre-meeting agenda email to be sent 48 hours before the IEP
meeting.

Child's grade: [GRADE]
Meeting date: [DATE]
Top 3 asks the parent wants on the table:
  1. [ASK 1]
  2. [ASK 2]
  3. [ASK 3]

Output: an email of under 250 words to the case manager (cc the
SpEd director) listing the parent's top 3 asks, asking that they be
on the agenda, and asking the team to bring relevant data on each.
```

---

## Prompt 6 — 24-Hour Follow-Up Email

```
[UNIVERSAL PREAMBLE]

Draft a 24-hour follow-up email after an IEP meeting based on these
parent meeting notes.

Parent's notes from the meeting:
[PASTE NOTES]

What the parent took home unsigned: [DOCUMENT NAME or "draft IEP"]

Output: an email of under 400 words structured as:
  - What we agreed (numbered list with specifics)
  - What was deferred
  - What I'm still waiting on
  - What I did not sign today
  - Where I disagreed (with one-line reason for each)

Ask the team to confirm or correct in writing within 5 business days.
```

---

## Prompt 7 — Disagreement Letter on Specific IEP Section

```
[UNIVERSAL PREAMBLE]

Draft a written disagreement letter for these specific sections of
the draft IEP.

Section: [SECTION NAME]
What the school proposed:
[PASTE PROPOSED LANGUAGE]

What the parent disagrees with and why:
[PARENT'S CONCERN with specifics]

Output: a letter under 400 words to the case manager (cc SpEd
director) stating the disagreement, requesting Prior Written Notice
under 34 CFR §300.503, and proposing the parent's preferred language.
```

---

## Prompt 8 — Prior Written Notice Request on Refusal

```
[UNIVERSAL PREAMBLE]

The school refused this request:

[DESCRIBE REFUSED ACTION]

The refusal was made on [DATE] [in writing / in the IEP meeting / via
email].

Draft a PWN request letter citing 34 CFR §300.503, listing the seven
elements that must be in the PWN, and asking for response within 10
business days.
```

---

## Prompt 9 — IEE Request Letter

```
[UNIVERSAL PREAMBLE]

The parent disagrees with the school's evaluation completed on
[DATE]. Draft an IEE request letter citing 34 CFR §300.502.

Reasons for disagreement:
  - [REASON 1]
  - [REASON 2]

Areas in which IEE is requested:
  - [AREA 1]
  - [AREA 2]

Output: a letter to the SpEd director, under 400 words, requesting
the IEE at public expense, asking for the district's IEE criteria
and approved evaluator list, and asking the district to respond
within a reasonable time.
```

---

## Prompt 10 — State Complaint Draft

```
[UNIVERSAL PREAMBLE]

Draft a state special education complaint based on this timeline.

Important: This is a draft only. The parent must verify their
state's specific complaint form and procedures before filing. Do
not promise outcomes.

Timeline of events (in date order):
  - [DATE]: [EVENT]
  - [DATE]: [EVENT]
  - ...

Alleged violations:
  1. [VIOLATION 1]
  2. [VIOLATION 2]

Proposed resolution sought by parent:
  [WHAT PARENT WANTS]

Output: a state complaint draft following the structure: caption,
alleged violations with specific regulation citations (34 CFR
§§300.x), facts supporting each allegation, proposed resolution,
and list of attached exhibits. Keep under 1,500 words.

End with a note: "Verify your state's specific complaint form and
procedures. Send copy to district simultaneously."
```

---

## Spotting bad AI output

Three red flags to watch for in any of the above:

1. **Made-up case citations** — if the LLM cites *Smith v. School District, 123 F.3d 456 (9th Cir. 2018)*, verify it exists. About half the time it doesn't.
2. **Outcome promises** — "this letter will get your child placed in..." — regenerate.
3. **Confident state-specific claims** without naming a state regulation — verify against your Procedural Safeguards or regenerate.

If any appear, re-prompt: *"Remove case citations, remove outcome promises, restrict state-specific procedural claims to those traceable to my state's Procedural Safeguards."*
