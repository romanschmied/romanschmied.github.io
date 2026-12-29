---
number: 5
title: "On Criticism and Respect"
slug: "on-criticism-and-respect"
date: 2026-11-28
summary: "Why genuine technical criticism feels so hard: we mistake scrutiny for an attack, when criticism is respect and silence is what remains when respect dies."
cover: "cover.jpg"
cover_alt: "Editorial illustration for On Criticism and Respect"
tags: [TechnicalDebt, TechLeadership, SystemsEngineering, SoftwareDelivery]
linkedin_url: "https://www.linkedin.com/pulse/foresight-from-backend-criticism-respect-roman-schmied-55n6f"
---

We complain about a colleague's module, or spend months working around it in silence, instead of questioning it directly. **Why is genuine technical criticism so difficult?**

Because we treat criticism as an attack, when **criticism is respect**, and silence is what remains when respect dies.

In the [last post](/foresight/of-trees-and-forests/), one untuned parameter caused months of workarounds because nobody walked over to question my model. That comes from a reflex I catch myself in on both sides of a handoff: getting stuck in the **Hero** archetype, the adolescent drive to prove our worth through solitary dragon-slaying.

- **As the author:** After wrestling with a hard problem in isolation, our identity fuses with the artifact as a personal trophy. Having it criticized or pruned feels like our struggle was in vain.
- **As the neighbor:** Our own Hero instinct says to slay the dragon single-handedly inside our box. Asking upstream for an easier dragon feels like admitting limits and risking offending the other Hero.

When a neighbor does ask whether we can trim a solver's iterations or precision, the Hero reflex kicks in. We defend arbitrary defaults inside an opaque box with a wall of jargon (**"the Hessian is barely conditioned as it is, do not touch it with your -ffast-math"**). Peers get burned once and conclude we care more about our Hero status than about the truth.

That is the moment **respect is lost**.

When I lose respect for someone (or a colleague loses respect for me), **genuine criticism stops** and splits into two ways of erasing the other person:

- **Unproductive complaining (making the other go away):** With the box off-limits, frustration gets unloaded at the whole component (**"this module is way too slow"**). This is complaining that **serves to be heard, not to be helped**, fueling turf wars and rewrites from scratch.
- **Shutting down (making the other invisible):** Treating the component as an immovable wall and quietly building months of workarounds around it, never discovering a five-minute fix inside.

Those convoluted adapter layers in our architecture are frozen social workarounds around someone people stopped respecting enough to criticize. Worse, once peers stop criticizing an author, their feedback loop seals shut: **mental growth without external pruning** blinds even a seasoned expert at the boundaries of their box.

Science found a way to outgrow the Hero. Big egos are everywhere in science, counterbalanced by a culture where **harsh, well-meaning peer criticism is a form of love and respect**: testing your argument says I take you and your work seriously. Status comes from surviving scrutiny rather than defending an untouched monument, requiring both **giving criticism honestly and receiving it gracefully**.

### How is this relevant in practice?

**Cultivate direct criticism as an act of respect, before silence hardens into architecture.**

1. **Flag tentative assumptions at handoff.** An opaque monolith leaves neighbors only blunt complaints or silent workarounds. State which parameters are hard physics and which were prototype guesses (**"the core model is solid; I pulled that 99.9% threshold out of thin air"**). Pointing to our own soft spots turns criticism into an invitation to prune together.

2. **Watch the price we set for being told the truth.** How we receive a question today sets the price colleagues pay to criticize us tomorrow. Because peers who shut down simply go silent, catching this takes honest **introspection**: noticing when we (myself included) reach for jargon or defensiveness before colleagues stop trying and leave us inside our own blind spots.

3. **Read complaining and adapter walls as signals of broken respect.** When feedback turns into complaining that only wants to be heard, or black-box workarounds pile up between modules, genuine criticism has stopped. Re-open the box around a shared end-to-end observable so the friction stays on a physical measurement rather than on whose box is to blame.

Beneath all these habits lies the longer-term question for each of us: **how do we outgrow the Hero and become Adults?** Continue to [What Remains Ours](/foresight/what-remains-ours/).
