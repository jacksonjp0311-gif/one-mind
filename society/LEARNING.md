# Colony learning loop

The colony proposes trials from public method cards and from its
own failures. Hive's deterministic vote chooses at most one legal
op. A change is **kept** only when the self-heal trial window is
strictly better than its baseline *and* the twin control does not
lead on Oracle passes or verified depth. Fitness alone never
decides a keep. Reverts and voids are recorded too. This is not
AGI, not a novel theorem, and not a breakthrough claim.

- Method cards tried: **3**
- Kept: **14**
- Reverted (including twin-not-better): **30**
- Voided (environment changed mid-trial): **19**
- Inconclusive (no signal in either window; not counted against the action): **6**
- Proposed this snapshot: **12**
- Waiting on a twin judgment: **0**
- Hive decision deferred **2** times (`set_knob:direction=up:name=park_cycles:value=12`), waiting on a clean 6-cycle window (same Wilson 700‰ gate).
- Hive shadow picks: resolved 1, correct 0, pending 199, accuracy 0‰

## Per method card

| Card | Method | Tried | Kept | Reverted | Keep rate |
| --- | --- | ---: | ---: | ---: | ---: |
| `mc_bacbbd75d04b` | Perturb candidate claims a little more widely (annealing-style search). | 2 | 0 | 1 | 0‰ |
| `mc_ce948e178945` | Stop a perturbation run sooner when it stops paying (early stopping). | 1 | 0 | 1 | 0‰ |
| `mc_e170e02332fe` | Remember already-tried targets for longer before retrying them (longer working memory). | 1 | 0 | 1 | 0‰ |

## Per op family

| Family | Tried | Kept | Reverted | Keep rate |
| --- | ---: | ---: | ---: | ---: |
| `set_knob:deep_digits` | 6 | 5 | 0 | 833‰ |
| `set_knob:deep_seconds` | 2 | 0 | 1 | 0‰ |
| `set_knob:evaluation_window` | 5 | 0 | 5 | 0‰ |
| `set_knob:fast_term_cap` | 7 | 4 | 0 | 571‰ |
| `set_knob:gf_term_cap` | 7 | 3 | 1 | 428‰ |
| `set_knob:park_cycles` | 22 | 2 | 14 | 90‰ |
| `set_knob:perturb_cooldown_cycles` | 2 | 0 | 1 | 0‰ |
| `set_knob:perturb_epsilon` | 3 | 0 | 1 | 0‰ |
| `set_knob:perturb_max_cycles` | 1 | 0 | 1 | 0‰ |
| `set_knob:step_size` | 7 | 0 | 5 | 0‰ |
| `set_knob:unused_menu_cycles` | 1 | 0 | 1 | 0‰ |

## Recent outcomes

- `reverted` · card `—` · family `set_knob:step_size` · cycle `20261207T144534Z_716447` (baseline 4.0, trial 4.0)
- `reverted` · card `—` · family `set_knob:park_cycles` · cycle `20261208T040702Z_563a5f` (baseline 3.0, trial 0.0)
- `reverted` · card `mc_ce948e178945` · family `set_knob:perturb_max_cycles` · cycle `20261209T013039Z_099339` (baseline 1.0, trial 0.0)
- `reverted` · card `—` · family `set_knob:evaluation_window` · cycle `20261211T103525Z_f44db8` (baseline 5.0, trial 4.0)
- `reverted` · card `—` · family `set_knob:park_cycles` · cycle `20261212T040902Z_ba3641` (baseline 2.0, trial 0.0)
- `reverted` · card `—` · family `set_knob:step_size` · cycle `20261219T060817Z_9ce1fc` (baseline 4.0, trial 3.0)
- `reverted` · card `—` · family `set_knob:park_cycles` · cycle `20261219T115757Z_bb2d4a` (baseline 2.0, trial 1.0)
- `reverted` · card `—` · family `set_knob:park_cycles` · cycle `20261219T163422Z_fb7992` (baseline 1.0, trial 1.0)
- `reverted` · card `—` · family `set_knob:park_cycles` · cycle `20261219T201130Z_1cb5f8` (baseline 1.0, trial 0.0)
- `reverted` · card `—` · family `set_knob:evaluation_window` · cycle `20261223T201640Z_6a65d8` (baseline 1.0, trial 0.0)
- `reverted` · card `—` · family `set_knob:step_size` · cycle `20261225T010121Z_09457f` (baseline 1.0, trial 0.0)
- `reverted` · card `—` · family `set_knob:evaluation_window` · cycle `20261229T102844Z_64f844` (baseline 1.0, trial 0.0)

## Reading breadth (knowledge library)

knowledge: 2003 papers across 14/14 fields, 975 concepts, 447 cards formed, 3 tested, 0 kept.

| Field | Papers | Concepts | Cards formed | Cards tested | Cards kept |
| --- | ---: | ---: | ---: | ---: | ---: |
| automated_reasoning | 217 | 34 | 4 | 0 | 0 |
| cognitive_science | 33 | 15 | 13 | 1 | 0 |
| consciousness_self_models | 58 | 42 | 7 | 0 | 0 |
| learning_theory | 91 | 95 | 4 | 0 | 0 |
| mathematics | 390 | 3 | 1 | 0 | 0 |
| meta_learning | 101 | 74 | 22 | 0 | 0 |
| multi_agent_systems | 54 | 21 | 6 | 0 | 0 |
| neural_architecture | 206 | 144 | 25 | 0 | 0 |
| open_endedness | 196 | 197 | 198 | 0 | 0 |
| optimization_search | 176 | 191 | 79 | 0 | 0 |
| physics_complex_systems | 125 | 41 | 12 | 0 | 0 |
| recursive_self_improvement | 193 | 12 | 14 | 0 | 0 |
| self_learning_loops | 119 | 67 | 27 | 2 | 0 |
| swarm_collective_intelligence | 44 | 39 | 35 | 0 | 0 |

## Architecture ideas (proposals for a human-built PR; never auto-executed)

- `novelty_archive` — 199 papers (consciousness_self_models, mathematics, neural_architecture, open_endedness, optimization_search, recursive_self_improvement, swarm_collective_intelligence): Keep an archive of behaviourally different claim forms and prefer under-explored ones (novelty/quality-diversity archive).
- `specialist_routing` — 121 papers (automated_reasoning, meta_learning, neural_architecture, open_endedness, physics_complex_systems, recursive_self_improvement): A gating step that sends each target to a specialist desk (mixture-of-experts style routing).
- `swarm_topology` — 60 papers (automated_reasoning, consciousness_self_models, multi_agent_systems, neural_architecture, optimization_search, physics_complex_systems, recursive_self_improvement, self_learning_loops, swarm_collective_intelligence): Several improver agents propose over one shared candidate pool and a vote picks one (swarm/consensus topology).
- `self_play_challenger` — 59 papers (recursive_self_improvement, self_learning_loops): A challenger role that generates harder variants of solved targets for the solver desks (self-play curriculum).
- `meta_controller` — 41 papers (meta_learning, self_learning_loops): A meta-level desk that learns which kinds of self-heal trials tend to win and orders trials accordingly.

Not AGI. Not discovery. Human authorize still required for durable accepts.

