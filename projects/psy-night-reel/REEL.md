# Maya Magic × Psilosimon: event reel (ignis × Sterling, Dec 25)

A 22 s vertical reel (1080×1920, 30 fps) made from the 3-slide event poster
(`assets/src/poster.webp`). Each slide is shown in turn, the way the carousel reads.
The poster's layers were cut apart so that everything moves on its own.

## Timeline

| Time       | Scene                     | What happens                                                                                                                                                                                                                                                                                                                                                                                    |
| ---------- | ------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0–6.8 s    | `compositions/maya.html`  | The sun rises. Maya and the foreground ridge rise together. The torn-paper mountains slide in, the logos drop, PRESENTS opens. The MAYA MAGIC letters fall in one by one and the star spins in. The info column cascades in. At 4.3 s she sways and the title ripples with her. The card swipes left.                                                                                           |
| 6.8–13.6 s | `compositions/psilo.html` | The card enters from the right, mid-swipe. Psilosimon pushes toward the camera. The PSILOSIMON letters pop up along the arch. The peak and the tree layer slide in. The info column cascades in. At 3.9 s (local time) his point punches out and the title jolts on the same frame. The card swipes left.                                                                                       |
| 13.6–22 s  | `compositions/night.html` | The sun sets onto the horizon and the sky darkens to night. Then, one after another: 3/3 → THE NIGHT, → AT A GLANCE → date and time → location → the price box draws itself and ₹ counts up to 2199 → + TAX and the pill land → _Experience_ is written on → the amenities grid builds cell by cell → logos and fine print. Last: a light sweeps across the price and the icons bounce in turn. |

Always moving in the background (root, `index.html`): two layers of contour lines drift against each other, dust motes rise, the film grain re-rolls every 2 frames, and the carousel dots slide at each swipe. The sun is the carrier element: it rises, holds, then sets.

## Layers (all cut from the poster)

- `assets/layers/*-person.png`: artist cutouts (`hyperframes remove-background`, plus hand retouching).
- `*-scape.png`: the mountains, trees and village behind each artist. The area behind the person is inpainted.
- `*-ground.png`: the foreground torn-paper ridge. It moves with the person, so there is no gap.
- `*-tNN.png`: the title letters, one image each, taken from the poster's lettering.
- `logo-ignis.png`, `logo-sterling.png`, `night-ground.png`, `psilo-peak.png`.
- All other text is live text (Montserrat, Playfair Display, Allura in `assets/fonts/`). Copy edits go straight into the HTML.

## Rebuild

`tools/` holds the Python scripts that produced the layers (`extract.py`) and that generate
`index.html` + the two artist scenes from `tools/templates/` (`build.py`). They were run from a
scratch folder, so set the paths at the top of each script before you re-run them. `night.html` is hand-written.

```bash
npx hyperframes check
npx hyperframes render -o renders/psy-night-reel.mp4
```

## Notes / known trade-offs

- **Silent.** No music: HeyGen is not signed in. Add a track as an `<audio id="music">` in `index.html` (or sign in and ask for a music bed).
- **Safe zones.** The poster layout is kept as it was, so the logos sit near the top and the info text and amenities sit low. These overlap the Reels/TikTok UI zones; `check` warns about this (warnings only).
- The amenity labels are 25 px, under the 28 px phone-reading floor, so they fit the 4-column grid.
- `renders/` is git-ignored. `psy-night-reel-ig.mp4` (~40 MB, H.264 CRF 21) is the one to upload.
