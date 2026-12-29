---
number: 1
title: "Avoid the Demo Trap"
slug: "avoid-the-demo-trap"
date: 2026-11-01
summary: "A prototype looks functional in week two, so Product Management wants to ship on Friday. Why is this a terrible idea? Because when you feel 80% done, you still have 80% of the work left."
cover: "task_completeness_plot_mpl.png"
cover_alt: "Perceived task completeness versus actual work completed"
tags: [TechnicalDebt, TechLeadership, DeveloperProductivity, SoftwareDelivery]
linkedin_url: "https://www.linkedin.com/posts/romanschmied_technicaldebt-techleadership-developerproductivity-activity-7522581250260348928-O2I3"
math: true
---

A prototype looks functional in week two, so Product Management wants to ship on Friday. **Why is this a terrible idea?**

Because **when you feel like you’re 80% done, you still have 80% of the work left.**

At the start of a task, progress feels rapid. As time goes on, it slows to a crawl. Your feeling of "task completeness" runs far ahead of reality.

Why? Halfway through a project, the nature of the work completely flips:

The first half is spent **building components**: algorithms, libraries, scaffolds, API sketches (or picking parts, ordering PCBs, sketching shapes). Every step feels like an achievement: fast, tangible, and visible. *The mind smells progress.*

The second half is spent **bringing components to coherence**: integration, edge cases, race conditions, error handling, documentation. Suddenly, I spend two full days chasing a single timeout bug. *It feels like nothing is happening.*

By 50% actual time, perceived completeness is already ~99%. The entire second half of the project is spent emotionally stuck in the "final 1%" polishing plateau.

And this is the source of the classic "demo trap". The components exist; the coherence doesn't.

### How is this relevant in practice?

1. **Being "stuck at 99%" is normal. Don't ship the prototype.** The urge to say *"good enough is good enough"* is high. But components without coherence is just tech debt. You pay for it the moment you try to build the next feature on top of it. *Coherence is the actual job.*

2. **Greenfield bias is real.** Starting a new project feels great because you ride the steep slope of perceived progress. Mature systems feel slow. But stability and real value are built in the plateau, not the initial spike.

3. **Don't "Rewrite it in Rust" just yet.** Just because you miss rapid progress doesn't mean you should start over. Often, the urge to rewrite is just dopamine withdrawal from working in the plateau. The [second-system effect](https://en.wikipedia.org/wiki/Second-system_effect) will hit the exact same 99% wall.

So, how do we define coherence? Continue to [Build for Coherence](/foresight/build-for-coherence/).

<!-- appendix -->
### Mathematical Note

With $p = 0.8$, actual task completeness ("time") $t \in [0, 1]$, and felt completeness $f(t) \in [0, 1]$, we look for a relationship satisfying:

- $f(0) = 0$: the task starts uncompleted at $t = 0$.
- $f(1) = 1$: the task is completed at $t = 1$.
- $f\big(t + (1 - p)(1 - t)\big) = f(t) + p\big(1 - f(t)\big)$ for all $t \in [0, 1]$: 80% of the remaining feeling of task completeness happens in 20% of the remaining time.

The solution is

$$f(t) = 1 - (1 - t)^{\ln(1 - p)/\ln p} \approx 1 - (1 - t)^7.$$

Please see this formula as a rough sketch only.
