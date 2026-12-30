---
title: "Data. COCO and Flickr30k"
part: 8
tier: full
status: done
tour: true
map-parent: tour
question: "How do you preserve every valid caption?"
essence: "Keep stable image identifiers when expanding annotations into pairs."
graph-edges:
  needs: [noise, shapes]
research:
  pack: false
  sources: [cocoapi, vision-flickr, scan]
---

## Topics

- task: One annotation file, two uses
- contract: The Dataset contract
- sources: Read the two formats
- fixture: A fixture you can check by hand
- hints: Graded hints
- check: Check your understanding

## Old plan, to trim

**Core.** Training consumes pairs while evaluation needs every valid match. An image identity that survives caption expansion lets the same annotations support both uses without leaking images across splits.

**Form.** Heavy. Give a Dataset contract, miniature fixtures and graded hints.

**Math.** Require image tensor C by H by W, caption string and stable image ID per pair. For m_i captions on image i expect sum_i m_i examples and one gallery entry per distinct image. Test shuffled annotations, repeated text on different images, unequal counts, missing files and disjoint split IDs. Specify a failure policy.

**Resources.** [cocoapi](https://github.com/cocodataset/cocoapi/blob/master/PythonAPI/pycocotools/coco.py#L90-L116) createIndex for image_id. [Vision Flickr30k](https://github.com/pytorch/vision/blob/v0.22.0/torchvision/datasets/flickr.py#L116-L175) lines 116-175 for the token-file convention. SCAN p. 9 sec. 4.1 for evaluation splits.

**Figures.** Draw an input fixture with two image IDs and blank relevance cells for the reader.

**Boundaries.** Recall noise and metrics. Hints ask which field identifies an image, which counts must agree and what survives shuffling. A caption index is unsafe as an image ID.
