# BilgiData brand

Status: **DRAFT.** The palette in `brand.css` is a proposal and the SVGs in `images/` are
placeholders. Replace them with the official BilgiData files before a public video. Until then,
say in every brief that the brand assets are drafts.

## Voice and mood

- Technology education for a Turkish audience. Clear, confident, friendly, never childish.
- Professional, cinematic finish: studio lighting, slow camera pushes, shallow depth, light as a
  story tool (screens glowing on faces, data lines lighting up in `--accent-glow`).
- Mood follows the topic (SKILL.md rule 8): a playful product gets bouncy motion; security,
  data and infrastructure topics get a restrained treatment.
- Default language of the voice and the cards: Turkish. Check the pronunciation of English tech
  terms in a Turkish voice (SKILL.md, step 4).

## Brand shape

- Rounded rectangle tile, 12 px radius, `--accent` blue on the `--ground` night navy.
- Headline in Inter ExtraBold, `--ink` on light grounds, `--on-dark` on dark grounds, with a
  short `--accent` rule under it.
- Data motif: thin `--accent-glow` lines and small dots that connect objects. Use it as an accent
  on cards and transitions, not as a background pattern on every shot.
- One hero blue per frame. Cyan (`--accent-glow`) is light, not a second brand colour.
- One logo, one mark, **one mascot** (below).

## Mascot

BilgiData has a mascot: a young tech presenter. His fixed description is in `mascot.md`. Copy it
word for word into `in/characters.md` of every project and into every image prompt of him.

- He is a character, so he is drawn with `GEN_IMAGE` and animated as cut-out poses (SKILL.md,
  step 2). The look is a stylised 3D render; the animation is 2.5D (poses, parallax, camera,
  lip sync), not a rigged 3D model.
- Build his pose set once per brand and reuse it: base, walk, point, explain (open hands),
  think, react (surprised), thumbs-up, sit at a desk, type at a laptop. Mouth states closed,
  open, wide, and a blink. Keep the set in `assets/characters/bilgidata-mascot/` of the first
  project; copy it into later projects.
- Check every pose on a contact sheet for drift in face, hair curls, hoodie colour and chest
  emblem. Regenerate a drifted pose; max 3 tries.
- If the mascot is based on a real person, get that person's written consent before drawing
  him, and never clone that person's voice without written consent.
- **Chest emblem:** the BilgiData mark (`images/mark.svg`). Do not put a third-party logo
  (for example the Microsoft Windows logo) on the mascot or in the frame without written
  permission from its owner. An image generator can add one anyway: patch it out (SKILL.md,
  step 3.2).

## Frame

- Opening card (~3 s): `logo.svg` on `--surface`, video title, one short line.
- Closing slide (~4 s): `logo.svg`, the call to action, the BilgiData URL (to be supplied).
- Corner bug: `logo-white.svg` over dark scenes, `logo.svg` over light ones, bottom right,
  clear of the mascot's face.

## Files

| File | Used for |
|---|---|
| `brand.css` | every colour and font in the video (DRAFT values) |
| `images/logo.svg` | opening card, closing slide (PLACEHOLDER) |
| `images/logo-white.svg` | the corner bug over dark scenes (PLACEHOLDER) |
| `images/mark.svg` | the faint background mark on the cards, the mascot's chest emblem (PLACEHOLDER) |
| `mascot.md` | the mascot's fixed description and prompt rules |
| `fonts/` | licensed font files, loaded with `FontFace` before the first frame. Put Inter (SIL OFL) here: `Inter-Regular`, `Inter-Bold`, `Inter-ExtraBold` |

## To supply

- [ ] Official logo and mark (SVG preferred, else PNG with transparency)
- [ ] Official hex codes, to replace the draft palette
- [ ] Font files, if not Inter
- [ ] Website URL and motto for the closing slide
- [ ] Decision on the chest emblem (BilgiData mark by default)
- [ ] Whether the mascot is based on a real person (consent needed)
