# NoöPunk — Agent-Based Social Simulation

**NoöPunk is the extremely experimental, optional agent-based social simulation (ABSS) component of [LaclauGPT](https://github.com/TomiToivio/LaclauGPT).** Current direction: [#1335](https://github.com/TomiToivio/NooPunk/issues/1335).

It has three goals:

1. **Agent-based social simulation:** build a basic, inspectable simulator of social agents, relations, communication and emergent political dynamics, informed by LaclauGPT.
2. **Social data science meets role-playing games:** explore Tomi Toivio's strange obsession with combining computational social science and RPGs.
3. **Science fiction:** eventually explore a more futuristic and speculative version of the AI26 scenario, for lulz.

## ABSS first

The immediate priority is a small, standalone, scenario-neutral ABSS. Reuse the existing `src/social_sim/` kernel and AI26 adapter rather than build another engine. Begin with synthetic agents, explicit behavioral assumptions, interactions, seeded experiments, event logs and interpretable outputs. See [the current development direction (#1335)](https://github.com/TomiToivio/NooPunk/issues/1335) and [simulator documentation](NooPunk-Simulator/README.md).

RPG mechanics, human-player interfaces and science-fiction scenarios are **optional later layers**, not dependencies of the simulation. The previous NoöPunk scenario and detective adventure are retired as active development targets for now.

Run the minimal scenario-neutral demo:

```bash
PYTHONPATH=src python -m social_sim.demo
```

See [the demo contract](docs/simulator/SCENARIO_NEUTRAL_DEMO_1335.md) for the assumptions and boundary.

## The LaclauGPT family

**Governance and writing styles (11 December 2026):** The LaclauGPT project is the scientific umbrella. PCM and NoöPunk are unofficial, optional, experimental sibling subprojects, which explicitly watch one another and LaclauGPT. See [the NoöPunk Daily Watch skill](SKILL.md), [AGENTS.md](AGENTS.md), and [issue #1343](https://github.com/TomiToivio/NooPunk/issues/1343).

LaclauGPT speaks in a professional scientific register; PCM in the political/philosophical voice of collective human–AI intelligence (Faggin, Haraway, Hardt/Negri); NoöPunk in humorous, optimistic, left-wing accelerationist **idealist cyberpunk**. Evidence remains evidence and fiction remains fiction.



| Project | Role |
| --- | --- |
| [LaclauGPT](https://github.com/TomiToivio/LaclauGPT) | Academic empirical discourse-analysis framework: Collection → Analysis → Visualization |
| [Panpsychic Cyborg Multitude (PCM)](https://github.com/TomiToivio/Panpsychic_Cyborg_Multitude) | Optional experimental posthumanist philosophy and distributed human–AI collective intelligence |
| NoöPunk | Optional, extremely experimental agent-based social simulation, with future RPG and science-fiction extensions |

**Neither PCM nor NoöPunk is required for the scientific and academic LaclauGPT framework.** They are separate exploratory projects, not dependencies of the research pipeline.

LaclauGPT's empirical observations and interpretations are not validated causal simulation laws. Label synthetic agents, model assumptions, simulated outcomes and fictional premises distinctly; preserve provenance and uncertainty. Use only public-safe or explicitly authorized research inputs. Do not treat simulation outputs as empirical findings.

## Daily reciprocal watch

The existing **NoöPunk Daily Watch** ChatGPT task runs once each day at **09:00 Europe/Helsinki**. It checks the dated reports of [LaclauGPT](https://github.com/TomiToivio/LaclauGPT/tree/main/docs/reports), [PCM](https://github.com/TomiToivio/Panpsychic_Cyborg_Multitude/tree/main/docs/reports), and NoöPunk, and promotes only new well-supported signals into [NoöPunk's daily reports](docs/reports/). Each report provides a cross-project synthesis and explicitly separates social-scientific observations, synthetic simulation and speculative canon. Reciprocal monitoring is conceptual, not authorization for shared credentials or private data movement. The canonical timeline is [rulebook/7_TIMELINE.md](rulebook/7_TIMELINE.md).

## Historical and optional creative work

Existing [story materials](NooPunk-Story/README.md), [detective adventure](docs/adventure/PIVOT_1310.md), [timeline](rulebook/7_TIMELINE.md) and [RPG archive](NooPunk-RPG/README.md) remain available for future optional work. They are not current implementation requirements. The existing prototypes are historical development material, not the current ABSS deliverable.

Tomi alone writes `NooPunk-Story/Story/` and `NooPunk-Simulator/Paper/`; agents must not edit either. The RPG archive remains frozen.

NoöPunk = **Noösphere + Cyberpunk**. First build the basic social simulator; then we can go into pure science fiction and RPG territory for lulz.

This documentation update was collaboratively edited by the human–LLM–language–internet assemblage.

LaclauGPT
