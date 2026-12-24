---
name: caption-typography
description: Design and sync captions and on-screen typography for short-form video so muted viewers understand everything and key words land with emphasis. Use on every reel, short, and talking-head edit.
---

# Caption Typography — Growthy Content OS
By Nobir Hossen. Original framework. Most viewers start muted. Design for it.

## Purpose
Captions are not accessibility extras. They are half the viewing experience.
Good typography makes the argument readable at a glance, on a small screen,
in bright light, with the sound off.

## Inputs Required
- Final voice track and locked script text.
- Brand fonts, colours, and emphasis colour.
- Platform safe zones and format (9:16 default).
- Language and address form required by the brief.

## Workflow
1. Transcribe the final audio. Never caption from the draft script alone.
2. Break lines by thought, not by character count. 3-6 words per chunk.
3. Time each chunk to the spoken words. Word-level sync where possible.
4. Set type large enough to read at arm's length on a phone.
   Test at 50% zoom. If it strains, it fails.
5. Emphasise 1-2 key words per chunk: colour, weight, or scale.
   Emphasis marks money, pain, or the turn. Not decoration.
6. Place captions in one consistent zone, clear of faces and buttons.
7. Add a subtle background or stroke only where contrast needs it.
8. Check line breaks never split a name, number, or key phrase.
9. Watch muted start to finish. The argument must survive silence.
10. Watch with sound. Captions must match speech word for word.

## Rules
- Exact words, exact numbers, exact names. No paraphrasing.
- Key phrase appears once with emphasis. Never echo it as a repeat card.
- One caption style per video. Mixed styles look like mistakes.
- Contrast first: light text needs dark backing or strong stroke.
- Never cover the hero visual, face, or platform UI with text.
- No all-caps walls. Caps for 1-2 precision words maximum.
- Font must support the language fully, including Bangla where used.
- Animation serves reading: fade or pop in, never bounce every word.

## Output Format
```
CAPTION PASS — [title]
Style: font / size / weight / colours / zone
Chunk count / average words per chunk:
Emphasis words chosen (and why):
Sync check: muted pass [ ] sound pass [ ]
Problem lines fixed:
Caption file / burned-in: [which]
Safe-zone check per platform:
```

## QA Checklist
- [ ] Muted viewing tells the full story?
- [ ] Every caption matches the spoken words exactly?
- [ ] Readable at 50% zoom on a phone preview?
- [ ] Emphasis only on pain, money, or turn words?
- [ ] Consistent zone, clear of face, hero, and UI?
- [ ] Names and numbers unbroken across lines?

## Failure Modes
- Auto-captions shipped unchecked, with wrong names and numbers.
- Tiny elegant type that dies on a real phone screen.
- Every word a different colour. Emphasis everywhere means nowhere.
