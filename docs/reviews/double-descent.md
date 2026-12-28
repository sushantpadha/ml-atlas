DRAFTED (needs Astra verification): Tier short.

Sources opened: Belkin et al. sections 1 and 2, Nakkiran et al. sections 1, 2, 5, 7 and 8, Hastie et al. sections 1, 3 and 6, all through a web fetch tool.

Checks run on CPU: `python3 checks/double-descent.py` passed. `npm run check` passed.

Checks unavailable: `npm run browser`. It needs Chrome, which this machine lacks. A separate script loaded the page in headless Chromium at 390 px in the dark theme and 1440 px in the light theme. It found no page overflow, equation error or clipped figure label.

Double-check:

- The average at 40 features is dominated by a few training sets, so its size depends on the seed. The script allows a wide range.
- The errors in the figure compare with the noise-free target. The training sets have noise with standard deviation 0.1.
- The penalty of 0.1 is fixed and not tuned, which is why the unpenalised curve ends slightly lower. The claim on tuned penalties refers to the setting of Hastie et al.
- The remark that language models are trained far from fitting every token is general knowledge.
