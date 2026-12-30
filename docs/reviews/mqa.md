PASS. Verified scaled softmax, shared-versus-expanded attention, cache sizes and the traffic ratios with checks/mqa.py. Checked Shazeer (2019), sections 2.4, 3 and 4, and Tables 1 and 2.

Fixed the example to use scaled dot products, bounded the projection-dominated traffic estimate by n <= d, and distinguished logical cache access from physical device-memory traffic. Added test BLEU and the feed-forward width difference for the published timing comparison. Removed general prefill and training speed claims. No remaining factual claims flagged as unverified.
