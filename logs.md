# Development log

Times use `America/New_York`. This journal is evidence-based: it records Git
history, saved filesystem state, validation output, and explicit project
conversation. It cannot reconstruct unsaved editor buffers, every keystroke,
or commands for which no transcript remains.

## 2026-08-11 (EDT)

### 23:06 — Initial project scaffold committed

- Created commit `6a1541b` (`Initial commit: project scaffold for neural
  network QEC decoders`).
- Added the Python 3.12 package metadata, external virtual-environment setup,
  NumPy dependency, lockfile, and source layout.
- Added the `qec` command, which samples placeholder syndrome bitstrings and
  reports their Hamming weight through `syndrome_weight`.
- Added two unit tests for empty and triggered syndromes.
- Added the initial README and ignore rules for environments, caches, builds,
  datasets, and model artifacts.
- No preserved validation output is available for this date, so this log does
  not claim that tests or lint ran before the commit.

## 2026-08-13 (EDT)

### 11:10 — Local scratch file saved

- Saved `test_1.py` containing a single `hello world` print. It was never added
  to Git and is classified as a local scratch experiment.

### 11:15 — Neovim workflow documentation committed

- Created commit `a702470` (`Add Neovim cheat sheet; fix .venv gitignore
  rule`).
- Added `CHEATSHEET.md` with the project's Neovim modes, file-tree operations,
  LSP navigation, test/lint commands, tmux runner keys, dependency workflow,
  and Git basics.
- Changed `.gitignore` from a directory-only `.venv/` rule to `.venv`, so the
  symlink to `~/.venvs/neural-network-qec` also stays untracked.
- The commit records Claude Opus 5 as a co-author.
- No preserved validation output is available for this date.

## 2026-08-14 (EDT)

### 15:59–17:04 — Stim visualization work saved

- Updated `uv.lock` with Stim 1.16.0 and its NumPy dependency at 15:59.
- Saved `viz.py` at 16:36. It creates a rotated memory-Z surface-code circuit
  and prints either `timeline-text` or `detslice-text`, with tick, distance,
  round, and noise controls.
- Updated `pyproject.toml` at 16:51 to declare `stim>=1.16.0` directly. A local
  basedpyright path for the private `vizshow` helper was also present in the
  saved diff; it was later removed from the publication snapshot because it
  was machine-specific.
- Saved `diagrams.py` at 17:04. It renders five SVG diagram types and one ASCII
  timeline for a distance-3, three-round circuit with 0.005 depolarizing noise.
- Six generated outputs appeared under `diagrams/` at 17:04: five SVG files
  and `timeline.txt` (645,294 bytes total). Their names and timestamps match
  the generator's outputs; no command transcript survives to prove the exact
  invocation.

## 2026-08-18 (EDT)

### 14:05 — Browser visualization scratch experiment present

- The current saved `test.py` constructs a distance-3, three-round Stim circuit,
  samples 1,000 detector shots, and calls the private `vizshow` browser helper.
- Its current filesystem timestamp is 14:05 on August 18. An earlier version
  may have existed, but the available repository evidence does not support the
  previous journal claim that this exact file was saved on August 14 at 21:59.
- The file is an unguarded experiment outside pytest's configured `tests/`
  directory. It remains ignored and is not part of the publication snapshot.

### 12:08–12:14 — Local file-move workflow discussed with Claude

- Connected the Claude session to the local `neural-network` repository and
  asked how to move Python files locally.
- Reviewed `mv <file> <folder>/`, `git mv` for tracked files, trailing-slash
  safety, import-path changes, paths based on `__file__`, stale bytecode, and
  pytest's `tests/`/`test_*.py` collection rules.
- Confirmed in the transcript that `viz.py`, `diagrams.py`, `test.py`, and
  `test_1.py` were untracked. No file move was shown in the transcript.

### 12:18–12:29 — Repository and publication review

- Located the project from the tmux window named `neural-network`: its left
  pane was running Neovim at
  `/mnt/c/Users/chopp/OneDrive/Documents/GitHub/neural-network`.
- Verified branch `main` at `a702470`, with no staged changes, upstream, or Git
  remote.
- Reviewed both existing commits, every saved diff, all untracked source and
  generated files, the README, package configuration, source, tests, and the
  relevant Claude transcript.
- Confirmed the authenticated GitHub account as `choppakatlakoushik001` with
  `gh-axi`. None of the nine accessible repositories matched this project, so
  a destination repository name and visibility still require an explicit
  choice before any remote can be configured.

### 12:29–12:43 — Publication-quality local snapshot prepared

- Chose `diagrams.py` and `viz.py` as reusable source. Kept all generated
  `diagrams/` files plus `test.py` and `test_1.py` local.
- Added narrow ignore rules for those generated and scratch paths; no local
  file was deleted.
- Removed the machine-specific basedpyright `extraPaths` setting used only by
  the private scratch helper.
- Added literal types for Stim diagram kinds, resolving two basedpyright type
  errors.
- Formatted `viz.py` and made `diagrams.py` handle a missing optional `vizopen`
  command by printing the output path instead of raising `FileNotFoundError`.
- Updated the README with verified Stim usage, visualization options, generated
  output behavior, project layout, and accurate offline-install limits.
- Created this development log with the history and evidence available today.

### Validation and failures handled

- Initial `uv` checks inside the review sandbox could not create lock files in
  `~/.cache/uv`; the same checks were rerun with the project's normal local
  environment.
- `uv lock --check` — passed; resolved 9 packages.
- `uv run ruff check --no-cache src tests diagrams.py viz.py` — passed.
- `uv run ruff format --check --no-cache src tests diagrams.py viz.py` —
  passed; all 6 Python files were formatted.
- `uv run basedpyright` — passed with 0 errors, warnings, or notes.
- `uv run pytest -q` — passed, 2 tests.
- `uv run qec --shots 2` — passed; printed weights 0 and 1.
- `uv run python viz.py detslice 3 -r 1` — passed and rendered a text detector
  slice.
- Importing `diagrams` and rendering its in-memory `timeline-svg` — passed;
  produced an 84,069-character SVG string without writing or opening files.
- The visualization helpers do not yet have dedicated automated tests; their
  coverage in this review is limited to type, lint, formatting, and smoke
  checks.

### 16:03–16:22 — Decoder overwrite and silent SVG result diagnosed

- The saved `decoder.py` was overwritten with a Stim memory-Z circuit
  experiment. This removed `syndrome_weight`, while `cli.py` and the committed
  tests still imported it.
- Claude identified the resulting pytest collection failure and explained that
  placing scratch work in an imported package module had broken the existing
  API contract.
- The circuit was constructed at import time and
  `circuit.diagram("timeline-svg")` returned an SVG helper that was neither
  stored, printed, nor written. The process therefore exited successfully but
  displayed nothing.
- At 16:21 the user explicitly asked why exit status 0 did not display a
  diagram. The discussion distinguished successful execution from presenting
  a returned value and noted that terminals do not render raw SVG.
- No transcript records a final restore-versus-redesign choice on this date.

### Unresolved publication item

- The local repository still has no remote or upstream, and GitHub has no
  matching existing repository. Nothing has been staged, committed, or pushed.
  Repository name, visibility, and explicit authorization to create/configure
  that destination are required before a push preview can be finalized.

## 2026-08-19 (EDT)

### 16:25 — Test-file visualization experiment saved

- `tests/test_decoder.py` was saved with a memory-X Stim circuit, a private
  `vizshow` import, and a text-diagram print attempt.
- The file had an unexpected leading indent, no test functions or assertions,
  and no longer exercised the decoder API.
- The exact command or editor sequence that removed the previously reviewed
  root `viz.py` and `diagrams.py` files is not recorded. They were absent when
  the publication review began, while their generated local output remained.

### Afternoon — Fresh publication review and destination setup

- A bare `push` triggered a new guarded review; it did not authorize staging,
  committing, or pushing.
- The expected tmux window name was no longer present. Two panes resolved to
  the same repository, and the user explicitly confirmed tmux `kunchen:5`,
  left pane `%7`, as the intended Neovim target.
- Verified `main` at `a702470` with no staged changes, upstream, or remote.
- Initial checks found `uv lock --check` passing, while pytest failed on the
  test-file `IndentationError`, `qec --shots 2` failed because
  `syndrome_weight` was missing, and `git diff --check` reported the malformed
  Python-file endings. Ruff and basedpyright were unavailable in the first
  read-only sandbox attempt because uv could not write its cache lock.
- The user authorized a public GitHub destination. At 17:31, `gh-axi` created
  the project's GitHub repository; GitHub reported an empty public
  repository with default-branch metadata `main`.
- Added the exact HTTPS repository URL as local remote `origin`. No remote
  branch or upstream was created, and nothing was pushed.

### Minimal repair authorized

- The user chose the recommended narrow repair rather than publishing the
  broken hybrid state.
- Restored the `syndrome_weight` API required by `cli.py` and existing users.
- Replaced the discarded import-time rendering expression with
  `surface_code_timeline_svg()`, which returns the generated SVG string to its
  caller without opening a browser or writing files.
- Repaired `tests/test_decoder.py`: restored both syndrome tests, removed the
  undeclared private helper, and added an assertion that the Stim helper
  returns SVG markup.
- Updated the README to document only the implemented API and removed commands
  for the now-absent root visualization scripts.

### 20:34–20:36 — Repaired snapshot validated

- `uv lock --check` — passed; resolved 9 packages.
- `uv run ruff check --no-cache src tests` — passed.
- `uv run ruff format --check --no-cache src tests` — passed; all 4 Python
  files were formatted.
- `uv run basedpyright` — passed with 0 errors, warnings, or notes.
- `uv run pytest -q` — passed, 3 tests.
- `uv run qec --shots 2` — passed; printed weights 0 and 1.
- Directly called `surface_code_timeline_svg()` and checked both SVG tags —
  passed; the returned string was 44,027 characters.
- `git diff --check` — passed.
- Credential-pattern scans of the intended files and both existing commits —
  passed with no matches; no intended file exceeded 1 MiB.
- Refreshed `origin/main` with `git ls-remote`; the authorized public
  destination remained empty and no remote branch existed.
- Nothing was staged, committed, or pushed during preparation.

### 21:48 — Test coverage removed after validation

- `tests/test_decoder.py` was saved as a one-byte blank file, removing the three
  tests that had passed earlier that evening.
- No commit captured the repaired source or its validation state. The 20:34–
  20:36 results above describe a transient worktree snapshot; they do not apply
  to the later August 19 files or to the current branch.

## 2026-08-20 (EDT)

### 00:18–00:44 — Research sequence and noise methodology discussed

- The project conversation recorded a proposed progression from Stim circuit
  construction and detector samples to an MWPM baseline, threshold sweep,
  dataset split, hand-written MLP, and head-to-head logical-error-rate
  comparison. This was planning context, not implemented repository behavior.
- The discussion distinguished the separate Stim noise controls rather than
  treating a physical error rate as one undocumented scalar. It called out
  `after_clifford_depolarization`,
  `before_round_data_depolarization`,
  `before_measure_flip_probability`, and
  `after_reset_flip_probability` as experiment-defining choices that must be
  logged explicitly.
- The session adopted a project-specific hand-coding workflow: the user writes
  the implementation, while Claude explains APIs and reviews saved code,
  algorithms, rigor, and coding habits.

### 14:43–15:58 — Broken package state and browser visualization reviewed

- A fresh code scan found that the previously repaired decoder API and tests
  were no longer present on disk, while `cli.py` still expected
  `syndrome_weight`. The journal's earlier validation was therefore stale.
- Later in the same session, `decoder.py` had again become an import-time Stim
  experiment with browser-display calls. The private `vizshow` helper was found
  at a machine-local path and was not a declared package dependency.
- The generated SVG and 3-D HTML outputs were inspected. The SVG was
  well-formed; the 3-D file depended on browser-loaded JavaScript modules.
- Browser automation could not attach to the user's Windows Brave session, so
  no claim was made about the visible tab. Windows file-association evidence
  showed that SVG and HTML files opened through Microsoft Edge instead of the
  Brave window being watched.
- None of this browser-specific experiment remains in the current tracked
  source. The related root `test.py` and generated `diagrams/` outputs remain
  local and ignored.

## 2026-08-23 (EDT)

### 17:28–17:46 — Repository state and Stim tick behavior reviewed

- Git still showed `a702470` as the latest commit. The uncommitted decoder
  experiment had changed again, using a distance-2, two-round circuit, and the
  previous repaired snapshot was no longer recoverable from a commit.
- On that saved circuit, `num_ticks` was 14 and `num_qubits` was 13.
- `c.diagram("timeline-text", tick=5)` was verified to raise a `ValueError`
  because timeline diagrams do not accept the `tick` selector.
- `timeslice-svg` and `detslice-*` were identified as the diagram families that
  accept tick selections. A `timeslice-svg` call for `range(3, 6)` returned a
  4,683-character SVG during the conversation; no generated file from that
  check was added to Git.

### 21:02–23:52 — Package imports and circuit class iterated

- Intermediate saved states renamed the original decoder work toward
  `main.py`, renamed the old CLI to `shots.py`, and introduced a temporary
  `imports.py` using star imports.
- Direct script execution found the bare `imports` module only because the
  script directory was placed on `sys.path`; importing the same file as a
  package raised `ModuleNotFoundError`. The temporary shared-import module was
  subsequently removed in favor of an explicit package import.
- Moving executable Stim statements into a class body did not remove import-time
  side effects. The implementation then moved circuit construction into
  `__init__` and renamed the module to `circuit.py`.
- Review cycles identified a constructor assignment embedded inside the Stim
  call, a forbidden value return from `__init__`, a mistaken `==` comparison,
  values built and discarded as locals instead of stored on `self`, and calls
  to Stim sampler methods on the wrapper object rather than its circuit.
- By the end of the date, the implementation stored the four constructor
  parameters and the generated Stim circuit on the instance, but further
  sampling fixes were still in progress.

## 2026-08-24 (EDT)

### 00:09–00:38 — Detector-sampling implementation reached a runnable state

- Removed trailing commas that had silently stored the four configuration
  values as one-element tuples. The current instance now retains integer
  `rounds` and `distance` values and floating-point noise probabilities.
- Added `sample_detectors(shots)`, which compiles a detector sampler from the
  stored circuit and returns the sampled detector-event array.
- Renamed the class from `circuit_diagram` to `circuit_info`, reflecting that it
  stores circuit configuration and samples rather than rendering diagrams.
- Several `shots.py` iterations called `compile_sampler`, referenced a removed
  `sampler` local, or invoked `sample_detectors` without an instance. The final
  saved call is `c.sample_detectors(5)`.
- The paired Claude review verified `c.sample_detectors(3).shape == (3, 24)`
  before the final script correction. The later guarded publication review
  independently verified the current module and API, as recorded below.

### 00:39–00:56 — Guarded publication review and documentation synchronization

- Rediscovered the only accessible neural-network-associated editor surface and
  resolved its Git root to this local checkout. Verified branch `main` at
  `a702470`, with no upstream.
- At 00:46, while the review was reading the repository, the index changed to
  stage deletion of `CHEATSHEET.md` and `tests/test_decoder.py`.
- The same index retained pure renames from `decoder.py` to `circuit.py` and
  from `cli.py` to `shots.py`; the substantive destination-file edits remained
  unstaged. The reviewer did not create, replace, stage, or unstage any of those
  changes.
- The first review fingerprint was invalidated and the complete saved local
  state was reviewed again after it stabilized.
- Reviewed the full two-commit history, the staged and unstaged patches, package
  configuration, current source, deleted tests and cheat sheet, ignored local
  files, generated outputs, and the paired Claude conversation. Local files and
  executable behavior were treated as authoritative; conversation was used only
  for intent and chronology.
- Rewrote `README.md` to describe the current detector-sampling API and module
  command, the exact fixed configuration in `shots.py`, the tracked layout,
  ignored local artifacts, and the current absence of a working `qec` entry
  point, tests, Ruff compliance, decoder, neural network, and benchmark.
- Updated this journal through August 24 and qualified the earlier validation
  claims that later saved edits had invalidated.

### Validation of the current saved implementation

- `uv lock --check` — passed; resolved 9 packages.
- Initial `uv run` checks could not create temporary lock files in the sandboxed
  `~/.cache/uv`. The same repository-derived checks were rerun directly with
  the configured project environment and installed tools.
- `ruff check --no-cache src` — failed with `I001` for import formatting and
  `E501` for the 124-character constructor line.
- `ruff format --check --no-cache src` — failed; `circuit.py` and `shots.py`
  would be reformatted.
- `basedpyright` — passed with 0 errors, warnings, or notes.
- `.venv/bin/pytest -q -p no:cacheprovider` — failed with exit code 5 because
  no tests were found; pytest also warned that the configured `tests` path had
  no files.
- `.venv/bin/python -m neural_network_qec.shots` — passed and printed five
  randomly sampled detector rows.
- A direct API smoke constructed `circuit_info(3, 3, 0.04, 0.01)` and sampled
  two shots — passed with shape `(2, 24)`, Boolean dtype, rounds 3, and distance
  3.
- `.venv/bin/qec --shots 2` — failed because the console entry still imports
  the removed `neural_network_qec.cli` module.
- `git diff --check` and `git diff --cached --check` — passed.
- The ignored `diagrams/` directory contains six generated files totaling
  645,294 bytes. `test.py`, `test_1.py`, `.venv`, bytecode, and tool caches also
  remain local and excluded.
- No source, test, entry-point, staging, commit, or push repair was performed by
  the guarded publication review.

## 2026-08-25 (EDT)

### Portable Stim diagram output

- Added `src/neural_network_qec/viz.py`, a standard-library helper that writes
  Stim diagram source to timestamped SVG or HTML files and uses platform-aware,
  best-effort browser opening.
- Added `circuit_info.circuit_diagram(kind, name)` as the package-level path to
  the viewer. `QEC_VIZ_NO_OPEN` disables launching, while `QEC_VIZ_DIR` selects
  the output directory; generated diagrams remain local artifacts.

## 2026-08-30 (EDT)

### Packaging regression coverage

- Removed the stale `qec = "neural_network_qec.cli:main"` entry point because
  the referenced module no longer exists.
- Added `tests/test_packaging.py` to import the installed package and load every
  declared console entry point, preventing another install-time command from
  silently targeting a missing module.

## 2026-09-01 (EDT)

### Circuit sampling and error-model API expanded

- Expanded `circuit_info` from two to four explicit Stim noise probabilities by
  adding the after-Clifford depolarization and after-reset flip controls.
- Changed `sample_detectors` to return detector events and logical observables
  separately, and added a decomposed detector error model for matching.

## 2026-09-04 (EDT)

### PyMatching baseline and distance sweep

- Declared and locked PyMatching 2.4.0, including its transitive dependencies.
- Extended `shots.py` into an MWPM baseline experiment. The saved script uses
  `p = 0.005` for all four noise controls, sweeps distance and rounds together
  through 3, 5, and 7, samples 1,000,000 shots per point, decodes the detector
  batches, and reports observable mismatches and logical error rate.
- One interactive unseeded run shown in the project terminal reported logical
  error rates of `0.017294`, `0.013957`, and `0.009865` for distances 3, 5, and
  7 respectively. These are exploratory results, not reproducible benchmarks;
  the sampler has no seed or uncertainty calculation.
- The one-probability sweep shows how logical error rate changes with distance
  at that point, but it does not determine a threshold. A probability sweep and
  uncertainty-aware analysis remain future work.

### Guarded validation of the saved snapshot

- `uv lock --check` — passed; resolved 21 packages.
- `uv run pytest -q` — passed; 2 packaging tests.
- A ten-shot distance-3 API smoke — passed. Detector, observable, and decoded
  prediction shapes were `(10, 24)`, `(10, 1)`, and `(10, 1)`; a timeline SVG
  was written with browser opening disabled.
- `uv run ruff check --no-cache src tests` — failed with two import-order and
  three line-length findings.
- `uv run ruff format --check --no-cache src tests` — failed; `circuit.py`,
  `shots.py`, and `viz.py` would be reformatted.
- `uv run basedpyright` — failed because `circuit_diagram` accepts an arbitrary
  `str` while Stim's `diagram` type annotation accepts a fixed literal set.
- `git diff --check` — failed on trailing whitespace and extra blank lines in
  `circuit.py` and `shots.py`.
- The full three-million-shot module run was not repeated during publication
  review because it is an unseeded, comparatively large experiment. The
  interactive result above is recorded separately from validation.
- The `no-mistakes` pipeline was unavailable because this repository has not
  been initialized for it; no initialization was performed during review.
- No files were staged, committed, or pushed during this preparation.

## 2026-09-07 (EDT)

### Guarded publication preparation

- Rediscovered the active Neovim checkout and adjacent Claude project
  conversation, then reviewed the complete Python source, tests, documentation,
  dependency changes, working-tree diff, and relevant Git history.
- The saved implementation and the visible conversation agree on the current
  direction: the project now has a PyMatching MWPM baseline over Stim detector
  samples, while a neural-network decoder and a probability threshold sweep
  remain future work.
- Applied only mechanical repository-quality corrections: organized imports and
  formatted `circuit.py`, `shots.py`, and `viz.py`, then narrowed the diagram
  argument to Stim's supported literal kinds. Experiment parameters, sampling,
  decoding, and printed results were not changed.
- Updated the README to describe the implemented MWPM experiment, diagram
  helper, packaging test, dependencies, resource demands, and current
  limitations. Removed the stale lint/type-check limitation after the mechanical
  corrections passed validation.

### Validation of the prepared snapshot

- `uv lock --check` — passed with a task-specific cache; resolved 21 packages.
- `ruff check --no-cache src tests` — passed.
- `ruff format --check --no-cache src tests` — passed; all 5 Python files are
  formatted.
- `basedpyright` — passed with 0 errors, warnings, or notes.
- `pytest -q -p no:cacheprovider` — passed, 2 tests.
- A ten-shot distance-3 API smoke — passed. Detector, observable, and decoded
  prediction shapes were `(10, 24)`, `(10, 1)`, and `(10, 1)`; a timeline SVG
  was written under `/tmp` with browser opening disabled.
- `git diff --check` — passed.
- Credential-pattern and large-file scans of the eight intended files — passed;
  no suspected secret pattern was found and no intended file exceeds 1 MiB.
- The full three-million-shot module run was not repeated because it is
  stochastic and comparatively memory-intensive. The earlier interactive
  exploratory results remain recorded separately and are not treated as this
  review's validation.
- The local `main` branch still has no configured upstream. The existing remote
  is the project's public repository on GitHub;
  its `main` branch matched local `HEAD` before publication.
- No files were staged, committed, or pushed during preparation.

## 2026-09-08 (EDT)

### Per-round normalization and suppression ratios

- Extended `shots.py` to divide each distance's logical error rate per shot by
  the number of syndrome rounds, collect the normalized per-round rates, and
  print the adjacent ratios for distances 3 to 5 and 5 to 7 as suppression
  factors.
- This remains a descriptive calculation at the single saved probability
  `p = 0.005`; it does not determine a threshold or add uncertainty estimates.
- The adjacent Claude conversation frames a reusable measurement function as
  the next design step. Whether rounds remain tied to distance, results return
  as a bare rate or a self-describing record, and sampling stays fixed or
  becomes adaptive are unresolved decisions and are not implemented here.

### Publication validation

- `uv lock --check --offline` — passed; resolved 21 packages.
- `ruff check --no-cache src tests` — passed.
- `ruff format --check --no-cache src tests` — passed; all 5 Python files are
  formatted.
- `basedpyright` — passed with 0 errors, warnings, or notes.
- `pytest -q -p no:cacheprovider` — passed, 2 tests.
- A ten-shot distance-3 API smoke — passed. Detector, observable, and decoded
  prediction shapes were `(10, 24)`, `(10, 1)`, and `(10, 1)`.
- Credential-pattern and large-file scans of the eight intended files — passed;
  no suspected secret assignment or private-key marker was found, and no
  intended file exceeds 1 MiB.
- The full three-million-shot module run was skipped because it is stochastic
  and comparatively memory-intensive.
- The `no-mistakes` pipeline remains unavailable because this repository has
  not been initialized for it; no initialization was performed during review.

## 2026-09-30 (EDT)

### Threshold and Sinter sweeps

- Renamed the direct experiment from `shots.py` to `normal_sweep.py` and
  expanded it from one physical error rate to nine logarithmically spaced
  points across distances 3, 5, and 7.
- Adopted an asymmetric Stim noise model: data and Clifford depolarization use
  `p`, while measurement and reset flips use `10p`. Each direct-sweep point
  samples 1,000,000 shots and converts the per-shot logical error rate to an
  equivalent per-round rate.
- Added pandas collection and a Matplotlib threshold plot. Adjacent distance
  curves are interpolated in log space, and their crossings are combined with
  a geometric mean for the displayed estimate.
- Added `sinter_sweep.py`, which creates 81 resumable PyMatching tasks spanning
  three distances, nine probabilities, and round counts `d`, `2d`, and `3d`.
  It stops each task at 1,000,000 shots or 1,000 errors and writes local results
  under the ignored `data/` directory.
- Declared and locked Matplotlib, pandas, and Sinter. The paired Claude review
  identified two follow-ups that remain unresolved: anchor the Sinter result
  path to the repository and derive the noise label and filename from one
  source of truth.

### Publication preparation

- Organized imports, formatted the three edited experiment/plot modules,
  removed unused Sinter imports and an unused result assignment, and kept the
  experiment parameters and algorithms unchanged.
- Updated the README with the implemented direct and adaptive workflows,
  dependencies, resource costs, output behavior, and current limitations.

### Validation of the prepared snapshot

- `uv lock --check` — passed; resolved 24 packages.
- `ruff check --no-cache src tests` and `ruff format --check --no-cache src
  tests` — passed; all 6 Python files are formatted.
- `basedpyright` — passed with 0 errors, warnings, or notes.
- `pytest -q -p no:cacheprovider` — passed, 2 packaging tests.
- A ten-shot asymmetric-noise API smoke — passed with detector, observable,
  and prediction shapes `(10, 24)`, `(10, 1)`, and `(10, 1)`; diagram output
  was written under `/tmp` with browser opening disabled.
- A headless threshold-plot smoke — passed and found a crossing in synthetic
  data. Matplotlib warned that the Agg backend is non-interactive, as expected.
- A mocked-collector Sinter smoke — passed; `main()` generated 81 tasks with
  the documented decoder, shot/error limits, and resume path without running
  the expensive simulations.
- `git diff --check` and `git diff --cached --check` — passed.
- The full 27-million-shot direct sweep and the full Sinter collection were
  skipped because they are stochastic, compute-intensive research runs.
- The `no-mistakes` pipeline remains unavailable because this repository has
  not been initialized for it; no initialization was performed during review.

## 2026-11-11 — Research snapshot and threshold figure

- Kept this journal local-only, preserved its existing contents after the remote
  deletion, and ignored `/logs.md` so it stays outside publication.

- Prepared publication of the existing root `sinter_asymmetric_10x.csv`: 705
  adaptive batch rows covering 81 task identities, 8,078,241 shots, and 86,646
  logical errors. This snapshot is separate from the ignored live resume file.
  Normalized its CRLF line endings to LF in the prepared snapshot and verified
  that the header, all 705 rows, BOM, and parsed values were preserved.
- Documented the exploratory Sinter-inspection script accurately: it expands
  metadata and prints first grouped values, without summing batches or keeping
  round counts separate. It does not produce a threshold plot yet.
- Added explanatory source comments for the direct matching baseline, its
  asymmetric noise settings, and the independent-round assumption behind the
  per-shot to per-round parity conversion. Experiment parameters and executable
  calculations remain unchanged.
- Documented the planned progression from seeded distance-3 data splits to a
  hand-written MLP, paired decoder comparison, confidence/abstention studies,
  noise drift, larger distance, and eventual real-data validation. These remain
  research plans. The saved manual sweep already uses asymmetric p/10p noise;
  the Sinter inspection's raw-LER expression is still commented out.
- Explained why `viz.py` bridges returned Stim diagram source to a browser in a
  WSL terminal workflow, including Windows-visible temporary output and path
  translation. The research direction remains a future learned decoder judged
  against the current matching baseline under defined simulation conditions.

- Completed the unchanged, unseeded direct sweep: all 27 points and 27,000,000
  shots. The existing crossing helper reported `p ≈ 0.00939` for the current
  asymmetric p/10p noise model. This finite-distance estimate has no confidence
  interval and does not establish a uniform/asymmetric comparison.
- Captured the actual plot and measured DataFrame. A presentation export keeps
  the same data, curves, and interpolation, with clearer labels and removal of
  an overlapping duplicate annotation. Added machine-readable points and figure
  provenance alongside the README image.

Validation: offline dependency lock check; two packaging tests; static type check
with zero errors, warnings, or notes; successful direct execution of the Sinter
metadata-inspection script; full direct-sweep completion; and integrity checks
for 27 unique measured points, three distances, nine probabilities, and finite
per-round rates in [0, 0.5].

Prepared-source checks: Ruff lint and format passed for all seven Python files;
the packaging tests passed (2), and basedpyright reported zero errors, warnings,
or notes. The polished figure was inspected in a local browser; its numerical
plot objects were unchanged by the layout-only export.

## 2026-12-14 — Sinter batch inspection in progress

- The saved inspection script now groups repeated Sinter batches by distance,
  physical error rate, and round count before summing shots and errors. It
  computes a raw logical error rate, a binomial standard error, and a distance
  from 0.5 in standard-error units, then prints rows outside the two-unit
  filter. The saved CSV yields 65 retained rows from 81 grouped task identities.
  The script does not yet plot or estimate a threshold.
- The package regression test is staged for deletion. With that deletion in
  the working tree, pytest reports no tests collected; the numerical work has
  no automated regression coverage. The aggregation script executes against
  the published CSV without an exception, and `git diff --check` passes.
- The offline dependency lock check and source syntax parsing pass. Ruff lint
  reports seven findings in the in-progress inspection script; Ruff formatting
  would change that file. Basedpyright reports 17 type errors at the pandas
  grouped sum. These checks remain unresolved in the saved research code.
- The repository README now describes the implemented aggregation and the
  missing tests. This journal is being returned to the tracked repository
  copy so significant project changes and validation are recorded with the
  source.
- Clarified why the inspection pools counts before calculating rates, what it
  assumes about the saved CSV, and how the sampling error and chance cutoff are
  used. The executable syntax and printed output on the saved CSV match the
  preceding revision.
