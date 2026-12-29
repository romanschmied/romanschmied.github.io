---
number: 3
title: "Dive Down the Stack"
slug: "dive-down-the-stack"
date: 2026-11-10
summary: "Patching a hardware flaw in firmware and hiding a firmware glitch in software turns simple principal into compound interest. Fix flaws at the layer where they live."
cover: "tech_debt_plot_mpl.png"
cover_alt: "Technical debt compounding across layers when workarounds pile up"
tags: [TechnicalDebt, TechLeadership, SystemsEngineering, SoftwareDelivery]
linkedin_url: "https://www.linkedin.com/pulse/foresight-from-backend-dive-down-stack-roman-schmied-7oqqf"
---

You patch a hardware flaw in firmware, filter a firmware glitch in software, and hide a software error in calibration. **Why does progress grind to a halt?**

Because when you build on top of missing coherence, you pay compound interest at every layer above it.

In [Part 1](/foresight/avoid-the-demo-trap/) and [Part 2](/foresight/build-for-coherence/), we saw that bringing a system to coherence is a psychological slog through the plateau where it feels like nothing is happening. In any stratified project (software to firmware to hardware, or rocket to engine to turbopump to turbine blade to superalloy), that slog happens across layers. Even on a working stack, adding a capability at the top exposes limits below and forces you to dive down and rework layers that already looked "done", stalling visible progress at the top. This is normal.

**Technical debt compounds when we refuse to dive down.**

Technical debt inside a single module is just simple principal: a rough design stays inside its box on the block diagram, and you can pay it off later in isolation.

Expensive technical debt happens between layers, when we leave lower layers untouched and patch their limits with a workaround higher up.

Take a simple example: a **noisy sensor**.

- You can reduce the noise at the source in hardware: buy a better capacitor and clean up the supply.
- Or you can leave the hardware untouched and average the data in firmware (low-passing).

Averaging in firmware feels like a quick win. Why does it turn into compound interest?

1. **The workaround creates a new problem.** Averaging reduces noise, but introduces latency (phase lag).
2. **The next layer up has to compensate for the workaround.** To fight the lag, the control loop in software cranks up the derivative term of a PID controller or adds a predictor, which re-amplifies noise and causes overshoot. You end up with a ridiculous stack of filters fighting each other instead of one better capacitor.
3. **The workaround locks in the flaw.** Once higher layers are tuned around that latency, fixing the sensor noise at the bottom changes the timing and breaks the compensations at the top. Paying off that small hardware principal now forces you to pay the accumulated interest by rebuilding the upper layers too.

When you treat lower layers as a black box, the only way you can fix a problem is by **adding clutter** on top. When you understand the stack and take the time to dive down, you **modify the existing structure** where the flaw lives, keeping the architecture small and coherent.

### How is this relevant in practice?

**Fix errors at the layer where they occur, not as workarounds at a higher level.**

1. **Budget for lower-layer work when building at the top.** A "top-layer feature" rarely stays at the top. Expect it to expose limits below, and give the team room to open up lower layers rather than forcing a top-level patch to hit a deadline.

2. **Keep interfaces strict, even when internals are rough.** A quick-and-dirty implementation inside one box is fine for a prototype, as long as it honors its contract with its neighbors. Keep shortcuts contained inside a module so they stay simple principal rather than compound interest.

3. **Make sure someone holds an overview of the entire stack.** Domain specialists for individual layers are fine, but to a pure specialist, neighboring layers are black boxes. You or someone on the team must be able to trace issues across boundaries and step into any layer. Someone has to do the diving.

So, what does it take to see both the trees and the forest? Continue to [Of Trees and Forests](/foresight/of-trees-and-forests/).
