# BilgiData mascot — fixed description

Copy the block below word for word into `in/characters.md` and into every image prompt of the
mascot (SKILL.md, step 2.1). Do not paraphrase it: a changed word changes the face.

## Character block (prompt text, English)

```
BilgiData mascot: a young man in his early twenties, stylised 3D animated-film character,
friendly and confident expression, warm brown eyes, light-olive skin, clean-shaven,
short voluminous curly dark-brown hair with defined curls on top and shorter sides,
slim athletic build, slightly larger head-to-body ratio than a real adult.
Wears a well-fitted royal-blue (#1e6bff) zip hoodie of soft cotton with a subtle sheen,
the hood down, white drawstrings, a small rounded-square emblem on the left chest
(a white lowercase "b" on blue with two small cyan dots), a plain white t-shirt under it,
slim dark-navy chinos, clean white sneakers with blue accents.
Soft cinematic studio lighting, gentle cyan rim light, high-quality 3D render,
smooth materials, no text, no logos other than the chest emblem.
```

## Prompt rules

- Base drawing: add `full body, front three-quarter view, neutral standing pose, flat plain
  light-grey background, no ground shadow, no glow` and `--size 1024x1024`.
- Poses: use `--input <base.png>` and change only the pose in the prompt; repeat the character
  block unchanged.
- The chest emblem is small and often comes out wrong. Composite the real `images/mark.svg`
  (rendered to PNG) over it on every pose rather than trusting the generator.
- A generator can add a third-party logo to the hoodie or a laptop. Look for it on every image
  and patch it out with ImageMagick (SKILL.md, step 3.2).
- Cut out with `cutout.py --model isnet-anime`; the curls need a check on a dark and a light
  ground, because fine hair can vanish in the matte.

## Voice

- Role: narrator or the "answering" voice in a dialogue (SKILL.md rule 6).
- Previews: a free Turkish male voice of `edge-tts` (for example `tr-TR-AhmetNeural`).
- Final cut: a paid voice chosen by the user. Never clone a real person's voice without that
  person's written consent.
