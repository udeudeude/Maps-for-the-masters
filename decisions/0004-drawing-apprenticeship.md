# Decision 0004: Learn to draw before making more maps

Date: 2026-12-07

The user and assistant agree that the visible drawings have shown no convincing artistic improvement across the long series of whole-map experiments. **Pause whole-map production and architectural iterations.** The persistent problem is insufficient artistic competence in contours, geological engraving and spatial drawing, not insufficient quantity of process or experimentation. This decision supersedes the earlier practice and proposed next-map tasks in decision 0003 and CURRENT_STATE.md, while retaining the fundamental **DESIGN, NOT ENGINEERING** principle.

## Practice instead

1. Work on **one very small, original editable SVG ink study at a time**. Start with one roughly six-inch piece of cavern wall and the bedrock touching it. No rooms, springs, map-wide diagrams, simulated systems or procedural geometry.
2. Examine the actual rendered SVG and relevant published Dyson Logos original maps at the same *detail* scale. Study where ink physically meets the boundary, how hatch planes collide, how contours vary and where negative space has purpose. Use an independent original drawing, not a copied tracing.
3. Make a drawing, render the **exact SVG**, inspect skeptically, revise it substantially or reject it; compare earlier versions side by side. The same artistic fault should not survive unchallenged into endless new projects.
4. Move to a bigger fragment only when the smaller one convincingly works. **No artwork promotion just because a revision was made or committed.** Preserve weak attempts as studies only when the diagnosis is useful.
5. Record a succinct account of what was seen, which marks were changed and whether their *appearance* improved. Engineering metrics and quantity of strokes have no standing as artistic evidence.

Source reference: [Dyson Logos, *The Travellers Caves* (2018)](https://dysonlogos.blog/2018/09/20/the-travellers-caves/), whose interlocking ink fields reveal a level of geological craft the current exercises have not attained. Neither Dyson Logos nor Christopher Alexander has judged our drawings.

Use the existing hourly schedule only as available; its cadence, count and expiration remain unchanged.


## Regular study of actual Logos drawings (added 2026-12-07)

**At the start of every drawing session, open and examine at least two contrasting published Dyson Logos maps, including an enlarged detail of natural-rock engraving; rotate references instead of relying on one favorite.** Compare their concrete visible features with the exact currently retained SVG. Record three specific observations and one clear difference between the originals before drawing. Use those observations to direct the next small fragment revision. Revisiting the same generic list of principles without reopening and looking at his maps does **not** count.

Use [the original-map visual-language reference notebook](../research/DYSON_LOGOS_VISUAL_LANGUAGE.md), including the artist's own crosshatching instructions, as a guide to what to look for. The recurrent craft standard is an intelligible heavy wall edge, short *interlocking groups* of unequal marks that create credible rock, contrasting open floors and controlled irregularity. His published maps vary substantially; do not turn any single period's hatching into a rigid formula. Keep the work independent and editable, with no copied tracing or enlarged composition until fragment quality is visibly better.

## Correction 2026-12-08: build stone from overlapping opaque shapes, not naked linework

The user identified a concrete construction failure in [Study 006](../studies/ink/006-bedding-undercut/study.svg): the cave edge, bedding planes, cracks, and almost all engraving use `fill="none"` paths. The only real filled forms are the background and a small black contact shadow. We have been drawing outlines and hatching *as unrelated linework*, while rarely allowing one rock body to visibly cover another.

**New priority for the next drawing: work from front/back relationships of surfaces.**

1. Draw a small set of original, individually editable, **closed rock-face shapes with opaque white fills and confident black strokes**, intentionally layered back to front in SVG paint order. Let a near shelf hide the far shelf and erase intervening strokes by actual occlusion; do not construct all the rocks as transparent overlapping outlines.
2. Give each visible face a coherent positive shape, edge, and relation to the open cave floor. The white fill is primarily a *mask and local plane*, not a claim that every white area is walkable floor. Keep the walkable floor unmistakable by continuous boundary and selective grain on the stone side.
3. Judge **the unhatched overlapping shape composition** first. It must already read as two rock planes, a tucked undercut and a real foreground lip rather than as mountains, tokens, triangles or floating capsules.
4. Only then add sparse, hand-composed hatching *inside/behind the relevant planes*, with the opaque foreground faces hiding unsuitable marks. Avoid uniform rakes and artificial black wedges. Black-filled cracks may be useful sparingly, but must be subordinate to convincing form.
5. Render and compare with Study 006 **at the same apparent scale**. Specifically test whether real occlusion improves perceived depth and shape readability; reject it if the result is simply a stack of white stickers.

This is a correction to the *drawing vocabulary*, not a technical feature request. No geometry engines, procedural illustration, optimization or test infrastructure. Continue original SVG drawing practice, not whole-map production.
