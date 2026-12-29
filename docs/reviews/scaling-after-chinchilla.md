PASS (tier standard, satellite of chinchilla)

Checked: crossover algebra and every number (script), against the extracted texts of Sardana et al. (sections 1-6), Muennighoff et al. (abstract, sections 3.1, 5, 6, appendix A), Llama 3 section 1 and LLaMA section 1.

Fixed: the example silently used the published constants (52 tokens per parameter), now stated and compared with the Besiroglu refit; added that the Chinchilla fit overestimates gains from long training; corrected the reading of the 16-epoch result; removed the rule that the token ratio reveals a builder's intent.

Added claims: LLaMA's inference argument; 17% cost example; 0.5% loss at four epochs; 27% smaller model; refit crossing and one exercise (ours, script).

Unverified (minor): Besiroglu constants are taken from the chinchilla check, not reread. The 8B token count comes from Sardana's citation of the model card.

Where to look: browser layout of the figure labels at 390 px (npm run browser not run).
