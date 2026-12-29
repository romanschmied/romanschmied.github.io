---
number: 10
title: "Noise and the Now"
slug: "noise-and-the-now"
date: 2026-12-29
summary: "Pink noise has bugged me ever since my PhD advisor shocked me with it half a lifetime ago. Balanced between eternal memory and instant amnesia, it shifts us from flat clock-time into now-centered time."
cover: "cover.jpg"
cover_caption: "What do I see right now? (image by Gemini Nano Banana, 2026)."
cover_alt: "A solitary figure holding a warm lantern out from a wooden skiff on a stormy sea"
tags: [Physics, SystemsEngineering, TechLeadership, MachineLearning]
linkedin_url: "https://www.linkedin.com/pulse/foresight-from-backend-noise-now-roman-schmied-9wamf"
math: true
---

At fifty years old, I am still stumped by mere reality itself: by the sheer presence of it all, and by how every moment arrives as a surprise that refuses to stay put. In all my searches, **1/f noise** (pink noise) is one of the very few concrete mechanisms that get a handle on why the present feels so vivid and fleeting. Bear with me for a quick nerd tour, because this reaches far beyond lab measurements.

In engineering, we picture a fixed world sitting out there waiting to be measured, blurred only by **white noise**: fast, independent fluctuations around one true value where averaging longer shrinks uncertainty cleanly toward zero. I wish the world worked this way: measure long enough, lock in the calibration, and never touch it again. My PhD advisor [Kevin K. Lehmann](https://www.linkedin.com/in/kevin-lehmann-94aa481/) shattered this worldview by pointing to the slow shifts already moving underfoot: **"In one year, you're gone; in ten years, this lab bench won't be here; and in a hundred years, the building will be gone."** So much for averaging my way to certainty.

Open physical, biological, and social systems are driven across **many timescales at once**: every time we zoom out, a new layer of change enters the picture, from electrical flicker and sensory adaptation to shifting tastes in art and fashion, all the way to ice ages. When many independent processes with vastly different lifetimes stack on top of each other across milliseconds, hours, and millennia, their combined fluctuations add up to **1/f noise**, putting roughly equal noise power into every factor of ten in time. Carried to its limit in pure 1/f noise, averaging stops helping altogether: staring at a steady signal for one millisecond or one year gives the exact same precision, because slower drifts keep undoing what averaging smoothed out. Worse, with the slow background drifting freely, **an isolated reading of "now" carries zero standalone meaning.**

But every decision, measurement, and action happens right now, and missing the moment means missing the signal. How, then, can we learn anything about "now"? The mathematics of 1/f noise gives a striking answer that echoes [On Measurement](/foresight/on-measurement/): **what we observe at "now" is always surprise**, the gap between this live reading and what the drifting past led us to expect. To cancel slow drift, any measurement must balance positive weight on "now" with equal negative weight across **"not-now."** Flat plateaus dissolve into slow drift; **reality speaks only through contrast and transitions.**

Comparing "now" against "not-now" immediately reshapes how we experience time. Just as ownership in [What Remains Ours](/foresight/what-remains-ours/) shifts us from flat Euclidean space to the **origin** of our own perspective, a world of 1/f noise forces the mirror shift in **time**, from flat clock-time to **now-centered time**. In pure white noise, the past stays equally valid forever, like a computer's uniform log. In pure random-walk (Brownian) drift, the past expires immediately: only the preceding moment matters, leaving total amnesia beyond one step. Balanced on the knife-edge between eternity and amnesia, 1/f noise gives time real depth. Like distant objects shrinking toward the horizon, the present sits in sharpest focus while slow drift creeps into every gap of time to blur the view, compressing the past into a **fading trace**: vivid yesterday, rougher last month, faint years ago. We often treat human forgetting as a flaw, yet for reading a drifting world, this fading trace is optimal filtering: a mind that weighted ten years of old baselines as heavily as yesterday would be blind to right now.

In the [last post](/foresight/coming-down-to-earth/), we came down to earth from airy abstractions; 1/f noise shows us that even solid ground moves beneath our feet. Yet I want last quarter's benchmark, a hard-won calibration table, or a two-year-old mental model of a colleague to stay valid so I can stop paying attention. Buddhism treats impermanence as a structural fact of existence, and physics agrees: clinging to a snapshot of a changing system means fighting the power spectrum of the world itself.

### How is this relevant in practice?

**Enough philosophizing: how do we actually measure in a drifting world?**

1. **Forget, but not too fast.** Balance "now" against a fading recent baseline. A standalone accuracy report, population coverage figure, or past conversion rate tells me little on its own, because slow drift moves the floor underneath it; a raw step-to-step difference (a full first derivative) swings to the opposite trap and amplifies fast jitter. Mathematically, 1/f noise calls for a **half-derivative**: comparing today's reading against a smoothed recent baseline cancels slow drift while averaging down jitter. The exact window shape is forgiving: contrasting today against just a handful of recent runs already captures almost the entire gain. Treat old evaluation datasets, architecture diagrams, and assumptions with steadily decaying trust, and watch how a metric settles after a change lands: in 1/f noise, the aftermath still reveals where the moving baseline actually sat.

2. **Keep moving.** Modulate a steady signal so averaging works again. Even our own eyes know this: without tiny involuntary eye movements, a motionless scene fades to gray within seconds. In 1/f noise, **a measurement system that sits completely still goes blind to its own signal.** Modulating at a regular rhythm (a **lock-in amplifier**) narrows sensitivity to a tight frequency band where slow drift drops out and long averages pay off again; even in one test, wiggling a knob both ways cancels drift on the spot. Alternating A/B/A/B benchmarks, modulating a sensor's LED at a fixed frequency, or toggling an old optimization off and on all use deliberate motion to keep a static state readable.

3. **Compare side by side.** Measure differentially against a live twin. We already do this when we hold two paint swatches together under the same light, knowing that memory cannot carry an absolute shade home. Comparing a subject against a matched reference at the same moment cancels shared drift across every timescale while keeping steady differences visible. Hardware pairs a detector with a dark pixel; clinical trials run placebo cohorts beside treatment; software runs A/B splits or canaries alongside the production fleet. The hard part is keeping the twin genuinely live when it feels like paying double. More than once, I have trusted a frozen baseline, only to realize that I was measuring how far it had drifted from production.

All of this assumes that the world drifts smoothly. What happens when slow drift pushes a system past a threshold and everything reorganizes all at once? Stay tuned for a follow-up on phase transitions!

<!-- appendix -->
### Bonus Nerd Note: Impermanence

For fun, [Matteo Fadel](https://www.linkedin.com/in/matteo-fadel-785015194/) and I built a tiny open-source C++20 and Mathematica library, [Impermanence](https://github.com/romanschmied/impermanence), for declaring variables that drift with $1/f$ noise the longer they sit untouched. Declare an impermanent variable and set it to a number, then read it back later to find that its value has drifted away. Useful? Hmm...

### Mathematical Appendix: The Causal Half-Derivative

The "half-derivative" in point 1 comes from [fractional calculus](https://en.wikipedia.org/wiki/Fractional_calculus): an operation that, when applied twice, yields the ordinary first derivative. In stationary $1/f$ noise on the full timeline, the exact real-time filter that whitens the stream into white noise is the causal Weyl half-derivative $\mathcal{D}_+^{1/2}$, sitting directly halfway between raw values (optimal in white noise, $1/f^0$) and first derivatives (optimal in Brownian drift, $1/f^2$).

On this whitened stream (which already applies the polynomial past weighting to the raw data), the optimal matched-filter weight for detecting a pulse $s(t)$ is simply $\mathcal{D}_+^{1/2} s(t)$, and its square gives the rate at which Fisher information arrives. In white noise, detecting a symmetric Gaussian bump $s_0(t)$ stays strictly local while the pulse is present, and its rising and falling halves contribute equally.

In $1/f$ noise (left), $\mathcal{D}_+^{1/2} s_0(t)$ becomes an asymmetric parabolic cylinder function that breaks both locality and time symmetry: most information arrives on the rising edge, learning stalls at a blind-spot zero on the falling edge ($t \approx 0.54$), and a slow negative power-law aftermath tail ($\sim 20\%$ of total Fisher information) keeps teaching us about the pulse long after it has vanished by pinning down where the drifting baseline sat. Switching to an equal-energy balanced up-and-down wiggle $s_1(t)$ (right, the first-order Gauss–Hermite pulse) doubles the Fisher information and makes the aftermath tail drop off rapidly.

![Causal half-derivative of Gaussian and first-order Gauss-Hermite pulses](transience_comment.png)
