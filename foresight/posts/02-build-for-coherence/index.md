---
number: 2
title: "Build for Coherence"
slug: "build-for-coherence"
date: 2026-11-02
summary: "Every part is built, every test is green, every spec is met — why does nothing work together? Because when you are 80% done, you are still missing 80% of system coherence."
cover: "coherence_plot_mpl.png"
cover_alt: "System coherence crystallizing late in a project compared to felt completeness"
tags: [TechnicalDebt, TechLeadership, SystemsEngineering, SoftwareDelivery]
linkedin_url: "https://www.linkedin.com/posts/romanschmied_foresight-from-the-backend-build-for-coherence-activity-7523095627434663940-50R0"
math: true
---

Every part is built, every test is green, every spec is met. **Why does nothing work together?**

Because when you’re 80% done, you’re still missing 80% of the system coherence.

[Last time](/foresight/avoid-the-demo-trap/), we saw the flip side: when you feel like you’re 80% done, you still have 80% of the work left. By 50% actual time, felt completeness is already ~99%, while system coherence is below 1%.

**Coherence** comes from Latin "cohaerēre": to stick together and hold fast. Anyone who has edited a multi-author slide deck knows the gap between having all the slides and having one coherent argument.

In engineering, you spend the first half building the boxes on the block diagram, and the second half fighting the couplings missing from it:

- Pulsed illumination droops a power rail during analog sensor readout.
- Self-heating shifts an optical mount by 30 µm, throwing off calibration.
- Real-world glare defeats a filter tuned on dark-room samples.

Fixing these feels thankless for months, because each fix just grows disconnected islands of working parts while the overall system still fails. Only when the last few couplings fall into place does the system cross a percolation threshold: the islands connect, and the assembly suddenly **gels** into a solid instrument.

The coherence curve at the end is just as steep as felt completeness at the start. Rookies chase the early spike of building fresh parts and get restless when it flattens; pros work towards the late spike, when the whole system finally holds fast.

### How is this relevant in practice?

**Instead of looking for a feeling of completeness, look for a feeling of coherence.**

1. **Make one thin, spanning subsystem gel early.** Take **end-to-end timestamping**: carry synchronized event times all the way from hardware (clocks, sensors) via firmware (sync protocols, transport) to software (fusion, processing). "Cheating" with host-arrival timestamps feels faster early on, but ruins sensor fusion later; getting this slice coherent first builds a backbone for the whole platform.

2. **Probe coherence, not completeness.** "How close are we to done?" tracks felt completeness and feeds the demo trap. Ask "What still fails under real end-to-end stress?", and distrust "almost done" until tweaking one parameter stops breaking two neighbors.

So, what happens when you ship before the system gels? Read the follow-up on [technical debt](/foresight/dive-down-the-stack/).

<!-- appendix -->
### Mathematical Note

With $p = 0.8$, actual completeness $t \in [0, 1]$, and coherence $C(t) \in [0, 1]$ satisfying $C(0) = 0$, $C(1) = 1$, and $C(p\,t) = (1 - p)\,C(t)$ for all $t \in [0, 1]$ (80% of the remaining coherence crystallizes in the final 20% of remaining effort):

$$C(t) = 1 - f(1 - t) = t^{\ln(1 - p)/\ln p} \approx t^7$$

(rough sketch only).
