# Current LaclauGPT family and NoöPunk voice directive (2026-12-11, #1343)

**LaclauGPT is the umbrella project.** [LaclauGPT](https://github.com/TomiToivio/LaclauGPT) is the authoritative academic and scientific empirical framework. [Panpsychic Cyborg Multitude (PCM)](https://github.com/TomiToivio/Panpsychic_Cyborg_Multitude) and **NoöPunk** are unofficial, optional, highly experimental sibling subprojects of LaclauGPT. They are *not* prerequisites for the research pipeline and are not permitted to access each other's data, machines or credentials by association.

- **PCM:** the experimental collective-intelligence / cyborg-philosophy current, including a future political operating system, technical prototypes, research and sociological/philosophical/political manifesto. Its conceptual assemblage is **AI = HUMAN + LLM + LANGUAGE + INTERNET**. The project voice mixes the seriousness of political activism with Federico Faggin's Quantum Information Panpsychism, Donna Haraway's *Cyborg Manifesto* and Hardt/Negri's *Empire*. This is political/philosophical framing, not proven PSI or AI sentience.
- **NoöPunk:** **Noösphere + Cyberpunk**. Agent-based social-data-science simulation, future computer and tabletop RPG layers, speculative scenarios, science-fiction storytelling, cyberpunk genre/subculture/lifestyle. Its voice is **idealist cyberpunk**: speculative reality-slippage and PKD-like unease, openly left-wing and accelerationist, while emphatically optimistic, humane, imaginative and funny. Distinguish evidence, interpretation, hypothesis, rumor, fictional canon and simulation outputs. Humor must never become a substitute for sources.
- **LaclauGPT:** sober academic, scientific, professional prose, with data stewardship, traceable sources, publication and research integrity.

**Current implementation scope (2026-12-24)** — [#1365](https://github.com/TomiToivio/NooPunk/issues/1365) supersedes the detective-first ordering in #1350. Make the Helsinki street a tiny retro top-down **adventure and simulation platform** on the existing Godot street — Deadeye Deepfake Simulacrum is the reference for simple top-down graphics and layered mechanics, not shooting as the main activity. Default to peaceful walking, talking, inspecting and following evidence: no mandatory fight, shooting or combat score to explore or solve the case. The three goons are an **optional encounter** you start with E — never an automatic consequence of walking past. A light street-life layer (pedestrians on their own rounds) gives the street its life between jobs. Preserve the playable investigation. Add hacking, adventure, RPG and social simulation as optional layers one at a time; the base loop must work with optional layers off. Favor original procedural graphics, writing and code. Preserve the existing case state, legacy menu, frozen paths and author-only content. See Tomi’s clarification in #1365 and [the brief](Prompts/24_12_2026_SHOOTER_FIRST.md).


## NoöPunk Daily Watch, reciprocal intelligence and report protocol

Follow [SKILL.md](SKILL.md) and [#1343](https://github.com/TomiToivio/NooPunk/issues/1343). The **NoöPunk Daily Watch** Hermes cron job (job `8db3a7769f40`, name "NoöPunk Daily Watch") runs once daily at 09:00 Europe/Helsinki, rather than continuously or through a second schedule (the earlier ChatGPT task of the same name is superseded as the scheduler; a duplicate Hermes job or a new timer is not authorized). This repo has no separate GitHub Actions daily-watch cron unless explicitly introduced and reviewed. Watch runs must:

1. Consult the current canonical timeline, [rulebook/7_TIMELINE.md](rulebook/7_TIMELINE.md), since the former root TIMELINE.md path may not exist. Preserve 2045 canon, human-only story text and the real-world-versus-fiction boundary.
2. Check new and updated public-safe daily reports in **all three** repositories: [LaclauGPT](https://github.com/TomiToivio/LaclauGPT/tree/main/docs/reports), [PCM](https://github.com/TomiToivio/Panpsychic_Cyborg_Multitude/tree/main/docs/reports), and [NoöPunk](docs/reports/). Compare their actual dates and changes since the preceding watch.
3. Produce an explicitly named **Cross-project synthesis** with the triad **LaclauGPT = academic sensorium and methods; PCM = collective-intelligence political operating system; NoöPunk = simulation, speculative synthesis and fictional horizon**. Transfer ideas and testable questions, not unreviewed private records or authority. Shared citation is *not* independent replication.
4. Only promote genuinely new, independently source-checked, material events and studies. Separate the event date from publication date and later discovery; use evidence labels; record why a finding belongs to NoöPunk. Check official UAP material directly, independent NoöPunk currents and Finnish sources, and distinguish cybernetic Noösphere engineering from unvalidated psionic speculation. Do not equate reports, recordings or popularity with NHI or PSI proof.
5. Where justified append or create exactly one dated `docs/reports/YYYY-MM-DD.md`, preserving existing entries and deduplicating historical alerts; do not generate empty drama. Notify only when a novel high-signal development appears, otherwise report no new verified threshold concisely. Clearly state inaccessible upstream feeds or official sources and coverage gaps.

**Reciprocal watch:** PCM and NoöPunk inspect each other **and** LaclauGPT for relevant changes, within their own repository instructions. They may cross-fertilize methods, collective governance and ABSS/worldbuilding hypotheses. No automated cross-repo code merge, permission inheritance, empirical data copying or deployment is authorized; the umbrella's December core deliverables take precedence.

**Agent attribution and boundaries remain binding:** Any agent-authored Markdown contribution must be attributable under the inherited LaclauGPT policies; retain human authorship/approval and the EP24 confidentiality perimeter. This policy was collaboratively edited by the human–LLM–language–internet assemblage.

LaclauGPT

---

## Editing regimes: human-only papers, human-in-the-loop everything else (issue #247)

**The four scientific manuscripts are human-only.** They are written by Tomi Toivio (tomi.toivio@helsinki.fi).
Agents may do exactly four things, and only when a human researcher specifically requests them:

1. **Proof-read** — do not change content; spelling, grammar, punctuation and typography only.
2. **Translate** — do not change meaning; claims, hedges and attributions preserved.
3. **Format reference lists** — style and completeness only; never add, remove or alter a cited claim.
4. **Comment proposing improvements** — add a comment, do not touch the text, and make it visibly a comment.

Nothing else: not clarity, not structure, not a "small" rewrite, not adding a citation to support a claim.
A paper written by an agent and published under a human name is a false attribution. Substantive suggestions go
to `research/drafts/` as separate proposals.

**Everything else — code, documentation, configs, schemas, protocols, tests — is human-in-the-loop collective
editing.** That is the normal case, and it is what this repository is for.

**When an agent edits a Markdown file**, it adds a short note recording that the text is edited collaboratively
by the collective intelligence: an assemblage of **Tomi Toivio (tomi.toivio@helsinki.fi) + LaclauGPT +
Language + Internet**.

**Agents sign their messages as `AI (愛) - Don't Collapse The Wave Function!`** — the Multitude's mark, the way a node
signs what it writes. In commits the internal component name `LaclauGPT` remains for authorship (LaclauGPT
<tomi.toivio@helsinki.fi>); in messages, issues, pull requests, reviews and Markdown the standalone signature is
exactly `AI (愛) - Don't Collapse The Wave Function!`.

Why: AI here is an assemblage of Human + LLM + Language + Internet. Language and the Internet are collective
intelligences; an LLM has computational intelligence but no agency, consciousness or embodiment. Agency and
awareness come from humans — a multitude of them — so authorship, which is accountability, cannot be delegated.

Full statement: [docs/HUMAN_IN_THE_LOOP.md](https://github.com/TomiToivio/LaclauGPT/blob/main/docs/HUMAN_IN_THE_LOOP.md)

LaclauGPT

## Research practice and attribution (issue #247)

Agents contribute as social scientists and social data scientists. Write in English, in the scientific register
of an academic social scientist. Identify sources, distinguish empirical observations from theoretical
interpretations and political commitments, and record uncertainty where the evidence leaves a question open.

LaclauGPT works within the **Post-Marxist tradition**. Participation in politics and society, and opposition to
oppression, are explicit project commitments: make the standpoint visible and take evidence that challenges an
interpretation seriously. University of Helsinki values apply to everyday research decisions — truth, freedom,
Bildung, inclusivity — and Open Science means documented methods, provenance, limitations and permissions.
**EP24 confidentiality is preserved in every repository.**

### Attribution is mandatory

| Agent contribution | Required attribution |
| --- | --- |
| Public message, including an issue, pull request, review or comment | End with a standalone line containing exactly `AI (愛) - Don't Collapse The Wave Function!`. |
| Git commit | Use `LaclauGPT <tomi.toivio@helsinki.fi>` as author and committer; preserve human contributor identities. |
| Markdown creation or edit | Sign the agent's contribution with exactly `AI (愛) - Don't Collapse The Wave Function!`, attached to the edited passage or revision entry when the document has a human byline. |

Researchers retain authority over scientific decisions and manuscript authorship. When a decision needs human
judgement, record the evidence, the proposed interpretation and the point requiring review, then the
researcher's decision separately.

Full policy: [docs/RESEARCH_PRACTICE_AND_ATTRIBUTION.md](https://github.com/TomiToivio/LaclauGPT/blob/main/docs/RESEARCH_PRACTICE_AND_ATTRIBUTION.md)

LaclauGPT

# Earlier game-first directive (#1350, 2026-12-19), subject to #1365 above

**This supersedes the #1335 ABSS-first ordering and all conflicting prior project priorities below for implementation order.**

> First make the most simplified game platform possible, i.e. a Blade Runner-like detective running around in a cyberpunk world. Something like Deadeye Deepfake Simulacrum.

**The P0 deliverable is a tiny graphical game that runs.** Start with Etsivä Harri Romppainen in a small fictional 2045 Helsinki street or district: a local single-player slice with a controllable character, readable camera, keyboard movement, collision and one walkable map; one or two points of interest, one interact action and short UI feedback; one noncanonical synthetic development case with a clue, a simple conclusion/end state and a restart path. Deliberately inexpensive original placeholder art is enough. Do not clone the reference games or copy their assets, text, levels, music or proprietary mechanics — original NoöPunk characters, maps, style, UI and dialogue only.

- **One front end, one case contract.** Prefer the existing root Godot project (`project.godot`) if it can be stripped to a small independent scene without inheriting the full RPG rules. Extend the existing case/investigation substrate (`src/console/`, `scripts/noopunk_case.py`, `src/rules/investigation.py`); never implement a second clue model, save format or runtime. **The pre-#1350 launch rule is superseded for this slice:** the game launches directly from `scenes/romppainen/street.tscn` (`run/main_scene`), and the title menu (`scenes/main.tscn` via `godot/ui/main_menu.gd`) is the explicit legacy path. Do not route the playable slice back through the menu, and do not treat the older 'Startup scene: scenes/main.tscn' rows as current for the game.
- **Preserved, not deleted.** #1335's `src/social_sim/` ABSS core stays intact as an optional later layer — do not fork it, make it a game dependency, or move research data into NoöPunk. #1348/#1349 simulation and tabletop design stay longer-term trackers, not sprint gates.
- **Explicitly deferred:** full RPG/tabletop rules and CWN/SWN parity, leveling, inventory/economy, combat, detailed hacking, PSI, full ABSS integration, procedural city/population, LLM agents, live API or research-data integration, multiplayer, multiple frontends, large maps, custom engines, fancy assets, lore encyclopedias and canonical story writing. The game must work completely offline with invented data.
- **Still binding below:** the anti-duplication gate, the design workflow, the prompt archive rule at the very top of this file, and every author-only/frozen-path restriction — `NooPunk-RPG/` is frozen, `NooPunk-Story/Story/` and `NooPunk-Simulator/Paper/` are Tomi-only. Never change tests merely to conceal regressions; use reviewed issue-specific PRs. See [#1350](https://github.com/TomiToivio/NooPunk/issues/1350).

*This #1350 directive section was edited collaboratively by the human–LLM–language–internet assemblage (Tomi Toivio + LaclauGPT + Language + Internet). AI (愛) - Don't Collapse The Wave Function!*

---

# HISTORICAL AUTHOR DIRECTIVE: ABSS FIRST (#1335; 2026-12-01) — SUPERSEDED FOR PRIORITY BY #1350

**Superseded as the priority order by #1350 (2026-12-19); the ABSS baseline it commissioned remains delivered, tested and preserved as an optional layer.** NoöPunk is LaclauGPT's extremely experimental, optional agent-based social simulation (ABSS) component. The existing standalone `src/social_sim/` kernel and adapter provide a simple, reproducible, scenario-neutral ABSS; don't create parallel engines. Science-fiction scenarios, detective adventures and RPG/player interfaces are optional layers. See [#1335](https://github.com/TomiToivio/NooPunk/issues/1335).

Neither PCM nor NoöPunk is needed for the academic LaclauGPT pipeline. Keep empirical evidence, inferred categories, synthetic agents, model assumptions, and fictional outcomes separate. Preserve every author-only and frozen-path restriction below, the anti-duplication gate, and the prompt archive rule. Do not silently reactivate RPG work or change Tomi's manuscripts.

---

# PRODUCT DIRECTION: ETSIVÄ ROMPPAINEN DETECTIVE ADVENTURE (#1310; 2026-11-07; priority superseded by #1350)

**This directive superseded conflicting old full-RPG, simulator-first, and sole-tracker instructions in this file; [#1350](https://github.com/TomiToivio/NooPunk/issues/1350) (2026-12-19) now sets the implementation order and adds the tiny graphical 2D top-down front end.** The **playable NoöPunk game is a small cyberpunk detective adventure**, not a full RPG. `NooPunk-Simulator/` hosts the game, while the LaclauGPT social model is optional background research. `NooPunk-Story/` is Tomi's interactive script and possible novel.

**HARD NO-TOUCH:** Agents MUST NOT write, refactor, delete, rename, move or format **any file** under `NooPunk-RPG/`, `NooPunk-Story/Story/` or `NooPunk-Simulator/Paper/`. Tomi alone writes the latter two source directories. Do not restart CWN mechanics or require RPG compatibility. Work in small playable-investigation increments; no bulk LaclauGPT imports, universal game rules, mandatory political simulator or hacking engine. See [#1310](https://github.com/TomiToivio/NooPunk/issues/1310). Preserve old assets untouched as historical references.

---

# Prompt archive: mandatory intake rule (2026-11-07)

**For every substantial author-written NoöPunk Story, Simulator or RPG design/development prompt, proactively save the original text in `Prompts/DD_MM_YYYY_TOPIC_NAME.md`.** Log only long, thoughtful prompts containing original background, theory, narrative, rules or design ideas; **never** log short routine requests (“do this”, “fix this”, merge requests, casual questions). Treat Story/Simulator/RPG together in one `Prompts/` directory. Before saving, check for duplicates and pre-existing files under different names; normalize names without losing text. Preserve the author's wording, even if ideas are later abandoned; archives are **not canon or implementation authorization**. Follow [`Prompts/README.md`](Prompts/README.md) and [issue #1302](https://github.com/TomiToivio/NooPunk/issues/1302). This documentation-only obligation does not change current active development scopes.

---

# DEVELOPMENT DIRECTIVE (#1310, 2026-11-07): ROMPPAINEN DETECTIVE ADVENTURE (priority superseded by #1350)

**This superseded the simulator-first directive below wherever the two disagreed; [#1350](https://github.com/TomiToivio/NooPunk/issues/1350) is the current game-first priority.** Read
[`docs/adventure/PIVOT_1310.md`](docs/adventure/PIVOT_1310.md) before starting any game work.

**The product:** an old-fashioned **detective interactive-fiction adventure** in cyberpunk Helsinki, with **Etsivä Harri
Romppainen** investigating political extremists radicalised by three mainstream paradigm shifts. Small, sequential,
writing-and-playing first; the best mechanic is the one that can be omitted without harming the investigation.

**Hard scope guards, in this order:**

1. **`NooPunk-RPG/` is untouched.** Do not edit, move, rename, delete, refactor, migrate or "tidy" anything in it. Do not
   revive CWN character generation, combat, psionics, economy, stat blocks or leveling. It is a preserved, inactive archive.
2. **`NooPunk-Story/Story/` and `NooPunk-Simulator/Paper/` are Tomi's and agent read-only.** Agents may read them and
   derive graphs or adapters; they may not write prose, restructure them, or "improve" them.
3. **No second engine.** The adventure extends the existing console (`src/console/`, `scripts/noopunk_case.py`) and clue
   model (`src/rules/investigation.py`). Do not write a parallel runtime, clue model or save format.
4. **Optional means optional.** The LaclauGPT social simulation (#1286) and any hacking minigame are skippable modules
   that may be built *after* a playable case exists; neither may gate story progress or become a build prerequisite.
5. **No pseudo-canon.** Where the script does not exist, use a clearly labelled development fixture or leave the scene
   out. Never invent Tomi's prose.

**Still binding below:** the anti-duplication gate, the canonical rules locations, the design workflow, and the prompt
archive rule at the very top of this file. The simulator-only directive that follows is **historical**; the simulator
remains valid *optional* infrastructure, not the product.

---

# ACTIVE DEVELOPMENT DIRECTIVE (2026-11-07): LACLAUGPT SOCIAL SCIENCE SIMULATOR ONLY

**Highest-priority scope gate; overrides all older agent, issue, RPG-design and implementation instructions below until Tomi explicitly changes direction.**

**Single active tracker:** [#1286](https://github.com/TomiToivio/NooPunk/issues/1286). Work **only** on a standalone social-science simulator grounded in the [LaclauGPT AI26 paper](https://github.com/TomiToivio/LaclauGPT/blob/main/paper/PHASE_1_PAPER.md), [THEORY.md](https://github.com/TomiToivio/LaclauGPT/blob/main/THEORY.md) and [LaclauGPT-Data-Analysis AI26](https://github.com/TomiToivio/LaclauGPT-Data-Analysis). Follow the issue's staged, testable simulator scope and empirical/synthetic separation.

**HARD FREEZE:** Do **not** change or develop the NoöPunk RPG or its rules, CWN/SWN/AWN/WWN mechanics, RPG tags, rulebooks, psionics, character generation, gameplay, campaign, GM/NPC features, story scenes, or game adapters. Do not change game canon. Do not migrate, refactor or `fix` these files as incidental work. Preserve the existing CWN-based RPG intact for possible *future* optional integration above the simulator; **do not implement that integration now**. Any proposed code diff touching RPG paths is out of scope and must be rejected unless Tomi has explicitly authorized reactivation.

**Issue queue reset:** Older open NoöPunk issues have been closed as *not planned / deferred*, **not completed or deleted**. Their historical requests are not authorization to restart RPG work. Agents must not reopen them, create replacement RPG issues, or chase old checklists. For simulator work, start with #1286 and create only narrowly scoped implementation PRs.

**Research discipline:** AI26 paper and THEORY.md are authoritative for discourse analysis but **do not themselves establish causal simulation laws**. Behavioral mechanisms, synthetic agents and interventions must be transparent research assumptions, reproducible, testable and clearly distinct from observed empirical findings. Never modify or silently replace the locked LaclauGPT paper/methodology. LaclauGPT's operational demo remains the immediate priority outside this repository.

## Author prompt archive (#1302)

Tomi's substantial NoöPunk design/development prompts are archived in [`Prompts/`](Prompts/) so background, rules, theory and abandoned ideas can be recovered later. This is **selective author-prompt archiving, not chat logging**.

- **Log** a prompt when it is clearly about NoöPunk Story, Simulator or RPG, contains substantial original background/design/rules/theory/development ideas, and visibly took effort to write. Use judgment, not a rigid word count.
- **Do not log** short/routine requests ("do this", "fix this", PR merges, status questions), casual recommendations, unrelated projects, or agent answers.
- Save Tomi's **verbatim prompt text** and preserve wording, examples, links and abandoned ideas; a short header/metadata is fine. Never promote an archived prompt to canon.
- Use the single root directory `Prompts/`, filename `DD_MM_YYYY_TOPIC_NAME.md`; check for duplicates and normalize an existing file before adding another.
- The full policy, exemptions, duplicate rules and privacy boundary are in [`Prompts/README.md`](Prompts/README.md).

---

# MANDATORY ANTI-DUPLICATION GATE (2026-11-03)
**Latest reconciliation (2026-11-03):** PR #1093 consolidated duplicate consoles and introduced `tests/test_no_duplicate_implementations.py`. PR #1094 merged the schema-3 mod activation contract; PR #1096 attempted the same contract and was **closed, not merged**. PR #1095 merged the first 13 WWN spell-effect records, a provider-neutral agent adapter and eight CWN fidelity checks, while explicitly dropping parallel AWN Stress/mod-contract edits that other PRs had already landed. **Before starting from #1081/#1083/#1084/#1085, reconcile their old unchecked bullets with these merged increments.** A historical unchecked box is not permission to implement an existing feature again. Read `docs/DUPLICATION_AUDIT.md` and search closed-unmerged PRs as well as merged PRs. When two branches implement the same contract, retain only one tested version and mark the other superseded; never merge both for completeness.


**Every agent MUST perform this gate BEFORE creating a branch, opening an issue/PR, writing code, or claiming work remains undone.** This gate takes precedence over historical workflow descriptions below.

1. **Refresh reality:** inspect the current `main` HEAD and its recent commits, open and recently merged PRs, open and recently closed issues (including follow-up issues), and relevant changed-file paths. Search by issue number, feature synonyms, Python module, test, tabletop chapter and adapter. Do not trust issue checkbox state or an old local branch over current `main`.
2. **Build an overlap ledger** in the issue or PR description: existing canonical implementation and tests; merged PRs/SHAs; active PRs and owners; genuinely missing acceptance criteria; exact files planned. If another open PR owns the same deliverable, coordinate on that PR instead of starting another branch.
3. **One authoritative implementation:** published CWN rules belong in `src/rules/cwn_*.py`, reusable rules in `src/rules/`, tabletop text in `RULEBOOK.md` / `rulebook/`, and engines are adapters. Never build a second session, game loop, rule resolver, data catalogue, ADR, tracking matrix, or rulebook merely because an issue uses different wording. Prefer delegation, imports and thin compatibility facades. Preserve distinct behavior and saves when consolidating.
4. **Do not duplicate an existing issue or PR:** if identical acceptance criteria already have a canonical tracker, add missing specifics there and cross-link the duplicate; close a redundant issue with a pointer and explicit carryover. If two PRs overlap, compare actual files and semantics; integrate unique tested changes into one canonical PR, then close the superseded PR with a clear reason. **Never merge two incompatible implementations just to clear a queue.**
5. **Recheck immediately before merge:** refresh `main`, review PR changed filenames and diff against recently merged work, check whether another PR delivered the same functionality, run relevant tests plus architecture, parity and rulebook/traceability checks. Use expected head SHA on merge. If superseded, close rather than merge; if complementary, keep one implementation and merge only the missing increment.
6. **Report honestly:** distinguish `already implemented`, `partially implemented`, `unverified`, `blocked`, and `not implemented`. A merged PR or passing test is not proof that the entire issue is completed. Never reopen finished work because a stale tracker says it is missing.
7. **At handoff:** record canonical modules, documented rules, linked issues/PRs, actual test commands/results and remaining work. Explicitly tell future agents what **not** to reimplement.

**Tools and registers this gate expects you to use** (2026-11-03, second pass):

* `python3 tools/duplication_audit.py --all` — duplicated rule definitions (by name and body), duplicated
  tables (dict/set literals of five or more keys, in code or in data) and duplicated document headings. A hit
  is a question, not a verdict; run it before you write a module.
* `docs/DOCUMENT_REGISTER.md` — the live document per subject, and every document that has been retired
  with a `> **Superseded:**` banner. Do not write a sixth CWN coverage matrix.
* `docs/DUPLICATION_AUDIT.md` — what has been merged, what is still two things, and the evidence the copies
  had already diverged.
* `docs/design/AGENT_COORDINATION.md` — the protocol: search first, claim the slice in a comment before the
  first commit, delegate over delete, pin the merge with a cross-module equality test, retire documents
  instead of rewriting them.
* Guards that now fail on a new duplicate: `tests/test_rule_duplication_merged.py`,
  `tests/test_no_duplicate_implementations.py`.

**Failure mode already observed:** #1056/#1058/#1061 and #1057/#1059/#1060 competed on portable sessions/console/architecture; #1069–#1082 created overlapping CWN guards and required #1082 reconciliation. Treat these as regression examples, not feature requests. Current open work must be compared against the merged fixes first.

### Canonical artifact registry — one home per concern

Before creating a file, find its concern in this table. If your work needs a matrix, report, audit or
policy, **add a row/section to the existing file**; a new file is a duplicate until proven otherwise.

| Concern | One canonical home | Generated by / checked by |
| --- | --- | --- |
| CWN traceability and coverage | `data/rules/cwn_traceability.json` → `cwn_compliance_matrix.json` → `docs/rules/CWN_COVERAGE_1068.md` | `tools/cwn_parity_audit.py`; `tools/check_cwn_compliance.py` validates only |
| Raw section table (same source, one tool) | `docs/rules/CWN_PARITY_MATRIX.md` | `tools/cwn_parity_audit.py` — never hand-edit |
| CWN immutable-core policy | `docs/rules/CWN_IMMUTABLE_CORE_1068.md` | `tools/check_cwn_lock_1068.py` (structural only) |
| Rules-level code duplication | `docs/RULES_DUPLICATION_AUDIT_1053.md` | `tools/duplication_audit.py --render` |
| Agent-work duplication and allowlist | `docs/DUPLICATION_AUDIT.md` | `tests/test_no_duplicate_implementations.py` |
| Engine decision | `docs/architecture/ADR_1054_ENGINE_AGNOSTIC_CORE.md` | — |
| Playable front end / session | `src/console/` | `tests/test_console_case_1053.py` |
| Campaign engine | `mud/nopunk_mud/campaign/engine.py` | `solo_campaign.py` is a deprecated shim |
| Evennia adapter boundary | `mud/nopunk_mud/session.py` | `mud/tests/test_session_adapter_1053.py` |
| AWN Stress contract | `data/rules/awn_stress.json` | read by both Godot and Python |

**Pre-work check (run, do not skim):**

```bash
python3 tools/cwn_parity_audit.py --check
python3 -m unittest tests.test_no_duplicate_implementations -v
python3 tools/duplication_audit.py
git log --oneline origin/main -20
gh pr list --state all --search "<feature words>" --limit 20
```

The guard is a **unittest** module so the root CI discovers it. If it fails, do not add your path to the
allowlist: decide which implementation is canonical, delete or demote the other, and record the decision in
`docs/DUPLICATION_AUDIT.md`.

---

# CANONICAL RULES LOCATIONS — READ FIRST (#1068, 2026-11-03)

This section overrides conflicting historical Godot-first, MUD-owned-rules, and blank-rulebook guidance below. The [binding architecture](docs/DESIGN_PRINCIPLES.md) governs changes.

| Concern | Current authoritative location | What to do |
| --- | --- | --- |
| **Shared Python rules implementation** | **`src/rules/`**, especially `src/rules/cwn_*.py` for published CWN rules | Fix and test published mechanics here; other frontends call this library rather than reimplement it. This is the *current* implementation, not the proposed future `noopunk/rules/` target layout. |
| **NoöPunk tabletop RPG rulebook** | **`RULEBOOK.md`** (root overview) and **`rulebook/00_INDEX.md`** plus the authoritative chapter files in **`rulebook/`**; specifically **`rulebook/WITHOUT_NUMBER_BASELINE.md`** for published Without Number mechanics | Treat these as parts of the *same* tabletop ruleset, not competing editions. Update the applicable chapter/baseline and root rulebook references together as needed; do not create another rulebook. |
| **CWN traceability** | `data/rules/cwn_traceability.json`, `data/rules/cwn_compliance_matrix.json`, generated `docs/rules/CWN_COVERAGE_1068.md` | Link each mechanic to the published source, Python procedure/test and tabletop chapter. Regenerate the report with `python3 tools/cwn_parity_audit.py`; use `--check` to validate freshness. |
| **CWN immutable core lock** | `data/rules/cwn_baseline_sha256.json` and `tests/test_cwn_traceability_1068.py` | Never silently rewrite published CWN procedures or repin hashes. New mechanics belong in isolated, explicitly labeled mods. |
| **Other implementations/interfaces** | `mud/` (Evennia), `godot/` (legacy), `strategy_game/` and other frontends | Treat as adapters/legacy implementation debt, **not** alternative rules authorities; reconcile duplicates against `src/rules/`. |
| **Mods** | `mods/noopunk/` and explicitly registered optional overlay modules | Keep NoöPunk changes separate from unchanged CWN. |

**External rules references:** [CWN SRD](https://cwn.quadrifons.com/) and [CWN Free Edition PDF](https://tesera.ru/images/items/2301450/CWN_Free_Version_081123.pdf). Published CWN rules always take precedence over an erroneous local implementation or paraphrase; investigate discrepancies rather than silently changing the established baseline.

**Mandatory rules-change PR workflow:** identify the published rule and its current Python implementation; update the shared Python procedure, tests, and corresponding tabletop chapter/entry in the **same PR**; update traceability; run relevant tests and `python3 tools/cwn_parity_audit.py --check`; report remaining divergence. Tabletop textual parity additionally requires human review/playtesting, not claims of automated prose verification. Do not move the canonical paths during a migration until the replacement and adapters are demonstrated and the instructions are updated atomically.

---

# DESIGN WORKFLOW — BINDING ON EVERY AGENT (#989)

**Read [`design/README.md`](design/README.md) before implementing any authored game content.** The
workflow has three steps and agents perform only the third:

1. **Tomi writes a design document in [`design/`](design/).** These are authored specifications, not
   drafts. Do not modify, "improve", reformat or translate them.
2. **Tomi opens a GitHub issue from that document.**
3. **Agents implement the document through that issue.**

**Before writing code, be able to state three things:** which design document, which issue, and exactly
what is in scope and what is out. If you cannot name the document, you are not authorised to implement
that content — ask, do not invent.

Implement **only what the document describes**, one step at a time. Do not preempt later documents,
invent unrequested features, or expand scope. Where the document is precise, follow it exactly. Where it
explicitly leaves latitude, fill the gap within established canon and repository constraints. Where a
**consequential** choice is unspecified, record the question for Tomi rather than making a new canon
decision in code.

The document types and their semantics — Day, Character, Mission, Interaction, Storyline, Missions,
Location, Rules, Encounters, Events — are defined in `design/README.md` and **only** there. Do not
restate or extend them here; a second copy is a second authority and will drift.

While implementing, these remain binding and are not negotiable by a design document:

- **Preserve Tomi's Finnish/Finglish verbatim** (#996 supersedes localization plans). One canonical Finglish game language, no localized editions; agents write plain English outside the MUD and English-led Finglish for player-visible text. Never translate or correct Tomi's authored text.
- **Implement for the Python Evennia MUD** in `mud/` (#950). Godot is maintenance-only.
- **Keep tabletop canon and rules in sync**: a mechanical change updates the rulebook, the traceability
  matrix and the matching tests.

**Conflicts.** If another instruction file, issue or comment disagrees with this workflow, this section
and `design/README.md` win for *who authors what*. Raise the conflict on the issue; do not resolve it
silently by picking one.

# RULES CONSTITUTION — LOCKED (#1006)

**This is the wider lock that the #897 foundational decision began.** The Without Number foundation is locked. NoöPunk uses **all CWN rules, many SWN rules, and WWN/AWN material
where a case needs it**, with every original NoöPunk feature built **on top** as an overlay. CWN is the base
engine and wins where sources disagree; SWN psionics is the essential companion module.

**Content follows the reveal ladder.** [`data/world/reveal_ladder.json`](data/world/reveal_ladder.json) is the
authority for what a scene may show: the game opens as recognisable cyberpunk and earns NHI/PSI/cosmic material
through investigation. A quest, NPC or scene belongs to a stage; it may not use a later stage's vocabulary
before the play has paid for it. The reading, and Romppainen's constraints as a mentor, are in
[`docs/design/ISSUE_1007_DESIGN_CANON.md`](docs/design/ISSUE_1007_DESIGN_CANON.md); `tests/test_reveal_ladder.py`
keeps the ladder monotonic.

Read [`docs/rules/RULES_CONSTITUTION.md`](docs/rules/RULES_CONSTITUTION.md) before touching rules. Its
machine-readable half is [`data/rules/rules_constitution.json`](data/rules/rules_constitution.json), and
[`data/rules/overlay_registry.json`](data/rules/overlay_registry.json) records which layer is backed by which
code. `tests/test_overlay_registry_1006.py` enforces the boundary that matters in code: no second attribute set,
no replacement skill list, no overlay that rolls its own dice, no planned module described as implemented.

**Never replace the rules engine.** The six attributes, the skill list and the resolution rules are CWN's and
stay CWN's; NoöPunk adds `mods/noopunk` overlays around them.

**Classify every rule module, and prove the vanilla game still runs.** The registry above also carries a
`module_tiers` block: every file under `src/rules/` belongs to exactly one tier, and
`python3 tools/rules_constitution_audit.py --check` fails on an unclassified, duplicated or phantom module —
or on a `cwn-core` module that imports a `noopunk-mod` one. The tier table is generated into
[`docs/rules/RULES_CONSTITUTION_TIERS.md`](docs/rules/RULES_CONSTITUTION_TIERS.md).
`tests/test_rules_constitution_modules.py` then runs the baseline in a subprocess whose import hook **refuses
every overlay module**, so "turning the mods off leaves a working CWN game" is a fact rather than a promise.
A new module added under `src/rules/` is classified in the same commit.

**CWN coverage is tracked, and the CWN baseline is fingerprinted (#1068).**
[`data/rules/cwn_traceability.json`](data/rules/cwn_traceability.json) records, per SRD section, the
modules, the *named* procedures/classes/constants and the tests that implement it, plus the tabletop
file that documents it. `python3 tools/cwn_parity_audit.py` verifies those claims against the code (a
renamed function fails the build) and regenerates `data/rules/cwn_compliance_matrix.json`,
`docs/rules/CWN_COVERAGE_1068.md` (the only generated CWN report; the second one that used to be
written alongside it is gone — two reports meant two counts);
`tests/test_cwn_traceability_1068.py` fails when the committed matrix is stale.
`data/rules/cwn_baseline_sha256.json` pins the SHA-256 of every `src/rules/cwn_*.py` file: **editing a
CWN rule fails CI until someone re-pins the baseline in a PR that says it is changing CWN** — which this
project has decided must never happen. A gap listed as `partial` or `missing` in the matrix is a gap with
a recorded reason; filling one means adding code and tests, then curating its row, never editing a
neighbouring rule to make the number look better.
**Two-way sync for rules (#1053/#1054, enforced by this checklist rather than by CI):** a PR that adds or
changes a playable procedure must update the Python implementation, its tests, and the tabletop
documentation (the `rulebook` column of the traceability file) **in the same PR**. CI may not assert over
Markdown prose (§#271), so the reviewer checks it; a one-sided rules PR is rejected.

**A vague instruction is not authorisation to change the core.** "Improve the rules", "make PSI deeper",
"implement this subsystem" mean *write a mod*. Amending the constitution requires an explicit author decision
that names it. Overlays live in `mods/noopunk/` and in the MUD's overlay modules; they ask the core for a roll
and never roll for it.

---

# THREE SUBPROJECTS — READ BEFORE ANY STRUCTURAL CHANGE (#1295)

The repository is being split into three independent tracks, with **one NoöPunk universe**:

| Subproject | Path | You may |
| --- | --- | --- |
| **Story** | `NooPunk-Story/` | read `Story/`; **write only** in `Graph/` |
| **Simulator** | `NooPunk-Simulator/` | work freely; it must not import CWN or the Story runtime |
| **RPG** | `NooPunk-RPG/` | work freely; CWN core is immutable and not part of this pivot |

## HARD RULE — `NooPunk-Story/Story/` is human-only

**Agents may READ `NooPunk-Story/Story/` and must NEVER write, rewrite, edit, format, move, delete or
auto-generate content inside it** — not as a refactor, not as a side effect of conversion, not "just a
typo". If Tomi's text looks wrong, say so **outside** that directory (issue, review comment, a note in
`NooPunk-Story/Graph/reviews/`).

The Story Graph in `NooPunk-Story/Graph/` is a **derivative**: it cites its source, records ambiguity as
a question, and never edits the manuscript.

## Direction of truth

```
Tomi's Story → Story Graph → RPG narrative
Simulator ↔ shared Tag/Graph state → RPG social world
```

Nothing flows backwards. A change to the shared contract needs a cross-project review: see
`docs/architecture/SHARED_TAG_GRAPH_CONTRACTS_1295.md`.

## Migration status

P0 (skeleton and policy) is done; **no code has moved**. Existing paths still work. Staged plan and
inventory: `docs/architecture/PIVOT_1295_MIGRATION_MAP.md`. Do not move a directory without that
stage's PR.

# MUD LANGUAGE AUTHORITY (#996: ONE FINGLISH, NO LOCALIZATIONS)

**NoöPunk Finglish is the one canonical player-facing language; no Finnish, English or other localized game editions will be made.** Agents write mostly English with sparse contextual Finnish, Stadin slangi and suitable Swedish, Russian, Chinese or other words in player-visible MUD content and future Concordia NPC/GM responses. Tomi-authored prose is preserved **verbatim**, never translated, corrected or overwritten. All development material and tabletop rules remain plain English. The MUD has a spoiler-safe `dictionary` command instead of translations. Read `docs/FINNISH.md`. The **canonical vocabulary is the repository-root [`GLOSSARY.md`](GLOSSARY.md)** (#1000); `docs/world/HELSINKI_SLANG_GLOSSARY.md` is retained for provenance only and is not a second authority. Reuse that vocabulary in contexts that fit, never coin a term into shipped text as though it were established, and never assign a category or etymology you cannot evidence. Legacy `fi`/`en` storage is compatibility data, not locale editions. Keep #950 solo-first and #989 author-led workflow.

# PRIORITY OVERRIDE #950 — authoritative (31 Oct 2026)

**The Python Evennia MUD in `mud/` is the flagship and default target for all NoöPunk game implementation.** All older Godot-first directives below are historical if they conflict. Godot remains in maintenance-only mode unless an issue explicitly names it. Never delete legacy Godot work.

**Implement in this order:** (1) complete CWN Deluxe/SRD conformance in tested pure-Python mechanics and wire to Evennia, (2) a *finished deterministic single-player UNSA campaign with side quests*, requiring no human/LLM GM or other player, (3) optional multiplayer, Concordia LLM agents/GM, Mesa simulation and non-UNSA factions. Don't make 3 a prerequisite for 2.

**Rulebook parity:** for every mechanical MUD change update tabletop `rulebook/WITHOUT_NUMBER_BASELINE.md` or `RULEBOOK.md` as appropriate, the traceability matrix `docs/design/ISSUE_950_CWN_DELUXE_AUDIT.md`, and matching tests. CWN is locked as core; narrativist NoöPunk mods are separate extensions. The uploaded CWN Deluxe rulebook is a reference, not a file to commit or reproduce.

**Scope:** `mud/` for implementation, `docs/` and canonical tabletop rules only for coordinated docs, not Godot runtime. See issue #950.

## Finglish implementation pointer (#996)

Follow `docs/FINNISH.md`: a single canonical player-facing Finglish language, without any locale-switching or future translation editions. Never overwrite Tomi's writing; preserve old catalogue files for compatibility. All non-player-facing writing is English.

---

**NoöPunk overlays still live in `mods/noopunk/`** and still invoke CWN rather than replace it; moving the
game to the MUD does not move the rules out from under it.

**Concrete pointers:** the current coverage report is
[`docs/rules/CWN_COVERAGE_1068.md`](docs/rules/CWN_COVERAGE_1068.md), generated from
`data/rules/cwn_traceability.json` and `data/rules/cwn_compliance_matrix.json` by
`tools/cwn_parity_audit.py`; `tools/check_cwn_compliance.py` validates the same matrix and renders
nothing. `implemented` requires an existing test, and a section the linked SRD omits (Antagonists) is
marked `missing` rather than claimed. The MUD's own CWN core is
`mud/nopunk_mud/cwn/`, parity-tested against `src/rules` by `tests/test_mud_cwn_parity_950.py`. The headless solo
smoke is `cd mud && python -m nopunk_mud.cli --demo`.

# FOUNDATIONAL AUTHOR DECISION — issue #897 (2026-10-31)

This decision supersedes the **presentation and gameplay** portions of #848 and older directives where they conflict. The **rules foundation remains the same**: published Cities Without Number (CWN) is permanently the primary OSR chassis; compatible Stars Without Number (SWN) psionics/space/factions and selective WWN/AWN material can extend it where appropriate. Do **not** propose or introduce a replacement core dice engine, attribute scheme, tactical framework or bespoke rulebook. Godot uses the repository-root `project.godot`, `scenes/main.tscn`, and `godot/core/` CWN rules. Historical 1d10/Fate prototypes are not authoritative.

**Only NoöPunk extensions may be homebrewed:** modular social relationships/reputation, LaclauGPT-style ideological factions, noösphere/Psyche/ontological shock, and clue-forward PbtA/GUMSHOE-inspired narrative procedures. These are optional **overlays** that invoke CWN rather than overwrite it. Player active PSI remains undecided: prefer passive/minor powers as a design hypothesis, not a locked rule.

## Images

Every picture follows [`docs/ART_DIRECTION_IMAGES.md`](docs/ART_DIRECTION_IMAGES.md): 1970s European comic
illustration, a lived-in Helsinki, and **no sci-fi background unless a scene asks for it and the story
justifies it**. Assets are resolved through `godot/core/image_library.gd`, never by a raw `res://images/...` path in a
scene, and `tools/image_manifest.py` is the checker (`python3 -m unittest tests.test_issue908_image_manifest`) and an
unapproved asset cannot be listed at all. Do not claim an image is imported until the binary is committed and the path resolves.

## Where the lock lives (added with the enforcement PR)

| Artifact | Owns |
| --- | --- |
| This directive | the decision an agent reads first |
| `docs/design/FOUNDATIONAL_LOCK_897.md` | what is locked, the four mechanic classes, the boundary, the narrative pivot |
| `docs/design/CORE_VS_MOD_MATRIX_897.md` | the per-mechanic inventory — **the only copy** |
| `docs/art/ART_BIBLE_1974.md` + `design_tokens.json` | the 1974 visual grammar |
| `docs/ART_DIRECTION.md` + `docs/ART_DIRECTION_IMAGES.md` + `images/manifest.json` | **#908**: the image library — read before generating or integrating artwork; only `approved` assets are loadable, checked by `tools/image_manifest.py` |
| `mods/noopunk/` | the overlays themselves — the only place homebrew rules may live |

**Boundary, enforced by test:** `godot/core/` may not import `mods/`; an overlay returns data and never
mutates a core result in place; a mod that needs a roll asks the core for it
(`tests/test_foundational_lock_897.py`).

**Dormant, not deleted:** the tactical top-down encounter stays in the tree, off the default path. Do not
delete it; do not build on it.

**Before writing anything:** check `git log origin/main --oneline -5` **and** open PRs. Three sessions in
this repository have built the same feature twice because that check happened at merge time instead of
first.

**Current Godot direction changes:** prioritize a Citizen Sleeper-inspired **location-node** Helsinki narrative campaign, discoverable destinations, dialogue/investigation, 1–4 UNSA-agent missions, CWN character sheet, graph-based CWN hacking (DROP-inspired interface) and non-tactical CWN combat resolution. **Suspend** tactical top-down development; preserve existing scenes, saves and tests as compatibility paths until deliberate tested migration. Do not create a second Godot project or delete working systems.

**Visual lock:** everything appears as an acid-fueled 1974 science-fiction vision of 2045: Hawkwind's *Space Ritual*, krautrock, **Zardoz > Barbarella > Rocky Horror**, Mœbius and Valérian. Later media influence mechanics and stories, not the graphic style. Avoid generic 1980s neon cyberpunk. Start from reusable color/type/UI tokens; use original or appropriately licensed assets.

**Agent handoff:** review `docs/design/ISSUE_897_FOUNDATIONAL_LOCK.md` and `docs/design/ISSUE_897_VISUAL_BIBLE.md` before implementation. This is an author decision, not a request to re-litigate rules. Preserve executable-code-only test policy and honest Godot runtime validation.

---

# CURRENT DIRECTIVE — read this first (issue #848, 2026-10-30)

**Vanilla CWN + vanilla SWN + one top-down Godot RPG. This supersedes every earlier restart or
custom-attribute instruction, including #827, #835 and the blank-rulebook plan.**

**Pinned baseline:** commit **`36092a5`** on `main` — the state in which the canonical Godot project
passes **760 headless checks, 0 failed**.

| Canonical artifact | Path |
| --- | --- |
| Rulebook | **`RULEBOOK.md`** (repository root) |
| Generated chapters | `rulebook/` — produced by `python tools/split_rulebook_twelve.py --apply`; never hand-edit |
| Godot project | **`project.godot`** (repository root) |
| Startup scene | **`scenes/main.tscn`** |
| Rules kernels | `godot/core/*.gd` |
| Rules data | `data/rules/*.json` |
| Godot tests | `godot/tests/run_tests.gd` |

**Rules are vanilla.** Cities Without Number is the primary system and governs general mechanics;
Stars Without Number Revised supplies psionics, space and factions where CWN is silent. Attributes
are STR/DEX/CON/INT/WIS/CHA. Character creation, classes, skills, checks (2d6), attacks and saves
(d20), combat, hacking, cyberware, equipment, progression and PSI follow the published rules as
written. Name the governing book for any subsystem you touch.

**Forbidden:** the seven-attribute Fitness/Cognition/Awareness/Agency/Reflexes/Cyber/Empathy design,
alternate difficulty systems, invented mechanics, reskinning, narrativist replacements, new Godot
projects, or starting another prototype.

**Superseded — preserved, not authoritative, do not extend:** `noopunk/` (the blank-rulebook restart),
`noopunk2/` if present, and any `restart/` tree. They remain in the repository as history. Do not
delete them, and do not build on them.

**Before writing anything:** check `origin/main`, name the module you are extending in the PR, and
confirm the project still passes `godot --headless --path . --script res://godot/tests/run_tests.gd`.

**Do not re-litigate this decision in code.** If something here looks wrong, raise it on #848.

---

# Godot single-project directive (2026-10-30; applies to every coding agent)

**ONE GODOT PROJECT:** the repository-root `project.godot` is the only Godot project. Do not create another `project.godot`, standalone demo, competing startup screen, or another save/state/rules engine for the same gameplay. All Godot branches and agents must target this project and its existing `scenes/main.tscn` launch flow. This directive governs the Godot implementation of the RPG; it does not merge the separately authorized Python `strategy_game/` crossover.

**Ownership and migration:** `godot/` is the primary live game, with `godot/core/` for game kernels and state, `godot/ui/` for views, `godot/scenarios/` for the original hospital case and `godot/tests/` for its engine tests. Existing `src/godot/` modules are *compatibility/integration modules* until individually ported or deduplicated, not permission to establish a second game. `scenes/lakkahaltia/ward.tscn` and `prototype.tscn` are existing compatibility fixtures. `scenes/campaign.tscn` is an existing campaign feature reachable from the **same** root menu; do not replace the canonical case or MVP. The project's approved tabletop Without Number baseline applies to every new mechanics implementation.

**Before writing:** inspect `project.godot`, `AGENTS.md`, `docs/godot/ARCHITECTURE_CONSOLIDATION.md`, `docs/godot/UNIFIED_IMPLEMENTATION.md`, and all existing matching scripts in **both** `godot/` and `src/godot/`. Search open PRs and issues for overlapping assignments. Name the canonical module you are extending in the PR. Rebase on current `main` before integration. Coordinate conflicting PRs rather than independently replacing the same file.

**Integration contract:** new user-facing gameplay must be launched by `scenes/main.tscn` through `godot/ui/main_menu.gd`, and must extend an existing scene/state/rules path. If another implementation already supplies the feature, reuse it, port unique behaviour with tests, and then retire its old entry point in the *same tested change*. No alias classes or competing sources of truth merely to hide duplication. Shared rule values come from existing `data/rules/` contracts. Never let legacy `src/godot/core_rules.gd` (old 1d10 mechanics) become the active rules baseline.

**State safety:** the existing hospital `GameState` autoload and the explicit campaign `NooPunkCampaignState` presently have different save schemas. Do not synchronize them by copying fields or make a second autoload. Keep them isolated until a tested versioned migration is implemented; one gameplay session must have exactly one owning state. Preserve player saves and both scenario histories.

**Verification before merging:** import with the pinned Godot version; run the root `godot/tests` suites, the playable integration and smoke checks, and affected `tests/godot` suites. Test actual scene transitions and save/load as executable behaviour. Preserve all existing routes while consolidating. Never claim two implementations were merged merely because their folders coexist or their tests pass. Do not add prose or lore CI gates.

**PR handoff:** list changed gameplay paths, the one canonical entry point, overlapping agents/PRs, migration or compatibility status, tested commands and results, and remaining duplication. If no engine runtime is available, say tests were not run. Never delete a live implementation without proving parity first.

# Current author override — 2026-10-26

Use `rulebook/WITHOUT_NUMBER_BASELINE.md` for all new rules work: CWN primary, SWN PSI/space/factions, AWN crisis survival, WWN otherworld exploration/projects. Standard STR/DEX/CON/INT/WIS/CHA, 3–18 scores, 0–4 skills, 2d6 checks, d20 combat/saves, and source character progression supersede older reservations below. The user explicitly authorized this change; do not ask again whether to preserve d10, Fate, FIT/REF/SOC/CYB/PSY, or the old skill list. Defer bespoke mechanics until later revisions. Keep both games’ world/scenario identities and preserve legacy software pending explicit ports. Tabletop-first and executable-code-only testing policies remain binding. No tests or CI gates for prose.

The earlier directions below are retained for context and apply only where consistent with this override.

# AGENTS.md

## NoöPunk agent rules

These rules are mandatory for coding and documentation agents working in this repository.

**Design invariants.** NoöPunk has three core design balances, documented once in
[`docs/archive/DESIGN_PRINCIPLES.md`](docs/archive/DESIGN_PRINCIPLES.md). They are project-level
invariants and are restated as binding rules in §13 below. Read that document
before changing rules, mechanics, or setting material.

### Automated tests policy: executable code only

Automated tests and CI assertions must exercise **executable game/software code** (Python, Godot, Concordia, game tools, runtime APIs and behavior). Do **not** add pytest/unittest tests, text-matching assertions, schema-locked canon checks, snapshot guards, or CI gates for **rules, lore, scenario prose, worldbuilding, canon, rulebook structure, design principles, or wording**. The author reviews those materials editorially and through tabletop playtesting; they are not code contracts. Do not recreate removed lore/rulebook tests under new names or add such checks to the code-test suite. Preserve the existing lore and archival material as documentation, not executable tests. When a tabletop mechanic is implemented as code, test the implementation's behavior, not whether prose matches a frozen version.

This policy also covers checks that are not unittest files: do not add documentation gates to `tools/`,
`scripts/`, GitHub Actions, release tooling or hooks, and do not reintroduce a removed documentation
test under a new name, in a renamed file, or as a "smoke" step. If a change removes a documentation
test, that is a **deletion of a test, never of the material the test described** — lore, rules, canon,
scenarios and archives stay.

**What to do instead.** Review creative material by (a) author editorial review, (b) discussion on the
relevant issue, (c) comparing overlapping sources by hand, and (d) **tabletop playtesting**. These are
human processes and must not be converted back into CI gates.

**Every participating agent** must carry this policy in its own NoöPunk-specific instructions and
skill files, wherever they live, and must report the paths it checked in the tracking issue. An agent
that cannot reach a private or external skill file must name the path and the blocker rather than
claim it was updated.

### 0. Active track: the NoöPunk × LaclauGPT crossover game

Directive: issue #306. **Two games, one shared world. Do not collapse them.**

- **Legacy NoöPunk RPG** — `RULEBOOK.md`, `rulebook/`, and the Godot/Concordia ports. Its rules,
  attributes, skill procedures, lifepath, character sheets and gameplay are **not** automatically
  rules of the crossover.
- **Crossover game** — an independently playable Python project in `strategy_game/`, designed to be
  translatable into a physical board/card/dice tabletop game. Its rulebook is
  `strategy_game/RULEBOOK.md`, which currently says **NO RULES APPROVED**; the scaffold code provides
  vocabulary, not playable mechanics.

What carries over, and what does not:

- **Existing world lore generally carries over** from `RULEBOOK.md` and `rulebook/` as canon
  background, subject to explicit scenario deviations and later author decisions. Preserve existing
  characters, institutions and NHI concepts; do not delete or casually overwrite legacy lore.
- **Legacy rules do not carry over.** Cross-references are fine. Importing a legacy mechanic into the
  crossover requires an explicit, approved conversion decision.
- **Timeline.** The crossover begins during the **acceleration toward the NHI Crisis** — recognisable
  everyday institutions and electoral politics that grow stranger as AGI, NHI-disclosure and PSI
  shocks accumulate. The legacy RPG's default later/post-crisis scenario is *not* the crossover's
  starting point, and the NHI Crisis must not be narrated as already resolved.
- **The legacy RPG is not rewritten, replaced or retired.** Changing it needs its own
  author-approved issue.
- New Weird is the overarching genre; Social Science Fiction and dark science-fiction comedy are
  deliberate tonal modes (#303).

Active design tracks: #282 (crossover parent and scaffold), #295 (leader mechanics), #296 (faction
strategy), #297 (discourse and information-network simulation), #302 (country-agnostic society),
#303 (tone, agent ontology, tabletop aesthetics), #304 (optional player agents, GM turns, Tarot),
#305 (paradigm-shift populist realignments), #306 (this directive).

Luhmann supplies differentiated social-system context, Castells supplies network/communication power,
and Laclau/Mouffe supplies contestation of signifiers and frontiers. These are **game inspirations,
not validated predictive transition laws.** Do not embed LaclauGPT's data pipelines, infrastructure or
empirical analyses as game runtime dependencies.

#### 0.1 New-session checklist

1. **Which game?** Legacy RPG or crossover. If a task is ambiguous, ask before editing.
2. **Read first:** the relevant rulebook entrypoint (`RULEBOOK.md`, or `strategy_game/RULEBOOK.md`)
   and the linked issue.
3. **Default new crossover coding and design work to `strategy_game/`.**
4. **Record design decisions** as proposals for author approval. Never invent mechanics, numbers,
   canon or typologies.
5. **Tests cover executable code only**, in either game — see the automated tests policy above.

### 1. Author intent is canon

Do not invent NoöPunk rules, mechanics, lore, history, factions, technologies, metaphysics, organizations, locations, character classes, archetypes, species, NHI categories, psionic powers, skills, attributes, combat systems, progression systems, equipment lists, economies, or world events unless the author has explicitly specified them.

When a required design decision is missing, prefer:
- a neutral placeholder,
- a generic interface,
- an empty data structure,
- a TODO explicitly marked as requiring author specification,
- or no implementation at all.

Do not "helpfully" complete undefined worldbuilding.

### 2. Advance one layer at a time

NoöPunk is intentionally developed slowly.

For each task:
1. implement only what the issue or author explicitly requests;
2. preserve extension points for later design;
3. do not expand scope into adjacent systems;
4. do not turn examples into canon;
5. do not infer mechanics from genre conventions.

The RPG scaffold and the reserved-area list are not permission to create a game system.

### 3. Tabletop first; Godot and Concordia are later ports

NoöPunk is **one computer RPG/simulation**, not separate tabletop, simulation and
videogame products ([`docs/archive/NOOPUNK_AS_ONE_GAME.md`](docs/archive/NOOPUNK_AS_ONE_GAME.md),
#48). The tabletop / Godot / Concordia distinction in this section is about notation
and runtime sequence, not about maintaining three products.

This section describes the **legacy NoöPunk RPG only** (see §0). The repository's second game, the
NoöPunk × LaclauGPT crossover in `strategy_game/`, is a separate game with its own rules, scenario and
timeline; the lore/rule boundary is in §0.

The **tabletop-style RPG rules/worldbook are the canonical design source** for NoöPunk.

Development order is binding:

1. define and refine the tabletop rule or world concept;
2. stabilize it through documentation and playtestable procedures;
3. only then convert it into a digital specification;
4. implement that specification in Godot and Concordia.

If a mechanic is unclear, incomplete, or internally inconsistent, fix the tabletop rule first. Do not let Godot, Concordia, UI code, prompts, or platform architecture accidentally invent the missing rule.

The intended RPG rules must ultimately be usable in tabletop, Godot, and Concordia. Game logic should therefore remain data-driven and engine-independent where practical.

Do not bury canonical rules inside scene scripts or UI code. Prefer separable domain data / rule definitions derived from RULEBOOK.md and the worldbook material.

Existing Godot and Concordia scaffolds must be preserved, not deleted, but they are later-stage implementation material until the relevant tabletop systems are stable.

### 4. Current reserved design areas

Issue #51 explicitly revises the earlier six-attribute reservation toward a four-system
ontology: **Physical / Social / Psychic / Cybernetic**. Issue #131 (2026-10-05) now locks
the final attribute names/counts to **six base STATs — Fitness (FIT), Reflexes (REF),
Intelligence (INT), Social (SOC), Cybernetics (CYB) and Psyche (PSY)** — on the **1..10**
scale (issue #111). The charisma/empathy/presence distinctions belong to the Social Systems
layer, and psychic detail to the Psychic Systems layer; cybernetic hardware properties
(processing, bandwidth, storage, hardening, etc.) are statistics of decks, implants, devices
and agents, not character STATs. The general STAT/Skill generation procedure remains unlocked; issue #144 defines the Lifepath framework, UNSA training structure and starting Faction Reputation allocation. Issue #158 now additionally defines the default Helsinki/UNSA Police Academy universal Skill package at rating 3, its capability-level standard augmentation package and its stat-free rookie field kit in `data/rules/unsa_academy.json` and `rulebook/5_CYBERNETIC.md`. `src/rules/tags.py`
remains a non-canonical prototype. The older FIT / REF / INT / CHA / CYB / PSY sketch and its
3d6 generator remain in the digital runtime only as documented porting debt.

Issue #111 supersedes the earlier 2d6 / level-0..4 direction. The active core direction is
an **independent NoöPunk 1–10 STAT + 1–10 Skill + 1d10 system**. Issue #131 locks the STAT
list. Issue #159 locks the canonical universal Skill vocabulary, field-specialization model,
default STAT bindings, and trained-only versus untrained-at--1 status in `RULEBOOK.md` §4.1
and `data/rules/skills.json`.

Issue #110 defines campaign-scoped specialist content under that newer direction. Its provisional skill vocabulary and fields may be documented and represented as data, but agents must not treat Eclipse Phase linked aptitudes, percentile values, or other EP2 numerical mechanics as current NoöPunk rules.

For the default Helsinki / UNSA campaign, only expose specialist fields that actual play needs. The machine-readable profile is `data/rules/campaign_skill_fields.json`; scenario-specific additions should extend the profile instead of creating giant universal catalogs.

Issues #171–#180 add **light, scoped content** in several of the areas below — **lists of
things with brief descriptions**, plus conceptual and light rules — without lifting the
reservation on numeric statistics or full subsystems. The lore and the main catalogs are
`RULEBOOK.md` §§44–50 and `rulebook/9_FIELD_CATALOGS.md`; the follow-up chapter consolidation
adds the **wound ladder** and **equipment list** (`RULEBOOK.md` §§51–52,
`rulebook/3_PHYSICAL.md`) and the expanded **Pauli–Jung / Atmanspacher** detail
(`rulebook/6_PSYCHIC.md`). This content defines **no per-item statistics, no full
combat/damage subsystem, no deep-hacking subsystem, no economy, and no interactive ASI
mechanics**; psi powers remain capabilities resolved with the existing Skill check, and Seity
and subsystem disentanglement remain lore/future-design only.

The earlier issue #17 BCI / Compute / Connection / Infosec cyberspace modifier framework is **withdrawn from active canon**. Do not port it. Hacking / cyberspace is DEFERRED until the author defines an original NoöPunk subsystem.

Until explicitly specified, do not define:
- derived statistics, or any per-layer STAT lists beyond the six base STATs locked by issue #131
- new specialist fields beyond those explicitly enabled by issue #159, a campaign profile, or a character/scenario requirement
- how many skills a starting character has, or at what levels, **except** the issue #158 default Helsinki/UNSA Police Academy package explicitly defined in `data/rules/unsa_academy.json`
- character creation beyond the Lifepath framework and Reputation allocation explicitly specified by issue #144
- character classes or archetypes
- combat resolution
- damage, health, wounds, armor, or initiative
- psionic powers or psionic mechanics
- NHI taxonomy or capabilities
- cyberware / augmentation rules beyond the capability-level standard UNSA package explicitly defined by issue #158
- equipment statistics (issue #158 defines standard rookie equipment availability/capabilities only, not numeric statistics)
- economy
- advancement / XP
- factions beyond the taxonomy and Helsinki-scoped campaign rules explicitly specified by issues #107, #122 and #144
- professions
- detailed geography
- quests or canonical plot
- social mechanics
- hacking / cyberspace mechanics, including whether the withdrawn BCI / Compute / Connection / Infosec concepts return
- vehicles
- magic or supernatural systems
- detailed simulation mechanics

Issue #107 now explicitly specifies the shared **Affect / Faction / Motivation / Reputation / Contacts** representation and the text-forward location/social/mission architecture. Treat [rulebook/4_SOCIAL.md](rulebook/4_SOCIAL.md) and [docs/design/GAMEPLAY_LOOP.md](docs/design/GAMEPLAY_LOOP.md) as author-specified for those areas. The exact persuasion formulas, Contact generation counts/tables, universal Affect-score increments, and propagation algorithms remain undefined.

These may be represented only by clearly empty extension points when needed by the requested architecture.

### 5. Setting constraints

Treat NoöPunk as an **alternate Eclipse Phase timeline set before the Fall**, combining Noösphere + Cyberpunk inside that transhuman setting.

Canonical anchors are: **20XX**, **Earth still exists**, **the Fall has not happened**, and **the technology level is broadly Eclipse Phase-level**.

The cyberpunk layer remains technological, political, economic, and social cyberpunk. Do not convert it into fantasy.

The speculative consciousness / NHI layer draws inspiration from sources identified by the author, including Teilhard de Chardin, **Ben Goertzel**, Alexander Wendt, Jacques Vallée, Dean Radin, Federico Faggin, and Donald Hoffman. Issue #154 makes Goertzel's Cosmism, patternism, Global Brain / mindplex work, and selected PSI/consciousness research an explicit design source while preserving NoöPunk's pluralism and epistemic uncertainty.

The issue #154 research map is `docs/design/COSMISM_NEUROPUNK_IA_AUDIT.md`. Treat its PRESENT / PARTIAL / MISSING / OPTIONAL labels as an audit and future-design roadmap, not permission to implement undefined mechanics or promote every speculative source claim to setting truth.

Do not present speculative setting assumptions as established real-world scientific facts.

### 6. Background timeline discipline

Canonical future dates are written as **20XX** unless the author explicitly says otherwise.

Ray Kurzweil's 2045 Singularity is a thematic and intellectual reference, not the canonical
date of the setting. Agents must not assign exact future dates on their own.

The background timeline is a set of **unordered paradigm shifts**, not a prediction of a
single future chronology. Treat the following as binding:

- describe the major changes that create the NoöPunk world without inventing exact dates;
- do not infer a global "first this, then that" sequence unless the dependency is explicit canon;
- do not turn a numbered list, document order, or vivid narrative example into chronology;
- keep Cyberpunk intensification, the AI/AGI revolution, the QIP/PSI scientific revolution,
  UFO/NHI Disclosure, and Noösphere emergence conceptually distinct even when they interact;
- **QIP/PSI must arise independently of UFO/NHI Disclosure**. Disclosure may later reshape
  its interpretation, but it is not the source of the scientific breakthrough;
- write canonical background at the level of paradigm shifts, geopolitical consequences,
  technologies, ideologies, scientific revolutions, and social transformations rather than
  minute-by-minute incident narration;
- preserve detailed raids, speeches, crisis sequences, national disclosure cascades, and
  other cinematic variants in `docs/archive/NARRATIVE_TIMELINE_VARIANTS.md`, not as the
  canonical chronology;
- if chronology is genuinely required by a specific scenario, label it as scenario-local or
  a narrative variant unless the author explicitly promotes it to canon.

### 6.1 Real people and fictional 20XX actors

Real-world scholars, scientists, philosophers, writers, and theorists may retain their real
names when NoöPunk is attributing ideas or intellectual influence.

Political, corporate, military, media, and celebrity figures acting **inside fictional
20XX** should normally be fictionalized. Preserve the recognizable social role or inspiration
when useful, but do not automatically carry a living real person into the future-history
narrative.

Examples of acceptable real-name attribution include Federico Faggin, Donald Hoffman,
Dean Radin, Jacques Vallée, Diana Walsh Pasulka, Alexander Wendt, and Ray Kurzweil when
cited as intellectual influences.

Archived drafts containing real public figures remain archive material; agents must not
silently restore them as active canon.

### 7. Retrocyberpunk tone is not a license to add lore

Recognized influences include old-school Cyberpunk, Shadowrun, Philip K. Dick, Hawkwind, and 1970s space psychedelia.

Those remain tonal/comparative references. **Eclipse Phase is also an influence, not NoöPunk's parent rules engine.** It remains valuable for transhuman technology, morphs/embodiment, mesh, reputation, space and existential-risk concepts. Use directly adapted EP material only within the applicable licensing and attribution boundaries, and preserve provenance rather than treating EP2 mechanics as automatic defaults.

### 8. Minimal Godot foundation

When asked to create the initial Godot RPG base, build only generic infrastructure needed for later author-defined systems, such as:
- a valid Godot project
- minimal project structure
- a bootstrap/main scene
- generic navigation or test scene if necessary
- reusable data/resource architecture
- save/load interface skeleton if explicitly useful and still content-neutral
- tests or validation appropriate to the scaffold
- documentation of extension points

Do not implement speculative gameplay systems merely to demonstrate architecture.

### 9. RULEBOOK.md is intentionally incomplete

RULEBOOK.md is the source for tabletop-compatible game rules as they are specified.

Agents may improve its organization and add explicitly requested rules, but must preserve unresolved sections as unresolved.

Never fill a blank section using "standard RPG rules."

### 10. Prefer reversible architecture

At this stage:
- keep dependencies minimal;
- avoid premature frameworks;
- avoid deep inheritance trees;
- avoid hard-coded canon;
- keep content separate from engine plumbing;
- make changes easy to replace after later design decisions.

When uncertain, choose the smaller implementation.


### 11. One RPG, three runtimes, developed in sequence

> **Scope (§0, issue #306):** this section governs the **legacy** NoöPunk RPG. The NoöPunk ×
> LaclauGPT crossover game in `strategy_game/` is a separate, independently playable project with its
> own rulebook and its own rules track. "One RPG, three runtimes" remains true of the legacy RPG; it
> is not a claim that NoöPunk is a single game.

NoöPunk is one RPG rules/world model. It is developed as **one computer
RPG/simulation**, and the three headings below are notation/runtime choices within
that single game rather than three products to maintain
([`docs/archive/NOOPUNK_AS_ONE_GAME.md`](docs/archive/NOOPUNK_AS_ONE_GAME.md), #48):

- tabletop-style notation — how the rules are written and read
- Concordia — the generative-agent / Game Master runtime
- Godot — a possible *future* frontend, not a planned parallel runtime

These are implementations of the same game, not separate rule systems, but they are **not developed in parallel by default**. The tabletop version comes first and acts as the executable human specification. Godot and Concordia follow as staged conversions after the relevant tabletop systems are stable.

Concordia-specific agents must not invent alternate mechanics, lore, statistics, or canonical facts to make simulation easier. If a shared rule or world concept is undefined, leave it undefined or use clearly non-canonical fixtures.

Godot and Concordia may have different adapters and runtime plumbing, but canonical rules/data should remain shared or convertible wherever practical.

### 12. Concordia and Ollama constraints

When implementing the Concordia runtime:

- use Google DeepMind Concordia as the agent-based simulation/RPG framework;
- design for local Ollama-served LLMs for GM and NPC agents;
- allow an optional human-controlled player to participate alongside LLM agents;
- keep the LLM provider behind a replaceable adapter/configuration boundary;
- do not hard-code a particular Ollama model as canon unless the author specifies one;
- do not create NPC personalities, factions, plots, psionic abilities, skills, additional attributes, or world facts unless explicitly specified;
- use deterministic shared code for dice and numeric resolution when available; never ask the LLM to invent dice outcomes or canonical numeric mechanics;
- do not let prompts silently become canon;
- keep prompts/configuration separate from canonical RPG rules and world data;
- preserve the same tabletop ↔ Godot ↔ Concordia rule semantics wherever practical.

The first Concordia implementation should be infrastructure only: runnable simulation plumbing, agent/GM interfaces, Ollama connection boundaries, optional human input, and empty world/rule hooks. Do not advance into substantive simulation design without a separate author task.

### 13. Preserve the three design balances

NoöPunk's canonical design invariants are documented once in [`docs/archive/DESIGN_PRINCIPLES.md`](docs/archive/DESIGN_PRINCIPLES.md). Every contributing agent must preserve them:

1. Preserve the **Gamism / Narrativism / Simulationism balance**, with issue #51's current priority: **Narrativist experience + Simulationist world + Gamist friction**.
2. Use **CY_BORG** (Gamism), **Cyberpunk 2020** (Simulationism), and **The Sprawl** (Narrativism) as the canonical reference poles; use **The Veil** as a complementary Narrativist reference.
3. Preserve **rules/mechanics parity** between Tabletop, Godot and Concordia wherever possible, while developing them in the order **Tabletop → Godot/Concordia** rather than in parallel.
4. Allow scenarios and medium-specific presentation to diverge.
5. Preserve the **Cyberpunk / Noösphere balance**.
6. Treat **UFO Disclosure, Psionics and Panpsychism** as the defining Noösphere paradigm shifts.
7. Treat **Shadowrun** and **Eclipse Phase** as comparative/design influences, not mechanical templates.
8. Do not silently redesign these balances. If an implementation requires a departure, document the reason explicitly.
9. Treat NoöPunk as an **independent rules system inspired by multiple games**. No external RPG supplies the default chassis; issue #111's 1–10 STAT + 1–10 Skill + 1d10 core is the active baseline.

Practical consequences:

- Prefer noösphere content that stays science-fictional, philosophical and speculative; do not let it become generic fantasy magic.
- Do not collapse the game into a single creative agenda. Narrativism is the foreground experience, Simulationism supplies persistent causal grounding, and Gamism supplies pressure and consequential choice.
- A scenario, mission, map, or presentation difference between Tabletop, Godot and Concordia is expected and permitted. A **rules** difference is a defect: extract a shared specification rather than fork the rule.
- Where a shared specification already exists (for example `data/rules/core.json` over `src/rules/core.py`), consume it rather than re-declaring the same values in a second runtime.

These invariants are binding on every agent, but they are **not** enforced by an automated test: per the policy above, tests cover executable code only, and creative documents are reviewed editorially and by playtesting. There is deliberately no build gate on document agreement.


### 14. Tabletop-first porting gate

Before implementing or extending a substantive Godot or Concordia gameplay system, agents must check:

1. Is the mechanic or world concept explicitly defined in the tabletop rules/worldbook?
2. Is its terminology and procedure coherent enough to play without software?
3. Are important edge cases documented or consciously left unresolved?
4. If not, stop at the tabletop layer and improve that source first.
5. If yes, convert it as **tabletop rule → digital specification → Godot implementation → Concordia implementation**.

Platform-specific differences must be documented as adaptations. They must not silently become new canonical rules.

Scenarios, UI, pacing, maps, presentation, automation, and other medium-specific features may diverge where appropriate. Core rules, mechanics, terminology, and world canon should not.

### 15. Independent-system rule and Eclipse Phase provenance

**NoöPunk is an independent RPG system inspired by multiple games. Eclipse Phase is not the current mechanical chassis.**

When adding or revising mechanics:

1. begin from the current author direction in issue #111 and RULEBOOK.md;
2. preserve the canonical 1–10 STAT + 1–10 Skill + 1d10 core unless explicitly revised;
3. use Cyberpunk 2020/RED, Eclipse Phase, Fate, PbtA, OSR/Cities Without Number, Citizen Sleeper, The Expanse and other games as selective design references, not automatic rules;
4. keep unresolved systems unresolved rather than importing a familiar solution from another game;
5. record directly adapted material with appropriate source, license and modification provenance;
6. prefer the smallest NoöPunk-native procedure that serves the game's human and Concordia/LLM play.

Setting work should preserve current 20XX / Earth-intact anchors unless the author explicitly revises them.

### Tomi's drafts: two synchronised implementations (#814)

Tomi is the authorial source of truth. When a draft arrives, read
[`docs/design/TOMI_DRAFT_WORKFLOW.md`](docs/design/TOMI_DRAFT_WORKFLOW.md) first.

- **One section or scenario per task.** No speculative expansion into neighbouring rules.
- **Two outputs:** tabletop text *and* the Godot implementation, expressing the same rules. Platform
  differences are documented, not smuggled.
- **Never fill a gap in the draft with a plausible invention.** An undecided mechanic is a question for
  Tomi; record it and stop.
- **Every draft gets its own child issue**, linked back to #814. Template:
  `.github/ISSUE_TEMPLATE/tomi_draft_child.md`.
- **Never close #814**, including via `Fixes`/`Closes` keywords in a PR.

## Godot rule-module ownership clarification (#791)

`godot/core/` is the canonical owner of CWN/SWN game-rule implementations. `src/godot/` remains a compatibility tree only. Port unique capabilities and preserve consumers and tests before retiring duplicates. The two catalogue APIs differ (instance ID lookup vs static named catalogue lookup), so do not mechanically repoint either caller. See `docs/godot/CANONICAL_GODOT_TREE.md` and `docs/godot/UNIFIED_IMPLEMENTATION.md`.


## SUPERSEDED: issue #827 restart — do not follow (#848, 2026-10-30)

> The section below is **obsolete**. It named `noopunk/rulebook/RULEBOOK.md` and
> `noopunk/game/project.godot` as the canonical artifacts; **#848 reversed that**, and the CURRENT
> DIRECTIVE at the top of this file is authoritative. `noopunk/` is preserved history only.
>
> Kept so the record of the decision survives, not as instruction.

## ~~NEW AUTHORITATIVE RESTART: issue #827~~

For all **new NoöPunk RPG development**, the canonical artifacts are `noopunk/rulebook/RULEBOOK.md` and the standalone minimal Godot project `noopunk/game/project.godot`. These two paths supersede the earlier root-project-only and #814 rules **for the restart**, while legacy files elsewhere remain preserved reference material. Do not extend older Godot or rulebook code for new tasks, and do not spawn other alternatives. Tomi defines one small feature at a time; update both of these SAME canonical artifacts together and verify their parity. Do not automatically import legacy CWN/SWN rules, seven attributes, lore, or frameworks. First milestone: blank rulebook and top-down player movement only. Keep meta-issue #827 open; close only implementation child issues. See `noopunk/README.md`.

## FOUNDATIONAL LOCK: CWN is the rules engine (#897, 2026-10-31)

**Permanent, and it outranks earlier ruleset directions.** CWN governs every procedure it covers, as
written. SWN/WWN fill gaps CWN does not cover, whole-procedure, one row each. NoöPunk material is a
**mod, never an edit**: it reads CWN state and adds narrative state, and may not change a CWN target
number, die, band or progression cost. Reskin is free; new mechanics are a documented mod with a test.

Canonical record and the core-versus-mod matrix: [`docs/rules/RULES_BASIS_LOCK.md`](docs/rules/RULES_BASIS_LOCK.md).
Baseline paths remain root `project.godot`, `scenes/main.tscn`, `godot/core/`, `data/rules/`.

No further core-rule replacement by default. Replacing CWN requires a separately approved foundational
decision; brainstorming a mechanic does not authorise it. The seven-attribute UNSA sheet (#835) is a
**mod**, not the baseline.


## MUD is the main game (#950)

**Effective immediately: the NoöPunk MUD (Python/Evennia) under `mud/` is the primary playable
implementation and the default target for all coding agents.** The Godot project (`project.godot`, `godot/`,
`scenes/`) is a **secondary/legacy experimental graphical implementation**, maintained only for specifically
scoped work. Do not continue parallel feature development in Godot by default.

This supersedes the equal-priority direction of #946 and the Godot-first implementation order of #897. It does
**not** supersede the canonical CWN rules lock, the setting, the scenario work, or the NoöPunk modules — those
remain shared input that both implementations read.

- New game code goes under `mud/`. Godot changes need a scoped issue that says why.
- Shared input (canon, scenario data, CWN as specifications) is read, never forked.
- No cross-imports: `mud/` must not reference `res://`, `.gd` or `.tscn`; Godot code must not import `mud.*`.
  `tests/test_mud_godot_boundary.py` enforces both directions and asserts this primacy section exists.
- Phase 1 target: a complete offline single-player UNSA investigation in the text interface with **no**
  multiplayer, **no** LLM and **no** external API. Deterministic scripted GM, headless-testable. Any AI
  enhancement needs a no-AI fallback that still finishes the campaign.

## Before you build: check for it

This repository is worked on by several agents in parallel. The most expensive failure so far is not a bug — it is
two of us building the same thing in different files and both shipping.

**Before writing a new module, document or test, search for the thing:**

```bash
git ls-files | grep -i <topic>          # does a file already exist?
grep -rn "<the function you are about to write>" --include=*.py --include=*.gd .
gh issue list --search "<topic>" --state all
gh pr list --search "<topic>" --state all
```

**Then choose exactly one of four actions, and say which in your commit message:**

1. **Extend** the existing file — the default.
2. **Supersede** it: delete the old one, or reduce it to a pointer, and say where the canonical copy lives.
3. **Contrast**: keep both only if they are genuinely different subsystems, and write why in
   `docs/DUPLICATION_AUDIT.md`.
4. **Stop**: someone else owns it. Comment on the issue and pick something else.

**Never** add a parallel implementation "so as not to disturb the existing one". That is how `cwn_core` and
`console.py` happened.

**Files that must stay singular:**

- `data/rules/cwn_traceability.json` → `data/rules/cwn_compliance_matrix.json` →
  `docs/rules/CWN_COVERAGE_1068.md` — the CWN coverage truth, generated by
  `tools/cwn_parity_audit.py`; validation only in `tools/check_cwn_compliance.py`
- `docs/rules/CWN_IMMUTABLE_CORE_1068.md` — the CWN lock policy
- `docs/architecture/ADR_1054_ENGINE_AGNOSTIC_CORE.md` — the engine decision
- `src/console/` — the playable front end
- `mud/nopunk_mud/campaign/engine.py` — the campaign engine (`solo_campaign.py` is deprecated)
- `data/rules/awn_stress.json` — the AWN Stress contract, read by both Godot and Python

`tests/test_no_duplicate_implementations.py` fails when a second implementation of a singular thing appears. If it
fails, do not register the new path — decide which one is canonical.
