# NoöPunk author prompt archive

This directory preserves **Tomi's substantial original NoöPunk design and development prompts** for later reference and reuse, including proposals that were abandoned, superseded or never implemented. It covers Story, Simulator and RPG together. It is **not** a transcript of everyday commands, a task tracker or a source of established canon.

## Mandatory procedure for every agent

1. For each incoming author prompt, ask whether it **clearly** concerns NoöPunk Story, Simulator or RPG; contains substantial original worldbuilding, theory, rules, narrative, design or development ideas; and is long and carefully composed. **If yes, archive it proactively.** This is a qualitative threshold, not a fixed word count.
2. **Do not archive** short instructions such as “do this”, “fix this”, merge requests, status checks, routine debugging prompts, casual film recommendations, unrelated project prompts or your own response text.
3. Before creating a file, search this directory by **date, topic and distinctive phrases**. Also look for previously saved copies elsewhere in the repository. Do not duplicate an existing entry. Rename an existing misnamed copy to the standard path, preserving its original content and, if possible, its history; never overwrite a distinct prompt.
4. Use `Prompts/DD_MM_YYYY_TOPIC_NAME.md`, where the date is the date of the **original prompt** and the topic is concise, descriptive and uppercase with underscores. For distinct same-day prompts on a similar topic, use descriptive filename suffixes.
5. Write **human-readable Markdown**: heading, original date, topic, source context, and **the author's actual original prompt**. Preserve wording, detailed concepts, examples, links, uncertainty and original language. Normalize transport formatting only (e.g. HTML escapes); avoid editorial rewriting. Distinguish archival metadata from original text.
6. For follow-up variants, preserve each original version or clearly labeled dated amendments; never silently rewrite earlier ideas to fit current canon. Do not promote archived ideas to current requirements without explicit authorization.
7. Exclude secrets, credentials and unrelated private data from the public archive. Note any necessary redactions. Do not archive material inaccessible to the agent or hallucinate a reconstructed original.
8. Commit or include the archive alongside the qualifying prompt's normal work when feasible and link it in the related issue or PR. This **documentation-only procedure does not override any development scope freeze** or permit work on currently inactive subprojects.

## Example

- [07_11_2026_PROMPT_LOGGING.md](07_11_2026_PROMPT_LOGGING.md): the original request that established this archive, tracked in [issue #1302](https://github.com/TomiToivio/NooPunk/issues/1302).
## Archive index

Newest first. Each entry is the author's own text, verbatim; metadata is archival, not canon.

| file | issue | subject |
|---|---|---|
| [24_12_2026_STREET_SHOOTER_FIRST.md](24_12_2026_STREET_SHOOTER_FIRST.md) | #1365 | Super-simple top-down shooter first: DDS-style simplicity plus increasing layers; Nivalis / Cloudpunk / Shadows of Doubt for life and evidence |
| [19_12_2026_GAME_FIRST_PLATFORM_1350.md](19_12_2026_GAME_FIRST_PLATFORM_1350.md) | #1350 | Game first: a tiny graphical game platform before the optional layers |
| [07_11_2026_SIMULATOR_FIRST_STRATEGIC_RESET.md](07_11_2026_SIMULATOR_FIRST_STRATEGIC_RESET.md) | #1286 | Strategic reset: the LaclauGPT simulator first, the RPG frozen |
| [07_11_2026_HELSINKI_2045_SCENARIO.md](07_11_2026_HELSINKI_2045_SCENARIO.md) | #1301 | 2045 Helsinki: Europol noir, three mainstream paradigm shifts, player freedom |
| [07_11_2026_TAG_FAMILIES_AND_GRAPHS.md](07_11_2026_TAG_FAMILIES_AND_GRAPHS.md) | #1283 | The five tag families, the four graphs and the CWN chassis |
| [06_11_2026_EU_TECHNOLOGY_AND_BUREAUCRACY.md](06_11_2026_EU_TECHNOLOGY_AND_BUREAUCRACY.md) | #1236 | EU technology, New European Idealism, Plato and Europol field operations |
| [06_11_2026_ASTRAL_DENSITIES_AND_SUPERSKILL.md](06_11_2026_ASTRAL_DENSITIES_AND_SUPERSKILL.md) | #1261 | Astral densities, I-space and P-space, and the superskill revision |
| [05_11_2026_PSI_ASTRAL_AND_GRAPH_DECISION.md](05_11_2026_PSI_ASTRAL_AND_GRAPH_DECISION.md) | #1178 | PSI scope, scripted Astral Projection, and the four graph families |

| [07_11_2026_ROMPPAINEN_DETECTIVE_PIVOT.md](07_11_2026_ROMPPAINEN_DETECTIVE_PIVOT.md) | #1310 | Pivot: detective interactive fiction instead of a full RPG; the RPG paused |

| [08_11_2026_ROMPPAINEN_PUBLIC_REFRAME.md](08_11_2026_ROMPPAINEN_PUBLIC_REFRAME.md) | #1322 | Public reframe: three ontological shocks, the new title, why the full RPG is paused |

Backfill of the prompts already in play, added when the archive first existed in the repository (#1302).
