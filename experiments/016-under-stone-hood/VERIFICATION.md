# Experiment 016: artwork evidence

- Original editable vector artwork: [map.svg](map.svg). No raster image, filter rendering, automatic image tracing, or AI image generation is embedded.
- Previous work reviewed: the 015 source and its locally mounted SVG rendering; the new drawing was drawn separately with new contours, masonry arms, stair marks, flagging and stone hatch strokes.
- Visual iteration: initial full-fragment render exposed too much undifferentiated white court and a weak spring-head figure. Revision cropped around the key centers, redrew the dark undercut as an arch, strengthened the treads, and locally increased hatch/shadow at the source and rock-to-wall attachment.
- The finalized SVG was parsed with an XML parser and rendered using CairoSVG at 1200 pixels wide, then visually inspected. These checks establish that the artwork renders, not that the artwork is good.
- Exact committed text was fetched from GitHub: Git blob SHA `4dcad8f071a8b9192f68aa50b13c5554c3f9333c`, matching the locally rendered SVG text, including its final newline.
- The visual verdict remains **rejected**. A future drawing should not assume that 016's source, masonry, or stone hatch forms are good models.
