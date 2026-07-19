# storycraft — 知識拆解片敘事工藝 skill

A Claude Code skill that turns flat "summary-style" scripts into stories people
actually finish. For knowledge videos, podcasts, and reels — 拆書、拆經典、歷史敘事 —
in Chinese/Cantonese.

## What it is

A compact, rule-based narrative playbook that Claude applies whenever you write or
review a script, a YouTube title/description, or a reel. It treats every piece of
content as one promise — "your current understanding is about to be flipped" — and
engineers the whole script around delivering that flip in stages.

## What it focuses on

- **起稿前四問** — the four questions that must be answerable before writing a
  single line: the flip sentence, the human anchor (戲眼), the running metaphor,
  and the takeaway.
- **Packaging** — a six-part title formula, plus a strict title/description
  complementarity rule (no repeated wording, every claim must be redeemable
  in-script).
- **Structure** — three structure families (懸念遞增 / thesis-first / listicle)
  with explicit climax placement, longest-beat budgeting, and a mandatory
  ending payoff in the final 6–10%.
- **Concreteness** — every abstract concept must be paid for in one of three
  currencies: an everyday-object metaphor, a trackable number, or a named
  person's line of dialogue. 古題材 gets 古今雙演繹 (historical case + modern
  scene, in pairs).
- **Retention** — open-loop bookkeeping: every hook opened is logged and repaid
  (or explicitly carried to the next episode). No dead loops, no unredeemed
  authority claims.
- **Integrity guardrails** — dramatized dialogue must be labeled, causes must not
  be oversimplified into distortion, and at least one counter-view is required.

## What you get

- Scripts that read as **stories, not caption lists** — with a hook in the first
  90 seconds, a properly placed reveal, and an ending that lands instead of
  trailing off.
- Titles and descriptions that **pull clicks without over-promising** — every
  packaging claim maps to a moment in the script.
- A **repeatable review checklist**: paste in any draft and Claude audits it
  against the same rules (loop accounting, climax position, concreteness,
  ending payoff) with specific fixes.
- Audio-ready output: the same rules apply cleanly to podcast VO scripts
  (聽覺-only phrasing, register switching between colloquial narration and
  formal quotation).

## Install

```bash
git clone https://github.com/ling9670/storycraft-skill
ln -s "$(pwd)/storycraft-skill" ~/.claude/skills/storycraft
```

Claude Code picks it up automatically as the `storycraft` skill; trigger
conditions are in the SKILL.md frontmatter.
