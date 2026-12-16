# Maya Magic × Psilosimon: event reel (ignis × Sterling, Dec 25)

A 33 s vertical reel (1080×1920, 30 fps) made from the 3-slide event poster
(`assets/src/poster.webp`). Each slide is shown in turn, the way the carousel reads.
The poster's layers were cut apart so that everything moves on its own.

## Timeline

| Time       | Scene                     | What happens                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| ---------- | ------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0–6.8 s    | `compositions/maya.html`  | The sun rises. Maya and the foreground ridge rise together. The torn-paper mountains slide in, the logos drop, PRESENTS opens. The MAYA MAGIC letters fall in one by one and the star spins in. The info column cascades in. At 4.3 s she sways and the title ripples with her. The card swipes left.                                                                                                                                                                                                                                                                      |
| 6.8–13.6 s | `compositions/psilo.html` | The card enters from the right, mid-swipe. Psilosimon pushes toward the camera. The PSILOSIMON letters pop up along the arch. The peak and the tree layer slide in. The info column cascades in. At 3.9 s (local time) his point punches out and the title jolts on the same frame. The card swipes left.                                                                                                                                                                                                                                                                  |
| 13.6–33 s  | `compositions/night.html` | The sun sets onto the horizon and the sky darkens to night. Then, one after another: 3/3 → THE NIGHT, → AT A GLANCE → date and time → venue → the price box draws itself and two tiers count up, ₹1499 + TAX STAG and ₹2499 + TAX COUPLE (no inclusions). Below that, the **Simon & Maya introduction**: the heading writes on, then the four paragraphs arrive word by word, one after another, about 3 s apart (keywords turn orange; earlier paragraphs dim while the next one is read). Logos and fine print come in at the end, then a light sweeps across the price. |

Always moving in the background (root, `index.html`): two layers of contour lines drift against each other, dust motes rise, the film grain re-rolls every 2 frames, and the carousel dots slide at each swipe. The sun is the carrier element: it rises, holds, then sets.

## Layers (all cut from the poster)

- `assets/layers/*-person.png`: artist cutouts (`hyperframes remove-background`, plus hand retouching).
- `*-scape.png`: the mountains, trees and village behind each artist. The area behind the person is inpainted.
- `*-ground.png`: the foreground torn-paper ridge. It moves with the person, so there is no gap.
- `*-tNN.png`: the title letters, one image each, taken from the poster's lettering.
- `logo-ignis.png`: the client's real ignis logo (`assets/src/ignis-logo-original.png`, black keyed out, gold kept). `logo-sterling.png`, `night-ground.png`, `psilo-peak.png`.
- All other text is live text (Montserrat, Playfair Display, Allura in `assets/fonts/`). Copy edits go straight into the HTML.

## Rebuild

`tools/build.py` regenerates `index.html` and the two artist scenes from `tools/templates/` (paths are relative to the project; edit the templates, not the generated files). `night.html` is hand-written. `tools/extract.py` / `key.py` produced the layers (they read `assets/src/slide*.png` and `cut*.png`, which are not in git).

```bash
npx hyperframes check
npx hyperframes render -o renders/psy-night-reel.mp4
```

## Notes / known trade-offs

- **Silent.** No music: HeyGen is not signed in. Add a track as an `<audio id="music">` in `index.html` (or sign in and ask for a music bed).
- **Safe zones.** The poster layout is kept as it was, so the logos sit near the top and the info text and amenities sit low. These overlap the Reels/TikTok UI zones; `check` warns about this (warnings only).
- The repo's `.gitignore` ignores `compositions/`, so the scene files are force-added. Layer PNGs over 500 KB (artists, scape and ground layers, grain) are not in git, because of the repo's non-LFS size limit.
- `renders/` is git-ignored. `psy-night-reel-ig.mp4` (~40 MB, H.264 CRF 21) is the one to upload.
