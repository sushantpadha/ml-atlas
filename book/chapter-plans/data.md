---
title: "Data. COCO and Flickr30k"
part: 8
tier: full
status: done
tour: true
map-parent: tour
question: "How do you preserve every valid caption?"
essence: "Training reads pairs of one image and one caption, while retrieval evaluation needs every caption that matches an image. An image ID that stays with each pair serves both, and dividing train, validation and test by image ID keeps a photograph from appearing in two of them."
graph-edges:
  needs: [noise, metrics]
research:
  pack: false
  sources: [cocoapi, vision-flickr, scan]
---

## Topics

- task: One annotation file, two uses
- contract: The Dataset contract (main result)
- sources: Read the two formats
- fixture: A fixture you can check by hand
- hints: Graded hints

## Left to other chapters

- noise: captions that fit an image but are marked as wrong
- metrics: relevance, recall at K and gallery size
- generalisation: why related examples stay on one side of a split
- experiment: drawing the candidate pool of each update
- results: reporting retrieval beside classification
