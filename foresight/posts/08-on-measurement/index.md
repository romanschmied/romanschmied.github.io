---
number: 8
title: "On Measurement"
slug: "on-measurement"
date: 2026-12-15
summary: "Nature has no numbers: every readout freezes human choices inside an apparatus. Why protective not-yet-knowing keeps premature numbers from closing the case."
cover: "cover.jpg"
cover_caption: "Protective not-yet-knowing (image by Gemini Nano Banana, 2026)."
cover_alt: "Protective not-yet-knowing editorial ink portrait"
tags: [Physics, SystemsEngineering, TechLeadership, SoftwareDelivery]
linkedin_url: "https://www.linkedin.com/pulse/foresight-from-backend-measurement-roman-schmied-vu4wf"
---

**Nature has no numbers.** Every watt, millisecond, and degree is a bet that an instrument still tracks something real.

"How much power does this consume?" sounds like the simplest factual question in engineering, as if power draw were a barcode stamped on the side of the hardware. Behind it sit a thousand unspecified choices: which operating mode, which frame rate, which illumination level, which ambient temperature, idle or peak, average or worst case, glasses on the face or on the table?

We like to imagine that measurement strips away human judgment and delivers pure objectivity. In practice, **a measurement freezes human choices inside an apparatus and hands the output back to us looking like objective reality**.

Further, every measurement depends on **how the setup interacts with the system**, so we only understand a readout once we understand this interaction. A thermometer only ever reads its own temperature, relying on thermal equilibrium with the object that it touches and slightly altering it in the process. As Werner Heisenberg wrote in Physics and Philosophy, **"What we observe is not nature itself, but nature exposed to our method of questioning."** Even in pure software profiling, wrapping a function in start and stop timestamps looks like a trivial measurement until an optimizing compiler eliminates unused work or reorders the instructions. Your profiler still prints a clean number, and interpreting it requires knowing how the timing harness and the compiler interacted.

To produce a single scalar, the apparatus must also perform a radical compression, projecting a high-dimensional physical situation onto one axis and discarding everything else. Even then, the axis that a real instrument responds to is only partly under our control: temperature, ambient light, lab constraints, and shifting workloads tilt the detector's sensitivity away from the quantity that we hoped to isolate. Change the test protocol, and two honest teams measuring the same system end up living in different worlds.

Why do we keep forgetting all of this, treating crisp numbers as final verdicts even when the underlying choices stay unspoken? **Because not-knowing is deeply uncomfortable.** Even working alone in a lab or staring at my own profiler, I feel a wave of relief the moment a clean figure appears: 1.4 watts, 12.4 milliseconds, 1.1° accuracy. A tidy number buys instant **false closure**. It tempts us to stop questioning, drop the caveats, and let a rough artifact of one narrow setup harden into a fact that we start building on.

If nature has no numbers, why go to all this trouble to build detectors, test benches, and profilers? **Because a well-crafted measurement is how we invite reality to surprise us.** Just as real-world friction in the [last post](/foresight/friction-is-a-signal/) keeps our judgment grounded, an honest measurement exposes where our mental models fall short.

Surprise requires an open mind, which is where **protective not-yet-knowing** enters as the prerequisite for future knowing. Saying plainly that we do not know yet keeps a premature number from closing the case before the apparatus can teach us something new.

### How is this relevant in practice?

**Protect not-yet-knowing until the apparatus is ready, and then keep treating measurement as ongoing calibration.**

1. **Ask what would prove that your detector is lying.** When benchmarking code, inspect the emitted assembly or force observable side effects to confirm that the compiler kept the work intact. On hardware or models, spell out the assumptions linking physical behavior to the number, and wiggle every knob to see where the readout is most sensitive to perturbations.

2. **Keep the conditions attached to every number.** Whenever you record or share a figure for power draw, speed, or accuracy, write the defining workload, operating mode, and uncertainty bounds right beside it, or state plainly that the setup is not ready yet.

3. **Keep some messiness in the measurement setup.** You cannot list every blind spot in advance, because the unknown unknowns are what catch us. An overly sanitized lab measurement or synthetic benchmark hides its own limits behind clean, repeatable numbers. Preserving realistic variability (messy field data, varied workloads, failure cases) keeps your apparatus sensitive to unexpected fluctuations that reveal a relevant source of ignorance.

So much for external instruments. What happens when our own mind is the apparatus doing the measuring? Continue to [Coming Down to Earth](/foresight/coming-down-to-earth/).
