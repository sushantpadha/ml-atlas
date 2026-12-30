PASS: every remaining claim is proved in the chapter, supported by an opened source or `checks/continuous-batching.py`, or listed below as minor.

Checked: the schedule example, utilisation, Orca sections 3, 4.2 and 6.2, Sarathi-Serve sections 3 and 4 and abstract, Kwon sections 1 and 4.5, Patel section III, Graham Theorem 1 (OCR of the scan).

Fixed: a 512-token chunk was said to add 7.5 ms per step; in the chapter's own estimate a step of 64 decodes grows from 6.8 to 8.4 ms. The stall is now a lower bound. Orca and Sarathi figures carry their baselines and workloads. A growing shortage of batch members may be the batch limit as well as memory.

Added claims: two schedule bounds with proofs and extreme queues (random and exact tests in the check script); reservation arithmetic (invented example); chunk overhead and preemption.

Unverified, minor: Sarathi's abstract says up to 2.6x for Mistral 7B while its section 5 quotes 3.5x in one setting; the diagnosis advice is reasoning.

Not run: npm run check, npm run browser.

Where to look: section `bound` assumes unit step time and free prefill; figure labels at 390 px.
