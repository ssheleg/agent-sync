# Verification ledger

One row per shipped requirement, and how it is verified **now** — not how it was verified once.
A row whose method is "read the code" is a row nobody can re-run; those say so.

`check_*` names are functions in `test/validate.py`, run by `npm test` and by eligible candidate, nightly and release CI.
`self-test` means the validator also plants that exact defect back and confirms the check fires
(`python3 test/validate.py --self-test`).


## v1.23.12 (2026-12-04): system documentation in English

Order 72185b98, the family's English-docs row. Evidence on the candidate tree: `python3 tools/lang/cyrillic_scan.py check .`
exits 0 (fabric-workspace counted 13 living lines on 2026-12-03); 1.23.12 in every version place
(6 files); the repository's `validate` workflow runs on the release PR in Forgejo.

## v1.23.11 (2026-12-03): one key per guarded register, whatever the caller types

Defect from fabric-agent-contract, relayed by the Fabric CEO (board request cc7979b0).

| Requirement | Verified by |
|---|---|
| A path-key holder and a resource-key holder of one guarded register cannot both win, in either order, on the local and the git lease plane | `test/audit_regressions/fix-sy-04.03.py`, four race cases with two real processes (red on 1.23.10 `e0a3ca7`) |
| `acquire` of a guarded path holds the path and its resource key and names both; losing the resource key gives the path key back and names the holder and `acquire <TASK-ID>`, then `acquire res--…` | `test/audit_regressions/fix-sy-04.03.py` "a path acquire holds …", "resource key, then path key …" (red on 1.23.10) |
| `./path` and the absolute spelling name the same register | `test/audit_regressions/fix-sy-04.03.py` "two spellings …" (red on 1.23.10) |
| A task id or an unguarded path still takes exactly one key; releasing the path key frees the register | `test/audit_regressions/fix-sy-04.03.py` (green on 1.23.10 and here) |
| `status` flags a held path key on a guarded register without its resource key, and nothing when only task keys are held | `test/audit_regressions/fix-sy-04.03.py` status cases (the first red on 1.23.10) |
| 1.23.11 in every version place, `agent_sync.py` `VERSION` included | `python3 test/validate.py` version sync, `npm test` exit 0 on this tree |

## v1.23.10 (2026-12-02): the X link opens the profile, not the follow dialog

| Requirement | Verified by |
|---|---|
| README's link to @sshlg93 points at `https://x.com/sshlg93`, not `x.com/intent/follow`; the visible text is unchanged (owner order of 2026-12-02, relayed by the Fabric CEO) | `git grep -n 'https://x\.com/intent'` prints nothing on this tree |
| 1.23.10 in every version place, `agent_sync.py` `VERSION` included | `python3 test/validate.py` version sync, `npm test` exit 0 on this tree |

## v1.23.9 (2026-12-02): the installer's routing step never starts npm

Fabric CEO order 698, problem register 77e4cd503bdd. 1.23.8 is held by open PR #57.

| Requirement | Verified by |
|---|---|
| `offerRouters()` runs the installed launcher copy with node and never calls npx; no copy, load above the line or `SSHLG_SKILLS_NO_ROUTERS` print the command | `test/offer_routers_test.js`, 5 cases with a recording `npx` on PATH (red on the previous main: `npx was called: --no-install sshlg-skills routers --member agent-sync`) |

## v1.23.7 (2026-11-24): the wiring snapshot invents neither a credential file nor a parent

| Requirement | Verified by |
|---|---|
| A standalone repository with no `.env.agent-sync` reads "credentials: none read" and "no parent holds its ids" (hub B-344) | `test/coordination_test.py`, the standalone-repository case (red on 1.23.6) |
| Inside a submodule the old lines stay, with and without the parent's credential file | `test/coordination_test.py`, the submodule case (red on 1.23.6) |
| CI's `validate` job runs on a runner that has Python 3.9 | `.github/workflows/validate.yml` pins `ubuntu-24.04`; nightly run 45335177317 green on 2026-11-24 |

## v1.23.6 (2026-11-11): release skips a claim it never wrote, scaffold and guard name a command that runs

| Requirement | Verified by |
|---|---|
| A file lease on a board that cites its own path in several rows: acquire then `release --held` prints no refusal and rewrites nothing (AS-1) | `test/claim_cell_test.py` "a file lease on a board citing its own path writes and refuses nothing (AS-1)" (red on 1.23.5) |
| A duplicated id two rows both own still refuses | `test/claim_cell_test.py` "a genuinely ambiguous id still refuses" (unchanged, green) |
| An Edit in an unconfigured repository starts no python3; an unleased guarded Edit in a configured one is still refused, with `file_path` first or last (AS-8) | `test/hooks_session_test.py` "AS-8: an Edit in an unconfigured repository starts no python3" (PATH shim logs python3; red on 1.23.5) |
| `scaffold` and the guard name no `agent-sync <verb>` or bare `agent_sync.py acquire` (AS-2, AS-4) | `test/hooks_session_test.py` "AS-2/AS-4: the guard and scaffold name a command that exists" (red on 1.23.5) |

The repository gate exits 0 on the candidate tree; the PR CI run and the tag release run are named
in docs/HANDOFF.md.

## v1.23.5 (2026-10-28): renew's 10 s limit lives in the script

| Requirement | Verified by |
|---|---|
| `renew.sh` starts one python3 and no `sleep`, `timeout` or `gtimeout` | `test/hooks_session_test.py` "B-311: renew starts one python3 and no watchdog" (PATH shims log each start; red on 1.23.4) |
| A renew that hangs ends at its 10 s bound, silent, exit 0, its python3 gone | `test/hooks_session_test.py` "B-311: a stalled renew ends within its 10 s bound" (a `git` shim that never answers; 9 to 13 s) |
| `AGENT_SYNC_TIME_LIMIT` ends the script by SIGALRM and reaches no child | the same file, "B-311: the script arms the limit it is given" and the stalled case's child environment |
| The in-shell `session_id` read gives what the subshell gave | the same file, "B-311: the in-shell session read matches the subshell one" (ten payloads) |

The repository gate exits 0 on the candidate tree; the PR CI run and the tag release run are named
in docs/HANDOFF.md.

## v1.23.4 (2026-10-28): the guard reads Codex's apply_patch

the guard fails silent on a wrong-shaped payload, the snapshot carries no em dash. Evidence: the repository gate exits 0 on the candidate tree; the PR CI run
and the tag release run are named in docs/HANDOFF.md.

## v1.23.3 (2026-10-27): the guard reads Codex's apply_patch

| Requirement | Verified by |
|---|---|
| An `apply_patch` payload touching a guarded file is refused without a lease and allowed with one, for Add, Update, Delete and Move-to paths, absolute or relative to the payload `cwd`, with the patch in `tool_input.command` or `tool_input.input` | `check_guard_covers_every_write_shape` in `test/validate.py`, the `apply_patch` rows of `GUARD_SHAPES` |
| An `apply_patch` touching only unguarded paths, or whose body reads like a guarded shell write and a commit, passes | the same check, rows "apply_patch adding an unrelated file" and "apply_patch whose body reads as a guarded write and a commit" |
| A malformed `apply_patch` payload passes silently | the same check, rows "a non-string command", "no tool_input", "truncated mid-payload" |
| The Claude Code shapes are unchanged | the existing `GUARD_SHAPES` rows, same check |

Against 1.23.2's `guard.sh`, eight of the twelve `apply_patch` rows give the wrong exit (seven
writes to `DECISIONS.md` allowed, the shell-looking patch body refused). The repository gate exits
0 on the candidate tree; the PR CI run and the tag release run are named in docs/HANDOFF.md.

## v1.23.2 (2026-10-25): descriptions within a 300-character budget

descriptions within a 300-character budget. Evidence: the repository gate exits 0 on the candidate tree; the PR CI run
and the tag release run are named in docs/HANDOFF.md.

## v1.23.1 (2026-10-24): quiet session start, guard budget, router description

the family member gate. Evidence: the repository gate exits 0 on the candidate tree; the PR CI run
and the tag release run are named in docs/HANDOFF.md.

## v1.23.0 (2026-10-20): quiet session start, guard budget, router description

[Release packet and handoff](releases/2026-10-20-quiet-start/README.md). Baseline for
"watched failing" is `5bd8bec` (origin/main before this change).

| Gate | Evidence |
|---|---|
| AS-25 brief | `test/hooks_session_test.py`: 23 cases. New: "a startup with nothing to act on prints nothing", "a startup names the lease this run holds in one line", "a resume or clear prints nothing and still stamps", "an expired lease of this run is named with its remedy", "another run's expired lease is not this session's business", "the brief leaves new signals for status to show", "a setup it cannot read is one line and never fails the hook" (all 7 failed on `5bd8bec`), "verbose brings back the full status block". The ASY-08 matcher case is unchanged and passes |
| AS-25 measured | Interleaved A/B, 15 runs each, hub checkout `sshlg-skills@5852c575`, load average ~470: startup 834 to 0 chars, median 1037 to 533 ms, p90 1399 to 853 ms; resume 920 to 63 ms median (10 runs each) |
| AS-26 budget | `test/guard_budget_test.py`: 5 cases over a local bare remote and a git shim adding 5 s to `ls-remote` and `push`; a guard call must finish under one slowed call. Run against `git archive 5bd8bec plugins`: 3 of 5 failed, with guard calls of 11.06 s ("a slow remote never holds a write past the budget"), 5.51 s ("a slow remote refuses another run's claim by the next write") and 11.36 s ("two writes of one file by one run never refuse each other"); all 5 pass on this tree. A first draft limited a call to 2.6 s and failed once at 3.61 s with the machine at load average ~690, so the limit is the slowed call, not the budget |
| AS-26 measured | Against github.com with `leaseBackend: git` in a temporary worktree of this repository, three first writes each: 1.22.2 guard 8601, 8920, 10867 ms; 1.23.0 guard 3975, 5165, 3957 ms. Profiled on an already claimed file: 1.2 s of 1.35 s in two 50-byte activity writes, the machine at load average ~500. Every measurement lease and claim was released and `git ls-remote origin 'refs/agent-sync/*'` printed nothing |
| AS-27 description | 445 chars (was 936). Hub `node test/advertised_check.js --member agent-sync` at `sshlg-skills@5852c575`: `ok: agent-sync advertises all 14 routed trigger(s) across 1 skill(s)`, exit 0 |
| Structural gate | `python3 test/validate.py` printed `PASS: agent-sync v1.23.0 — all checks green` |
| Negative plants | `python3 test/validate.py --self-test` on `fe27ec1`: `SELF-TEST PASS: every injected defect was caught (79 fixtures, 8 at a time)` |
| Hosted | CI [39373178948](https://github.com/ssheleg/agent-sync/actions/runs/39373178948) success on `fe27ec1`; release [39376599168](https://github.com/ssheleg/agent-sync/actions/runs/39376599168) success on tag `v1.23.0` (`5c169af`); npm `@ssheleg/agent-sync@1.23.0` `gitHead` `5c169af` |
| Self-test plant moved | `--self-test` on the first candidate (`caac4b7`): `undetected: ['description between house and spec cap']`. The plant added a fixed 40 characters, which put the 445-char description at 485, outside the 970 to 1024 band it tests. It now pads to 995 from the current length |

## v1.22.2 — lease activity and PR handoff

The [FW04 source packet](lease-activity-20261013/README.md) binds independent
review and the complete source gate to `e96fb3914097889a4167715f98bb2134e10d1fd0`.
[Release packet](releases/2026-10-13-lease-activity/README.md) tracks this version-only
candidate separately. Neither a prepared version nor a passing fixture proves
publication or installed native-hook behavior.

| Gate | Evidence |
|---|---|
| AS-23 source | `test/lease_activity_test.py`: 19 cases, including active/inactive expiry, legacy state, two-repository real heartbeat, local Git contention, orphan resources, partial release and both stale-binding counterexamples |
| AS-24 doctrine | `signal` help and SKILL references distinguish dependency-state recording from a Fabric board request |
| Source full gate | 20 suites and 75 negative plants, exit 0 at the reviewed implementation; real HOME agent-sync files unchanged |
| Packaging candidate | Structural gate printed `PASS: agent-sync v1.22.2 — all checks green`; focused19, installer11, strict manifests and payload dry-run pass; see the release packet |

## v1.22.1 — AS-18 fallback scope (re-certification reading of `517b4b6`)

"Failed on `517b4b6`" means `test/coordination_test.py` run with `AGENT_SYNC_SCRIPT` and
`AGENT_SYNC_PLUGIN` pointing at a `git archive 517b4b6 plugins`: 1 of 52 fails — the new case.
Its direct assertions raise AttributeError there (the helper does not exist); each guard
assertion was also run alone against that tree and failed as listed in the CHANGELOG.

| Gate | Evidence |
|---|---|
| AS-18 scope | "the untokenisable commit fallback reads only a git commit command" — a `gh pr create` heredoc body naming `git commit` exits 0 with a guarded file staged and no lease; the odd-quote `git commit -m "$(cat <<'EOF'…)"` exits 2; `git -C <other> commit` and `cd <other> && git commit` read `<other>`'s index (exit 2 staged there, 0 staged only in cwd). Failed on `517b4b6` |
| AS-18 scope, fix round (blind reading of `ea936ae`) | Same case: `cd "$(git rev-parse --show-toplevel)" && <odd commit>`, `MSG="$(cat <<'EOF'…)" && git commit -m "$MSG"`, `git add "$(git ls-files -m)" && <odd commit>` and a backslash-newline `git \ commit` each exit 2 — each exited 0 on `ea936ae`; `commit_plan` on the `git add "$(…)"` shape was `(False, None, [])` there, `(True, cwd, [])` now |
| Docs | `references/hooks.md` "A commit" names the fallback; `guard.sh`'s capability matrix has the untokenisable-commit row; README `scheduledIntervalSeconds` row and the S9 row below say one JSON object (`systemMessage` + `hookSpecificOutput.additionalContext`) |


## v1.22.0 — fix round 2 (second blind reading of `e32c7c9`)

`npm test` is `test/run_gate.py`: the five suites, every `test/audit_regressions/*.py` and
the installer test, each with its own temporary HOME and without CLAUDE_CODE_SESSION_ID /
CLAUDE_SESSION_ID / AGENT_SYNC_RUN_ID, then a before/after comparison of the starting
HOME's `~/.agent-sync`. "Failed on `e32c7c9`" means `test/coordination_test.py` was run
with `AGENT_SYNC_SCRIPT` and `AGENT_SYNC_PLUGIN` pointing at a `git archive e32c7c9
plugins`: 19 of 50 fail — all 17 new cases (11 on an assertion, 6 with an exception) plus
the extended parser case and the vault-cache case.

| Gate | Evidence |
|---|---|
| FIX-SY-04.02 (CI red) | `test/audit_regressions/fix-sy-04.02.py` — "SKILL.md documents both write modes" was the failing case on `e32c7c9` (CI `validate`), passes now; the regressions run inside `npm test` |
| Test isolation (B2, S1) | `claim_cell_test.py` "the suite never writes the HOME it was given (B2)" — with isolation removed, run on a sentinel HOME with CLAUDE_CODE_SESSION_ID=probe-1: `FAIL … the suite runs with the HOME it was given`, and the sentinel received 3 files. `run_gate.py` ends with the real-HOME comparison line |
| B1 status label | "status names a token read from the file" — failed on `e32c7c9` (printed "from the environment") |
| AS-16 | "git add and commit in one call is guarded" — six shapes (`git add X &&`, `-A`, `.`, `commit -am`, `commit <path>`, `cd docs && git add`) exit 2 without a lease; an unguarded add exits 0; with the lease, 0. Failed on `e32c7c9` |
| Item 5 init text | `check_init_never_tells_the_operator_to_source_the_env_file` (validate.py) over outline, notion and fs. `e32c7c9`'s `init --backend outline` printed `set -a && . ./.env.agent-sync && set +a` (line 11 of its output) |
| Item 6 snapshot | "the wiring snapshot names the vault first for notion" — fake allowing vault, `setup`, the vault slot line precedes "DEGRADED fallback". Failed on `e32c7c9` |
| Risk a / S3 budget | "session end stays inside its budget under a slow vault" — two listed notion repositories, `where` sleeping 3 s: `release --held --session-repos` under 2 s, both released, the vault never called. Failed on `e32c7c9`. "the hook budget survives the vault reexec" — `_hook_started_at` and the child env |
| Risk b | "the vault question is decided once per process" (in-process, refusal-then-allow, exec forbidden) and "a refuse then allow vault is probed once by status" (process). Both failed on `e32c7c9` |
| S2 / risk g | "renew never asks the vault" — 10 renews, 0 `run` calls; `release --held` 0 calls. "a record plane command probes once per hour not per call" — two `residue`: one probe; a missing slot: one `where`. "a vault slot created later is seen…" — a negative reused inside the minute, asked again after it. All failed on `e32c7c9` |
| S4 | "a host without fcntl still registers and never crashes acquire" (`sys.modules['fcntl'] = None`) — `e32c7c9` raised ImportError |
| S5 cost | "the shell prefilter reads words not substrings", "the prefilters copy of the glob agrees with the coordinators". Interleaved A/B against `e32c7c9` (`guard.sh`, 21 rounds, load average ~45, so absolute ms are noisy and the spawn counts are the evidence): coordinated two-target redirect with the lease held 244 ms (git 2, python3 3) vs 477 ms (git 10, python3 4); redirect into unguarded files 78 ms (git 0, python3 2) vs 413 ms (git 6, python3 4); uncoordinated `ls` 39 vs 45 ms; `echo used guarantee` 39 ms (python3 1) vs 84 ms (python3 2). The <150 ms target for the lease-held case is NOT shown on this machine at this load |
| S6 | `renew.sh` on a 2 MB PostToolUse payload, uncoordinated repository, median of 15: 8.1 ms vs 89.1 ms on `e32c7c9`; with `~/.agent-sync/session-repos` present (head read) 29.0 vs 165.2 ms |
| S7 / risk d | "the parser reads the write shapes agents use" — `mv` source, `<<\EOF`, `<( )`/`>( )`, `cd -P/-L`, `timeout`/`nice`/`stdbuf`/`xargs`, `sed --expression=`, `env -C`/`--chdir=`, piped and backgrounded `cd`, `<>`, absolute `cp` destination with `here` unknown. Failed on `e32c7c9` |
| S8 | "a write into a coordinated repository is checked from any session" — CLAUDE_PROJECT_DIR unconfigured, `cd <repo> && echo x > notes.md` exits 2. Failed on `e32c7c9` |
| S9 | "a lease held too long is said once where the session sees it" — the guard prints one JSON object (`systemMessage` for the person, `hookSpecificOutput.additionalContext` for the model), then nothing. `e32c7c9` printed nothing |
| Risk c | "the main prefilter lets the tokeniser decide sed" — `sed 's/;/x/' -i f.md` through `main()`. Failed on `e32c7c9` |
| Risk e | "only a keyless json object is flagged" — `payload_is_keyless` |
| Risk k | "check refuses a scheduled interval below the schema minimum" — 30 refused. Failed on `e32c7c9` |
| Self-test plants | "the guard stops seeing commits" and "a piped commit slips past the guard" re-anchored on `bash_writes.py` (the commit parser moved there) |
| House audit | make-skill `5ca5c36` (CI's pin) and `60ca8e2` (local): `0 GAP` — description 936/970, body 4726/4750 tokens |
| Local gate (`53516c9`'s tree, 2026-10-12) | `npm test` with CLAUDE_CODE_SESSION_ID set in the calling shell: `PASS: 19 suite(s), each in its own HOME; /Users/sshlg/.agent-sync untouched (0 file(s) before and after)` — validate.py all green, claim cell 28, session hooks 15, uncoordinated guard 4, coordination 50, 13 audit regressions all green, installer 11. `python3 test/validate.py --self-test`: `SELF-TEST PASS: every injected defect was caught (75 fixtures, 8 at a time)`. Under `/usr/bin/python3` 3.9.6 (CI's floor): coordination 50, claim cell 28, every audit regression green. One earlier gate run, at load average ~60, failed "a bash acquire in a second repository is released by the real session end hook" on its last assertion (the lease released, the list not yet dropped when the 2 s hook budget ran out); the next three runs of the suite passed it |
| CI (`53516c9`) | run 38222746461 (`pull_request`): `validate` job 114722714682 **success** — it now also runs `guard_uncoordinated_test.py` and `coordination_test.py` — and `House skill audit` job 114722714270 **success** |

## v1.22.0 — coordination fixes, integration wave 3 (candidate)

All rows are cases in `test/coordination_test.py` (33), run by `npm test`. "Failed on X"
means this file was copied into a `git archive` of X and run there on 2026-10-12: 1.21.7
(`210ce1b`) → 30 of 33 fail; the first candidate (`27f485a`) → 16 of 33 fail.

| Gate | Evidence |
|---|---|
| R17 run id | "two keys sharing a prefix are two runs" — failed on 1.21.7 (`r-observatorys` for both) |
| AS-08 width | "a three digit register does not leak ids it holds" — failed on 1.21.7 |
| R19 long-held | "a lease held past the scheduled interval is reported", "no interval means nothing to report" |
| R19 config key | "the config key for the scheduled interval passes check" — failed on `27f485a` (`check`: "not in the schema"); `check_config_round_trip` asserts CONFIG_KEYS = schema |
| AS-11 sweep | "a long expired foreign lock is listed then cleared only with apply" (real CLI, fs plane); "a sweep by age shows each verdict and refuses a zero threshold" — failed on `27f485a` (`0` became 7, exit 0) |
| R20 vault gating | "a refusing vault never locks the guard" — fake `project-observatory` whose `where`=0 and `run`=2: `agent_sync.py guard` and `guard.sh` (Edit) exit 0, the vault is never asked by the guard, `residue` probes once and falls back. Failed on `27f485a` (guard exit 2) |
| R20 re-run | "an allowing vault reruns with the same argv and the main worktrees project" — probe + re-run, argv passed through, project = main worktree folder from a linked worktree. Failed on `27f485a` (project = the worktree's folder) |
| R20 caches | "a vault slot created later is seen and the engine path is cached". The old negative cache shown by hand on `27f485a`: `_vault_slot_exists` → False, slot created, → False again |
| R20 token report | "the vault is asked before the plaintext file", "a token from the file is reported as degraded" |
| R21 map | "every command the fabric map names exists" |
| AS-07 end to end | "a bash acquire in a second repository is released by the real session end hook" — `acquire` with only `CLAUDE_CODE_SESSION_ID`, then `session-end.sh` with the id only in its payload. Failed on `27f485a` (nothing registered) |
| AS-07 isolation | "a second repository is released with its own record plane" — two stub Outline servers; X's release reaches X's collection with X's token, P's server sees nothing. Failed on `27f485a` (P's server got X's release) |
| AS-07 sessions | "two sessions keep their own lists of a shared repository" — failed on `27f485a` (A's release took B's list) |
| AS-07 robustness | "a listed repository that cannot be acted on never strands the rest" |
| AS-07 slug | "the session list name agrees between bash and python" — 300-char and Cyrillic keys under `LC_ALL=C` and UTF-8. The old slug's disagreement shown by hand on `27f485a`: a 309-char path and `/Users/x/проект` each named two different files in Python and bash |
| AS-07 identity | "a bash call and its hook resolve one session in an unstamped repository" |
| AS-09 | "a bash write into a guarded file without a lease is refused" (real `guard.sh`); 1.21.7 allowed it. "a heredoc body is never read as commands" — failed on `27f485a` (guard exit 2 on a heredoc naming `docs/ROADMAP.md`); "the parser reads the write shapes agents use", "what the parser cannot resolve it skips" |
| AS-14 check | "a keyless lease ref on the remote is flagged" — bare remote, a ref with no `key`; `residue` names it. Failed on `27f485a`. The live measurement is on the board |
| Disk-full lockout | "the guard needs no temp file to allow a harmless command" (`ulimit -f 0`); 1.21.7 refused `df -h` with "could not run its parser" |
| AS-10 | self-test plant "description between house and spec cap" |
| Self-test plants | All 75 plants were checked to still change their file (a plant that no-ops reports MISSED); one did not on `27f485a` — "a local lock records no host" — re-anchored and run by hand on a copy: `FAIL: a lock taken in local mode records no host … (AS-03)`, 1 problem. The full `npm run test:negatives` (~1 h) is left to CI |
| House audit | `audit_skill.py --house`: `0 GAP, 19 PASS` — description 936/970, body 4745/4750 tokens |
| Default gate | superseded by the fix round 2 rows above (`npm test` = `test/run_gate.py`; CI run 38222746461) |

## v1.21.7 — shared-identity acquire refused; worktree session stamps (candidate)

| Gate | Evidence |
|---|---|
| B-150 refusal | `test/hooks_session_test.py` "acquire refuses the shared identity where hooks know their session" — failed before the fix (acquire printed `won K-150`) |
| Worktree stamp | `test/hooks_session_test.py` "a linked worktree finds the main checkout's session stamp" — failed before the fix (resolved `''`) |
| Uncoordinated guard | `test/guard_uncoordinated_test.py`: 4 cases; on 1.21.6 two failed (`lib/shell.mjs was denied in a repository with no coordination`) |
| Default gate | `npm test` (see the result recorded in the PR) |

## v1.21.6 — the default gate without the self-test; annotated tags only (candidate)

Written before the tag; the numbers below are this tree's local runs on 2026-10-10.

| Gate | Evidence |
|---|---|
| Default gate | `npm test` = `validate.py`, `claim_cell_test.py`, `hooks_session_test.py`, `installer_test.js`; no `--self-test` (`package.json` `scripts.test`) |
| Self-test still enforced | `.github/workflows/validate.yml` step "Validator must still be able to fail" and `release.yml` step "Structural validator" both call `python3 test/validate.py --self-test` directly; neither runs `npm test`, so the split drops nothing CI or a release enforced |
| Measured locally | after: `npm test` exit 0 in 807 s (`PASS: agent-sync v1.21.6 — all checks green`, claim cell 27, session hooks 13, installer 11) at load average ~370 on a shared machine; before: the same plus `--self-test`, which did not finish in 58 min (2026-10-10, same machine) |
| Local equivalent | `npm run test:negatives` (self-test alone), `npm run test:all` (both) |
| Annotated tag | `release.yml` step "The tag must be annotated" runs right after checkout and exits 1 unless `git cat-file -t <tag>` prints `tag` |
| #154 | Not a code change: reported against 1.21.0, fixed in 1.21.2 (`check_guard_asks_the_repository_that_owns_the_file`, REQ-38). Reproduction exits 2 on the 1.21.0 plugin cache and 0 on 1.21.5 |

## v1.21.5 — portable skill paths and adapter scope (candidate)

The script path resolves from the active skill, including native/project/custom
roots. Copied payload at an unrelated path with spaces: `agent_sync.py --help`
exited 0 and listed status/guard. The shipped hook adapter stays Claude-specific;
other hosts require independent registration and refusal evidence, or disclose unverified runtime enforcement.

The first owner gate correctly refused an oversized draft body and missing current
ledger entry. Both are corrected. The main validator printed
`PASS: agent-sync v1.21.5 — all checks green`. Of 74 mutation cases, 73 were detected;
one old fixture changed a historical section instead of this one. Its plant now
inserts the invalid quote directly into the first section; final gate is pending.
No native hook acceptance
or changed coordination algorithm is claimed.

## v1.21.4 — merge from a linked worktree (ssheleg/agent-sync#27)

| Gate | Evidence |
|---|---|
| The failing case | `merge --push` from a linked worktree while the main checkout holds `main` → `agent-sync: could not check out main` on 1.21.3 (2026-10-03, a shared workspace) |
| The check | `test/validate.py` `check_merge_from_a_linked_worktree` |
| Mutations | holder detection removed → `could not check out main` reproduced; push failure ignored → "a rejected push was reported as landed" and "released the lease" — both caught |
| Suite | `npm test` on this tree → `PASS: agent-sync v1.21.4 — all checks green`, then the self-test, the claim-cell and hooks tests and the installer test |

## v1.21.3 — one key, one name, and a release that proves the ref is gone

**Release candidate v1.21.3.** This section was written before the tag. ssheleg/agent-sync#25.

| REQ | What must hold | Verified by | Last run |
|---|---|---|---|
| REQ-41 | A dotted key under `leaseBackend: "git"` is reported by `whoami` as taken, `release --held` releases it by that name, and `git ls-remote` then shows no ref | `check_a_dotted_key_round_trips_through_the_git_plane` (real bare origin) + self-tests `a lease key is slugged into its ref again (#25)`, `held() reports the lock stem again (#25)` | 2026-10-01 |
| REQ-42 | Every accepted key round-trips: ten keys the old slugs collapsed or could not push (path, leading dot, `..`, `.lock`, `a/b` beside `a-b`, `T-1.2` beside `T-1-2`, `%41`, non-ASCII) are held at once as ten refs and ten notes, reported verbatim, all released — git and local mode | `check_every_accepted_key_round_trips` + self-test `a lease key is slugged into its lock stem again (#25)`; `check_case_variants_never_strand_a_ref` for `CASE-1`/`case-1` | 2026-10-01 |
| REQ-43 | A key that cannot travel unchanged (empty, whitespace, control character, backtick, `\|`, over 200 bytes stored) is refused at `acquire` with a reason, leaving no ref and no lock | `check_an_unrepresentable_key_is_refused` + self-test `an unrepresentable key is accepted again (#25)` | 2026-10-01 |
| REQ-44 | Leases 1.21.2 left on a remote stay releasable — by `release --held`, by the real key and by the slug 1.21.2 printed — for a dotted task key and a slugged path ref; and stay exclusive on both planes | `check_a_legacy_lease_is_still_releasable`, `check_a_legacy_lease_still_excludes` + self-tests `1.21.2 notes are no longer migrated (#25)`, `a 1.21.2 ref no longer excludes (#25)` | 2026-10-01 |
| REQ-45 | `release` (by key and `--held`) whose delete did not remove the ref — refused by the remote, or remote unreachable — exits non-zero, never prints `released`, and keeps the local note | `check_release_proves_the_ref_is_gone` (pre-receive hook refusing deletes; remote moved away) + self-test `release trusts the push instead of re-reading the remote (#25)` | 2026-10-01 |
| REQ-46 | `reserve` refuses a register name `refs/agent-sync/ids/<REG>` cannot carry verbatim, instead of slugging it onto a shared counter | `check_a_register_name_must_name_its_ref` + self-test `a register name is slugged into its id ref again (#25)` | 2026-10-01 |
| Before | The new checks against the 1.21.2 script | 7 of 8 fail with 37 problems (`case variants` only on a case-insensitive disk); the legacy-exclusion guard passes there by design | 2026-10-01 |
| Gate | The whole suite on this tree | `npm test` → `PASS: agent-sync v1.21.3 — all checks green` (also on Python 3.9.6), `SELF-TEST PASS` (74 fixtures), claim cell 27, session hooks 13, installer 11; pinned house audit `0 GAP, 18 PASS` (body 4749/4750 tokens) | 2026-10-01 |

## v1.21.2 — the guard asks the repository that owns the write

**Release candidate v1.21.2.** This section was written before the tag.

| REQ | What must hold | Verified by | Last run |
|---|---|---|---|
| REQ-38 | A configured session committing into, or editing in, a repository with no config of its own is allowed — even where the session's own globs would match | `check_guard_asks_the_repository_that_owns_the_file` (`git -C`, `cd &&`, Edit of `**/HANDOFF.md`) + self-test `the guard asks the session's project, not the owning repository` | 2026-10-01 |
| REQ-39 | A file in another configured repository is guarded by THAT repository's `guardedFiles` and leases — from a subdirectory commit and for a `Write` into a directory that does not exist yet too | same check; the lease cases pass only with the lease taken in the owning repository | 2026-10-01 |
| REQ-40 | A session whose own project has no config is denied a guarded write in a configured repository without a lease | same check, unconfigured-session cases + self-test `the guard exits early on the session's config` | 2026-10-01 |
| Gate | The whole suite on this tree | `npm test` → `PASS: agent-sync v1.21.2 — all checks green` (also on Python 3.9.6), `SELF-TEST PASS` (66 fixtures), claim cell 27, session hooks 13, installer 11; pinned house audit `0 GAP, 18 PASS` (body 4744/4750 tokens) | 2026-10-01 |

## v1.21.1 — `check` and `reserve` agree on who allocates ids

**Release candidate v1.21.1.** This section was written before the tag.

| REQ | What must hold | Verified by | Last run |
|---|---|---|---|
| REQ-36 | `check` accepts `idRegisters` on `backend: fs` + `leaseBackend: git` with a real remote, and `reserve` hands two runs different numbers there | `check_check_and_reserve_agree_on_who_allocates_ids` (case 1, bare remote) + self-test `check asks only the record plane who allocates ids` | 2026-10-01 |
| REQ-37 | Configurations with no allocator are refused by both commands: fs + local; git + a remote that does not exist — and the missing remote is named, never reported as contention | same check, cases 2 and 3, including `acquire`; self-test `a missing git remote reads as contention` | 2026-10-01 |
| Gate | The whole suite on this tree | `npm test` → `PASS: agent-sync v1.21.1 — all checks green`, `SELF-TEST PASS` (64 fixtures), claim cell, session hooks, installer | 2026-10-01 |

## v1.21.0 — SessionEnd fits the budget both hosts give

**Release candidate v1.21.0.** This section was written before the tag.

| REQ | What must hold | Verified by | Last run |
|---|---|---|---|
| REQ-33 | Every SessionEnd handler declares `timeout` ≤ 3 s (Codex clamps above it, with a warning) | `check_hooks_manifest` + self-test `SessionEnd timeout a host clamps`; `test/hooks_session_test.py` `the_session_end_timeout_fits_every_host` | 2026-09-27 |
| REQ-34 | `session-end.sh` releases every held lease within 3 s, and never another run's | `test/hooks_session_test.py`: three leases released and timed as a real process; a foreign lease survives; `release --held` is a no-op when nothing is held, and refuses a key plus `--held` | 2026-09-27 |
| REQ-35 | `run_limited`'s fallback never holds the caller's pipe past the command | `test/hooks_session_test.py` `the_fallback_watchdog_releases_a_captured_pipe_at_once` (forty calls, no timeout binary on PATH, < 3 s; the old helper failed at 3–18 s) and `…still_kills_an_overrun` | 2026-09-27 |
| Gate | The whole suite on this tree | `npm test` → `PASS: agent-sync v1.21.0 — all checks green`, `SELF-TEST PASS` (62 fixtures), claim cell, session hooks 13, installer | 2026-09-27 |

## v1.20.2 — the override reaches the plane the state is on

**Release candidate v1.20.2.** This section was written before the tag.

| REQ | What must hold | Verified by | Last run |
|---|---|---|---|
| REQ-31 | `reap --i-own-this` can clear an expired lease ref in a dead run's name | `test/claim_cell_test.py` `the_override_reaches_the_git_plane`: a ref pushed by `r-dead` is cleared by name, the remote is re-read to prove it went, and the payload is printed | 2026-09-14 |
| REQ-32 | The override's floors survive on the git plane | same suite: a LIVE ref is refused and left on the remote; an unreachable remote reports *could not be read* rather than *no such lock* | 2026-09-14 |
| Gate | The whole suite on this tree | `npm test` → `PASS: agent-sync v1.20.2 — all checks green`, `SELF-TEST PASS`, claim cell 27 cases, SessionStart identity, installer | 2026-09-14 |

## v1.20.1 — the filter that was never read

**Release candidate v1.20.1.** This section was written before the tag.

| REQ | What must hold | Verified by | Last run |
|---|---|---|---|
| Gate | The whole suite on this tree | `npm test` → `PASS: agent-sync v1.20.1 — all checks green`, `SELF-TEST PASS`, claim cell, SessionStart identity, installer | 2026-09-13 |
| REQ-29 | `hooks.json` carries only keys Claude Code evaluates (group `{matcher, hooks}`, handler set per 2.1.270 schema) | `check_hooks_manifest` + self-test `hooks.json key at the wrong level` — the plant is the exact file that shipped 0.1.0→1.20.0 | 2026-09-13 |
| REQ-30 | `git commit` narrowing is the parser's, never a hooks.json `if` | `test/audit_regressions/fix-sy-07.01.py` `t_hooks_json_declares_the_boundary`: no `if` at either level, `Bash` matched, description names git commit | 2026-09-13 |

## v1.20.0 — the two-sources duty stops carrying its own elaboration

**Release candidate v1.20.0.** This section was written before the tag.

| REQ | What ships | How it was confirmed | Confirmed |
|---|---|---|---|
| SH-regressions | Every sherlock external-v3 finding assigned here closes with an executable regression | `test/audit_regressions/` holds 13 suites and `npm test` runs all of them; two were reconciled after being watched failing — fix-sy-03.01, whose torn lock is protected by SY-05's creation grace until the fixture ages it past `CREATE_GRACE_SECONDS`, and fix-sy-06.02, whose needle never matched the budget-trimmed body | **observed** — both were latent reds that `npm test` alone did not surface, because it does not run the audit regressions; CI does |
| SH-split | The body is back inside the house working limit by a SPLIT, not a trim | the audit's own doctrine grew it to 4765 measured tokens. The `Two documentation sources` section keeps the two questions, the gap-IS-the-finding rule, the duty at both ends and the mechanical-`reconcile` trap; the elaboration goes to `references/two-sources.md`, which already held all of it. `audit_skill.py --house` → body 4693, and the only remaining hit is `scripts/__pycache__`, untracked | **planted** — the auditor refused the pre-split tree with `GAP BODY_HEADROOM … 4765` |
| SH-toc | `references/adapter-contract.md` carries a `## Contents` over its seven sections | it passed 100 lines during the audit; `audit_skill.py --house` reported `REF_NO_TOC … 111 lines` before and does not after | **planted** |
| SH-measure | The house audit MEASURES the token budget in CI rather than estimating it | the pinned auditor ran with no tokenizer and issued a token verdict from chars/3.9, gapping seven family skills that are all inside the limit when measured. Pin → make-skill@5ca5c36, and the job installs tiktoken | **observed** — the estimate and the measurement disagreed on this repository, in CI |
| Gate | The whole suite, on this tree | `npm test` → validator `PASS: agent-sync v1.20.0 — all checks green`, then the claim-cell, SessionStart-identity and installer suites, and the validator's own self-test detecting every planted defect | 2026-09-10 |

## v1.19.3 — the boundary ships with the skill

**Release candidate v1.19.3.** This section was written before the tag.

| REQ | What ships | How it was confirmed | Confirmed |
|---|---|---|---|
| AW-0906-refusal | The skill body names this router's boundary and the operator's waiver — "no coordination" / «без координации» — so a standalone install advertises the refusal the routing block promises | `grep -c 'без координации' plugins/agent-sync/skills/agent-sync/SKILL.md` → 1, in the Non-negotiables bullet that also names `.claude/agent-sync.json` as the boundary; the phrase appeared nowhere in the shipped text before this change | 2026-09-06 |
| AW-0906-refusal | The addition displaced prose instead of breaching the body budget — the body had ~3 tokens of headroom | The pinned family auditor was watched refusing both oversteps in this session: first draft `~4753 tokens — … past the 4750 working limit` (`GAP BODY_HEADROOM`), second draft `~4750` and still refused, shipped text `body is ~4746/4750 tokens, inside the working limit` — `0 GAP, 15 PASS` from `audit_skill.py --house` | 2026-09-06 |
| AW-0906-desc | The two manifest description texts are DECIDED, not drifting: marketplace entry = storefront with the full lease doctrine, plugin.json = installed listing's one-liner | Decision row `AW-0906-desc` on the board (`docs/evidence/backlog.md`), beside B-002 and B-004, naming both texts and which surface reads which; `check_doctrine_is_current` still reads both files for the refuted no-CAS phrases, so the storefront cannot quietly regress to the design 1.0.0 refuted | 2026-09-06 |
| Gate | The whole suite, on this tree | `npm test` → validator `PASS: agent-sync v1.19.3 — all checks green`; then `PASS: claim cell, id registers, lease reaping and orphaned claim tags — 24 cases`, `PASS: SessionStart identity — 6 cases`, `PASS: installer — 11 case(s)`, and the validator's own self-test detects every planted defect | 2026-09-06 |

## v1.19.2 — old residue collapses, and still names its keys

**Release candidate v1.19.2.** This section was written before the tag.

| REQ | What ships | How it was confirmed | Confirmed |
|---|---|---|---|
| RC-1 | An expired lease older than 24h collapses into one summary line | `check_old_residue_collapses_but_still_names_its_keys` plants nine leases dated 2026-01-01 and asserts no per-key detail line survives; on this machine sixteen lines became one | yes |
| RC-2 | Collapsing is not hiding — the summary names the keys and counts the overflow | the same check asserts `OLD-0` and `OLD-7` appear in the summary and that a nine-key list past the eight-key cap prints `+1 more` | yes |
| RC-3 | A lease expired inside 24h keeps its own line | `STALE_DETAIL_SECONDS` splits the list; the existing residue check still finds both its planted keys named | yes |
| RC-4 | The check was watched failing against the pre-fix behaviour | removing the split gives `6 ancient lease(s) still print a line each` and `nine ancient leases produced no summary line at all, so they vanished` — two assertions, because collapsing and hiding are one edit apart | yes |
| RC-5 | The gate is green at HEAD | `python3 test/validate.py` → `PASS: agent-sync v1.19.2 — all checks green`; then `PASS: claim cell, id registers, lease reaping and orphaned claim tags — 24 cases`, `PASS: SessionStart identity — 6 cases`, `PASS: installer — 11 case(s)`, and the validator's own self-test detects every planted defect | yes |

## v1.19.1 — re-acquiring your own lease refreshes it

**Release candidate v1.19.1.** This section was written before the tag.

| REQ | What ships | How it was confirmed | Confirmed |
|---|---|---|---|
| ASY-11 | `acquire` on a lease this run already holds moves the lock's own `ts`, not just the throttle marker | Scratch project, `leaseTtlSeconds=600`; the held lock aged to `2026-08-29T20:59:04Z` (well past TTL) and re-acquired. Before: `won mykey` and `ts` unchanged at `2026-08-29T20:59:04Z` — still expired. After: `ts` = `2026-09-01T12:38:48Z` | 2026-09-01 |
| ASY-11 | The suppression half is named, because it is the half that bites | `_touch_renew` resets the marker `renew()` throttles on, so a re-acquire made the next real refresh return early while refreshing nothing itself — the mechanism behind a lease expiring three times in one run against a 450-step CI job | 2026-09-01 |
| ASY-11 | An expired lock really is taken over by another run, so the harm is not hypothetical | A lock 3 days past TTL, written by `r-someoneelse` on `other-machine.local`, was acquired by this run with `run`, `host` and `ts` all rewritten | 2026-09-01 |
| ASY-11 | The check fails against the code it was written for | `check_acquire_refreshes_its_own_lease` beside `check_renew_extends_the_lease`; against the previous commit both of its assertions fire — *"the lease timestamp did not move"* and *"still older than a minute after re-acquiring"* | 2026-09-01 |
| ASY-11 | A neighbouring claim was RETRACTED rather than shipped | `reap` refusing a lock 3 days past a 45-minute TTL reads like a deadlock and is not: the row above shows `acquire` takes over an expired lock regardless of who wrote it, so the lock blocks nothing and `reap`'s stricter bar for a tidying operation is correct as designed | 2026-09-01 |
| ASY-11 | The ledger's newest section must quote the gate line, and the self-test enforces it | The first draft of this section carried a placeholder instead of the real output, and `SELF-TEST FAILED — undetected: ['the ledger names a version that did not ship']`: the plant anchors on the first `PASS: agent-sync v` after a `## `, the check reads only the newest section, so a newest section with no such string sends the plant into an older one where nothing looks. It failed LOUDLY rather than passing quietly, which is the coupling working — the placeholder was the defect | 2026-09-01 |
| Gate | The whole suite, on this tree | `npm test` → validator `PASS: agent-sync v1.19.1 — all checks green`, self-test 60/60 detected (60 fixtures, 8 at a time), `claim cell`, `hooks session` and `installer` suites green | 2026-09-01 |

## v1.19.0 — the skill promises the finish it performs

**Release candidate v1.19.0.** This section was written before the tag.

| REQ | What ships | How it was confirmed | Confirmed |
|---|---|---|---|
| ASY-10 | The SKILL.md description advertises the multi-repository finish surface: submodule, parent pointer, pushed commit, nothing left held — in the *Use when* clause and as a trigger pair in both languages | **Re-measured, both arms in one session under one protocol, against the text that ships.** Two corpus files identical but for the `- agent-sync:` line; fresh context-free subagents forced to `cat` the corpus and prove the read. q06 **0/3 → 3/3 on haiku** (was `none`, `task-pipeline`, `task-pipeline`) and **0/3 → 3/3 on sonnet** (was `none` ×3). The discarded 1017-char draft's numbers were NOT carried over — the shipped 951-char text was probed from scratch. Tables and the 68-probe, three-arm accounting in `test/evals/RESULTS.md` | 2026-08-31 |
| ASY-10 | No neighbour query was stolen by the widened trigger | All twelve queries re-probed on both models: 12/12, train 6/6 and validation 6/6 (was 11/12). q07 (solo git branch) and q08 (full delivery cycle) — the two negatives closest to the new vocabulary — answered `none` and `task-pipeline` exactly as before, on both models | 2026-08-31 |
| ASY-10 | The edit survives a strict YAML reader and stays inside the front-matter budget — the HOUSE one | `yaml.safe_load` over the front matter returns five keys; `len(description)` = 951. The binding limit is the family auditor's 970, not the spec's 1024: a 1017-char draft passed `test/validate.py` and was refused by the CI-pinned `audit_skill.py --house` (`GAP DESC_HEADROOM`, exit 1). Re-run after the rewrite at the pinned commit `991cbb4`: `0 GAP, 14 PASS`, exit 0 | 2026-08-31 |
| ASY-10 | Every routed trigger the family's hook fires on is still advertised | The umbrella's own checker, reading `lib/triggers.js` rather than a copy: `node ../sshlg-skills/test/advertised_check.js --member agent-sync --root .` → `ok: agent-sync advertises all 10 routed trigger(s) across 1 skill(s)`, exit 0 | 2026-08-31 |
| Gate | The whole suite, on this tree | `npm test` → validator `PASS: agent-sync v1.19.0 — all checks green`, self-test 60/60 detected, `claim cell, id registers, lease reaping and orphaned claim tags — 24 cases`, `SessionStart identity — 6 cases`, `installer — 11 case(s)`. Beside it: `evals_validate.py` (12 trigger cases, 3 scenarios) and its negative self-test, `social_preview.py` (1200x630), and the CI-pinned `audit_skill.py --house` (`0 GAP, 14 PASS`). Counts read off this run's own output, not restated | 2026-08-31 |

## v1.18.7 — the evals stop being a claim

**Release candidate v1.18.7.** This section was written before the tag.

| REQ | What ships | How it was confirmed | Confirmed |
|---|---|---|---|
| ASY-03 | `test/evals/RESULTS.md` carries dated model rows instead of "no run yet": 24 blind trigger probes (12 queries × haiku, sonnet; n=3 on the failing query) and all 12 scenario lines executed against scratch repositories | Executed 2026-08-31 via fresh context-free subagents; per-query and per-line tables with the method's stated limits are IN the results file, and scenario end states were verified on disk (`git -C /tmp/asy-evals-2026-08-31/... log/submodule status`), not only from probe reports. `evals_validate.py` and `--self-test` both green over the new file | 2026-08-31 |
| ASY-10 | The one stable trigger miss (q06, submodule finish, 0/3 on both models) is filed on the board, not fixed here | Board row ASY-10 cites the measured 0/3 cells; the fix is a description literal — a minor release, refused for this patch on purpose | 2026-08-31 |
| ASY-09 | Both manifests declare `$schema` (`claude-code-marketplace.json`, `claude-code-plugin-manifest.json`) | Both documents validated with `jsonschema` against the schemas fetched from the declared addresses (titles: "Claude Code Plugin Marketplace", "Claude Code Plugin Manifest"); `claude plugin validate --strict` green on the marketplace root and on `plugins/agent-sync`; `json.schemastore.org` added to `ALLOWED_HOSTS` after `check_no_host_identity` refused the plugin manifest — watched refusing first (`names host 'json.schemastore.org'`), and the `leaked host` self-test plant still fires | 2026-08-31 |
| Gate | The whole suite, on this tree | `npm test` → validator `PASS: agent-sync v1.18.7 — all checks green`, self-test all fixtures caught, claim-cell, SessionStart identity cases, installer cases — counts read off the run's own output below, not restated | 2026-08-31 |

## v1.18.6 — the guard keeps its own header's promise

**Release candidate v1.18.6.** This section was written before the tag.

| REQ | What ships | How it was confirmed | Confirmed |
|---|---|---|---|
| ASY-07 | `guard.sh` exits 2 with a named remedy when its parser cannot run — a PATH without python3 no longer fails open | Watched failing first: `check_guard_fails_closed_without_python3` against the shipped guard printed `python3 absent: the guard exited 0 — anything but 2 is non-blocking…`, validator exit 1; green after `parser_or_die` on both substitutions. Self-test plant `an absent interpreter fails open` neuters the check inside `parser_or_die` and is detected (60 fixtures, all caught) | 2026-08-30 |
| ASY-08 | SessionStart matcher is `startup\|resume\|clear`; `compact` excluded deliberately | Watched failing first: `hooks_session_test.py` case `a cleared session is stamped as a new identity` printed `matcher ['startup\|resume'] misses ['clear']`; green after. The case also drives the real hook with a `source: clear` payload and asserts the stamp is REPLACED | 2026-08-30 |
| ASY-06 | The guard's internal-failure refusal names its next step (`check`, or acquire a lease) | Read in the diff; the message is the one branch not reachable without breaking `agent_sync.py` mid-run — remedy text asserted by no gate, stated as such | 2026-08-30 |
| ASY-01 | Hooks export `PYTHONDONTWRITEBYTECODE=1` (`_lib.sh`, sourced by all four); importing tests set `sys.dont_write_bytecode` | `rm -rf scripts/__pycache__`, then full `npm test` — the directory does not return (`test -e` fails after the run) | 2026-08-30 |
| ASY-04 | `hooks_session_test.py` runs in CI, not only in `npm test` | Already shipped in v1.18.5: `validate.yml:28-29`, added by commit `5446990` (2026-08-29) — the audit predates the fix. Verified present and green in this tree, nothing re-done | 2026-08-30 |
| ASY-05 | Regression coverage for the piped-commit bypass is present and green | `GUARD_SHAPES` rows `echo msg \| git commit -F -`, `\|&`, and the must-not-block `git log \| grep commit` all pass in `check_guard_covers_every_write_shape`; self-test plant `a piped commit slips past the guard`: detected | 2026-08-30 |
| Gate | The whole suite, on this tree | `npm test` → validator `PASS: agent-sync v1.18.6 — all checks green`, self-test 60/60 detected, claim-cell, SessionStart identity 6 cases, installer 11 cases | 2026-08-30 |


## v1.18.5 — a pipe reaches the guard, and the installers stop deleting blind

**Release candidate v1.18.5.** This section was written before the tag.

| REQ | What ships | How it was confirmed | Confirmed |
|---|---|---|---|
| ASY-05 | `guard.sh` consumes the single pipe and `|&`, so `echo msg \| git commit -F -` is guarded | Watched failing first: with the fix stashed, the new `GUARD_SHAPES` rows printed `guard shapes: \`echo msg \| git commit -F -\` reached a guarded file with no lease (exit 0)` and the same for `\|&`, validator exit 1; with the fix, all shapes green. Self-test plant `a piped commit slips past the guard` restores the shipped tokenizer and is detected | 2026-08-29 |
| REQ-I01 | The installers settle `~/.claude/skills/agent-sync` against the target home's `installed_plugins.json` instead of deleting it blind (make-skill v0.25.0 canon, distribution.md §3, adapted to the delegating shape) | `node test/installer_test.js` — 11 cases against throwaway HOMEs, delegated CLIs stubbed through PATH; 10 of 11 watched failing against the pre-fix installers (`git stash push -- bin/agent-sync.js install.sh`), all 11 green after. In `npm test` and in CI | 2026-08-29 |
| REQ-I02 | The success path names how the next version arrives | asserted in the fresh-HOME case: `sshlg-skills@latest update` and `@ssheleg/agent-sync@latest update` both present in the install output | 2026-08-29 |
| Gate | The whole suite, on this tree | `python3 test/validate.py` → `PASS: agent-sync v1.18.5 — all checks green`, exit 0 | 2026-08-29 |


## v1.18.4 — the badge and the homepage reach npm

**Release candidate v1.18.4.** This section was written before the tag.

| REQ | What ships | How it was confirmed | Confirmed |
|---|---|---|---|
| REQ-P06 | The `skills.sh` badge and the canonical `homepage` reach the package page, not only `main` | npm serves README and metadata from the last **publish**; both landed on `main` in the previous cycle and the published package still showed a badge-less README and a GitHub homepage. Re-read from the registry after this release | **observed** |
| Gate | The whole suite, on this tree | `python3 test/validate.py` → `PASS: agent-sync v1.18.4 — all checks green`, exit 0 | 2026-08-27 |


## v1.18.3 — the shared seam is explicit

**Release candidate v1.18.3.** This section was written before the tag.

| REQ | What ships | How it was confirmed | Confirmed |
|---|---|---|---|
| REQ-P05 | Both shared validator headers explicitly declare that this repository has no divergence from the umbrella mechanism | the umbrella structural validator requires `# diverges:` beside every `# shared-mechanism:` declaration | **observed** |
| Gate | The whole suite, on this tree | `python3 test/validate.py` → `PASS: agent-sync v1.18.3 — all checks green`, exit 0 | 2026-08-26 |


## v1.18.2 — the shared guards name their canon

**Release candidate v1.18.2.** This section was written before the tag.

| REQ | What ships | How it was confirmed | Confirmed |
|---|---|---|---|
| REQ-P04 | Both copied public-contract validators declare an umbrella-owned shared mechanism | the umbrella structural validator reads every member and refuses a repeated mechanism with no `# shared-mechanism:` header | **observed** |
| Gate | The whole suite, on this tree | `python3 test/validate.py` → `PASS: agent-sync v1.18.2 — all checks green`, exit 0 | 2026-08-26 |


## v1.18.1 — the public contract is visible before installation

**Release candidate v1.18.1.** This section was written before the tag.

| REQ | What ships | How it was confirmed | Confirmed |
|---|---|---|---|
| REQ-P01 | A root skill card states the boundary, trust model, distribution paths, and known limits | `SKILL-CARD.md`; `python3 test/validate.py` resolves the repository contract | **test-only** |
| REQ-P02 | Trigger and scenario eval fixtures are machine-readable without claiming a model score | `python3 test/evals_validate.py` and `python3 test/evals_validate.py --self-test` | **planted** |
| REQ-P03 | The committed social card has the public 1200×630 contract | `python3 test/social_preview.py` | **test-only** |
| Gate | The whole suite, on this tree | `python3 test/validate.py` → `PASS: agent-sync v1.18.1 — all checks green`, exit 0 | 2026-08-26 |


## v1.18.0 — a third backend, and the rows it cannot close yet

**Shipped in v1.18.0.** Written before the tag, the only order that works.

The capability flags were measured against a live workspace on 2026-08-25, and the
measurement cost two defects and one redesign before it said anything true. That history
is the evidence, so it is kept:

1. **First run: PASS.** 200 appends from two processes left 200 lines.
2. **Second run: red** — 171 lines and a writer dead. The retry path had not executed in
   the first run; the second hit the workspace rate limit and found that `TimeoutError`
   is an `OSError`, not a `URLError`, so a read that timed out **after** the connection
   was established fell past both retry branches into the catch-all and failed
   permanently. Fixed, and covered in both directions.
3. **Third run: red differently** — 100 lines, all from writer A, both writers exit 0.
   Not lost appends: the two writers each called `tree.ensure` on the same title, the
   check-then-create raced, and each wrote to its own page of that name. The finding is
   about the MEASUREMENT, not the adapter — `Sync.log_id()` says *this run's OWN shard,
   one writer per document, always*, so the protocol never creates that scenario. The
   test now passes the page id for the contention case and adds the case that matters
   instead: two fresh shards, both enumerated.
4. **Fourth run: PASS**, and it is quoted in the gate row below.

A measurement that had stopped at step 1 would have shipped two defects behind a green
line.

| REQ | What shipped | How it was confirmed | Confirmed |
|---|---|---|---|
| REQ-N01 | Every Notion primitive raises the tool's own failure type, never a bare `HTTPError` | `check_notion_retries_only_what_can_succeed` drives `_call` through a stubbed transport for 401, 429 and 409 and fails the run if anything but `Fail` escapes | **planted** |
| REQ-N02a | No adapter claims a lease it cannot decide | `check_no_adapter_claims_a_lease_it_cannot_decide` reads `exclusiveLease` off every shipped adapter; fixture `an adapter claims an exclusive lease` sets it true and is caught | **planted** |
| REQ-N02b | `atomicAppend` and `totalOrderRead` are true of Notion | `test/notion_live_test.py` against a live workspace, 2026-08-25: `200 appends from two processes, 200 lines on one page (78s)` and `two reads return one order — totalOrderRead holds` | **observed** |
| REQ-N03 | The token reaches a header and nothing else | `check_no_credentials` over every published file, plus fixture `init writes the notion token itself`, which plants a value into the env line `init` writes | **planted** |
| REQ-N04 | 401/403 are never retried; 409, 429 and 529 are, honouring `Retry-After`, five attempts then a loud failure | the same stubbed-transport check asserts the attempt COUNT per status: 1 for a rejected token, 5 for a rate limit and for a write conflict. The fixture needs two edits to plant the defect, and that is the finding: dropping 401 from the auth branch alone still fails on the first attempt — the shipped defect is 401 reaching the retry set | **planted** |
| REQ-N05 | `tree.ensure` is idempotent against a live workspace | same run: `tree.ensure is idempotent — one page for two calls`, with the memo cleared between the two calls so the second is a real lookup | **observed** |
| REQ-N06 | Two processes appending 100 lines each leave 200 lines in one agreed order | same run, and the case the sharded design actually depends on came with it: `both fresh shards enumerated, 200 lines across them` — Outline's search index did not return a fresh document and cost eight processes eight winners; Notion's structural listing does | **observed** |
| REQ-N07 | With `atomicAppend` false the coordinator refuses lease authority | `check_no_adapter_claims_a_lease_it_cannot_decide` forces the flag false on every cloud adapter and requires `is_lease_authority` to go false with it — no network needed, which is why it is a suite check and not a live one | **planted** |
| REQ-N08 | `init --backend notion` writes the three env keys and no value | `check_init_notion_writes_its_env_keys` — asserts each key is present, that the token line is EMPTY, and that the output names `bootstrap` | **planted** |
| REQ-N09 | `bootstrap` follows the configured backend | `check_bootstrap_follows_the_configured_backend` — on `fs` it must say the backend has no container; on `notion` it must name the Notion credential and never an Outline one | **planted** |
| REQ-N10 | One list of backends across `init`, `check` and `bootstrap` | `check_check_accepts_every_shipped_backend` loops `BACKENDS`, runs `init` then `check` for each; fixture `check keeps its own backend list` restores the hardcoded pair and is caught | **planted** |
| REQ-N13 | `--set-baseline` stamps the highest id actually written, under either pattern key | `check_baseline_is_not_poisoned_by_the_next_free_line` builds a register holding DEC-0001…0003 with a `Next free ID` of DEC-0004 under the modern `pattern` key and requires DEC-0003. Reproduced first in `fabric` on 2026-08-25, where the baseline came back `ADR-0011`/`CO-0049` against a tree holding 0010 and 048 | **observed** + **planted** |
| REQ-N14 | `FsAdapter`'s docstring agrees with `check` about tracking `.agent-sync/` | the line now states the same thing `check` enforces; no fixture, because a comment cannot be asserted against itself | **read** |
| REQ-N15 | No check hands its environment or working directory to the next one | found by this run: `check_bootstrap_follows_the_configured_backend` passed alone and failed in the suite, because two earlier checks construct `Sync()` in-process and `load_env_file` left `AGENT_SYNC_BACKEND=fs` in `os.environ`, where it OVERRIDES the configured backend. Every check now runs through `_guarded` | **observed** |
| REQ-N16 | A read that times out is retried, and a retry can SUCCEED | `check_notion_retries_only_what_can_succeed` now drives both halves: attempt counts for 401/429/409, and a planted failure followed by a real answer for a rate limit and a read timeout. The success half had never existed — a retry loop that cannot succeed only fails more slowly. Fixture `notion gives up on a read timeout` plants it back | **observed** + **planted** |
| REQ-N17 | The measurement measures the protocol's own shape | the contention case is given the page id rather than the title, because two `tree.ensure` calls on one title race into two pages — real, and not a thing this protocol does. Watched failing: run 3 returned `100` lines, `A: 100  B: 0`, both writers exit 0 | **observed** |
| Gate | The live measurement | `python3 test/notion_live_test.py` → `PASS: notion live measurement — the capability flags are earned`, exit 0, five cases and three pages trashed on the way out | 2026-08-25 |
| Gate | The whole suite, on this tree | `python3 test/validate.py` → `PASS: agent-sync v1.18.0 — all checks green`, exit 0. `--self-test` → `SELF-TEST PASS: every injected defect was caught (57 fixtures, 8 at a time)`. `python3 test/claim_cell_test.py` → `PASS: claim cell, id registers, lease reaping and orphaned claim tags — 24 cases`. `python3 test/hooks_session_test.py` → `PASS: SessionStart identity — 5 cases` | 2026-08-25 |


## v1.17.0 — the fallback that was the only path

**Shipped in v1.17.0.** Written before the tag, the only order that works.

| REQ | What shipped | How it was confirmed | Confirmed |
|---|---|---|---|
| R-43 | The SessionStart hook establishes a session identity from the payload it is actually given | measured 2026-08-25 in a checkout that had been running the tool all day: `.agent-sync/sessions` did not exist and `.agent-sync/run-id` held one key, `shared`. The stamping block required `CLAUDE_SESSION_ID` in the hook's ENVIRONMENT while the id arrives on stdin as JSON, so it had never run once since it was written | **observed** |
| R-44 | The four ways the hook must behave are asserted against the hook as a PROCESS | `test/hooks_session_test.py` — an id from stdin is stamped, an environment id still wins, a payload with no id stamps nothing, and a payload that is not JSON leaves the hook at exit 0 | **planted** |
| R-45 | The chain from stamp to verdict is walked end to end | the fifth case resolves the descendant's key, reads the run-id map, and requires `classify_lock` to answer `reapable` where it answered `ambiguous`; run against the PREVIOUS hook it is red — 2 of 5 — and green against this one | **planted** + **observed** |
| R-46 | The README stops claiming commands the published package cannot run | it ships no `test/` directory, so `npm test` and `python3 test/validate.py` resolved in a clone and nowhere else; the umbrella's validator now refuses a member whose README presents such a command without naming where it runs | **planted** |
| Gate | The whole suite, on this tree | `python3 test/validate.py` → `PASS: agent-sync v1.17.0 — all checks green`, exit 0. `python3 test/claim_cell_test.py` → `PASS: … — 24 cases`, exit 0. `python3 test/hooks_session_test.py` → `PASS: SessionStart identity — 5 cases`, exit 0 — and 2 of those 5 red against the previous hook | 2026-08-25 |

## v1.16.0 — the release that closes one version string over two trees

**Shipped in v1.16.0.** Written before the tag, the only order that works.

| REQ | What shipped | How it was confirmed | Confirmed |
|---|---|---|---|
| R-40 | 281 lines of `AS-01a`/`AS-01b` behaviour, pinned by the umbrella and never tagged, reach the registry | measured 2026-08-23 by fetching the npm tarball and counting all three channels rather than trusting any: npm `@ssheleg/agent-sync@1.15.0` served `agent_sync.py` at **4344** lines, the plugin marketplace and the skills CLI at **4575**, and all three reported `1.15.0`. `check_pins.py` was green throughout — correctly, because it compares the version STRING | **observed** |
| R-41 | The release workflow refuses a tag whose commit no clone can reach | the guard is in `.github/workflows/release.yml` for this range; a tag on an unreachable commit fails every clone with `upload-pack: not our ref` while `git submodule status` shows no `+` | **planted** |
| R-42 | Six version surfaces move together, not five | the gate refused this very release until `agent_sync.py`'s `VERSION` and `SKILL.md`'s front-matter version followed the three manifests and the CHANGELOG — and refused again until this ledger named v1.16.0 and quoted the output the suite actually prints | **planted** + **observed** |

**Counts at ship: 3 rows — 1 observed · 1 planted · 1 planted+observed.**


## AS-04 — a claim tag stops outliving its lease (shipped in v1.15.0)

Closes **[ssheleg/agent-sync#5](https://github.com/ssheleg/agent-sync/issues/5)**, open since
2026-08-17. Not a missing function either: the reaping and restoring code already existed, and
two early returns put it out of reach. `write_claim`'s `if saved is None: continue` made
`release` a no-op that still printed `released <KEY>` and exited 0 — the state file is one
run's memory of what it overwrote, and a tag outlives it routinely — while
`claim_divergence`'s `if not held: return out` gated divergence reporting on holding a lease,
so a tag with nothing behind it could be reported to nobody. Same shape as #4, one plane over:
**expiry ends a lease, and every reader folded that away.**

| REQ | What must hold | Verified by | Last run |
|---|---|---|---|
| AS-04a | A claim tag whose lease the TTL has ended is cleared by `release <KEY>`, and the run it named is printed | `check_a_claim_tag_cannot_outlive_every_command` + fixtures `an orphaned claim tag is cleared (#5)`, `an orphaned tag behind an expired lease is cleared (#5)` + self-test plant `an orphaned claim tag is unreachable` → **exit 1**, `release: left the orphaned claim tag in place ('open (claimed: r-ghost1234)') and exited 0` | 2026-08-20 |
| AS-04b | A tag with a **live** lease behind it is never cleared by another run, whatever the state file says | same check (the `B-88` half) + fixture `a tag with a live lease is not cleared by another run (#5)` + plant `a claim whose lease is live is edited anyway` → **exit 1**. Two refusals stand in front of it: `release`'s ownership check, and `write_claim`'s own `live is not None and live != self.rid` for the case where the state file is gone | 2026-08-20 |
| AS-04c | A tag with no lease behind it is REPORTED, not merely clearable — by `status`, `residue` and `reconcile` | same check (three commands asserted) + fixture `an orphaned tag is reported by status/residue/reconcile (#5)` + plant `orphan claim tags are reported to nobody` → **exit 1**, `status: a claim tag with no lease behind it is never named` | 2026-08-20 |
| AS-04d | One notion of held, and only one reader of it | `_lease_holder` is the single reader; `_holder_of` memoises it per command, so a report over a tagged board costs one `ls-remote` per **tagged row** in git mode and never one per board row. Counted rather than asserted: `grep -n '_lease_holder' plugins/agent-sync/skills/agent-sync/scripts/agent_sync.py` → **7** lines — one definition (`:1464`), exactly **two** callers (`release()` at `:1495`, `_holder_of()` at `:1678`), and four mentions in prose. This row first said *"4 call sites"*, which no command produces; the grep was run because the row claimed a number, and the number was wrong | 2026-08-20 |
| AS-01b | An `ambiguous` lock is clearable by a PERSON, per key, with the deletion attributable  · **Exercised on live residue, 2026-08-20:** a real foreign expired lock in `~/DATA/0xDEV` (`BLOG-SITEMAP`, run `r-blog-1429e`, expired 4d 22h ago) — `reap` named it, said *left alone*, and deleted nothing; both lock files byte-identical after. On the git plane both branches ran: a different run left the ref standing, the run that took it removed it and said *confirmed gone by re-reading the remote*| `a foreign lock still refuses a plain reap (AS-01b)`, `an operator can clear state no run can prove (AS-01b)`, `the override refuses a blanket sweep (AS-01b)`, `the override refuses a live lease (AS-01b)`, `a key that starts with a dash can still be named (AS-01b)` — and the mechanism was then run against the state that filed the row: **28 locks on this machine, 0 left in the family**, each named and each printing the run, timestamp, machine and expiry it held | 2026-08-20 |
| AS-01a | The git plane is SWEPT, and an unreachable remote reads as `could not look` rather than as an empty sweep  · **Exercised outside the fixtures, 2026-08-20:** a git-mode checkout with ZERO local notes — the state a ref won on another machine leaves — against a local bare remote. `residue` printed *nothing in the lock directory* and then enumerated the git plane: `refs/agent-sync/leases/DEMO-KEY @ 495370743e`, run `r-rverifya`, expired 18s ago, `foreign`, closing *1 ref(s) on the remote, 0 this run can prove it owns and has spent*| `residue names the git plane it read (AS-01a)`, `residue sweeps the git plane's refs (AS-01a)`, `a reapable git lease is cleared and proved gone (AS-01a)`, `an unreachable remote reads as \\`could not look\\`, never as an empty sweep (AS-01a)` — four fixtures against a REAL bare remote carrying refs won by another run on another machine, which is the state the local directory walk cannot see. `git_residue()` classifies each ref with the SAME `classify_lock` the local plane uses, and `git_reap()` deletes with the same `--force-with-lease=<ref>:<sha>` compare-and-swap `_git_release` uses, proving the ref went by re-reading `ls-remote` rather than by trusting the push's exit code | 2026-08-20 |
| AS-03 | A `local` lock records the machine that wrote it, and two machines are separated in that mode | `check_local_locks_record_their_host` (through the CLI) + fixtures `a local lock records its host (AS-03)`, `two machines are separated in local mode (AS-03)` + plant `a local lock records no host` → **exit 1** | 2026-08-20 |
| AS-05 | The newest ledger section names what `git describe --tags` prints | `check_ledger_names_the_shipped_version` — `git describe --tags --abbrev=0` where there is a git directory, `package.json` where there is not (the self-test's copy), refusing when the two disagree; plus an "unreleased" claim about a version the CHANGELOG already carries. Plants `the ledger names a version that did not ship` and `the ledger calls a shipped artifact unreleased` → **exit 1** each | 2026-08-20 |
| AS-06 | One divisor for the token budget, and the body under it | `test/validate.py` divides by **3.9**, matching `CHARS_PER_TOKEN` in make-skill's `audit_skill.py`. Body: **18265 chars / ~4683 tokens**, `0 GAP, 14 PASS` from `audit_skill.py --house`, inside the 5000 budget and the 4750 working limit. Plant `skill body over the token budget` → **exit 1**, `body is ~5360 tokens (20906 chars / 3.9)` | 2026-08-20 |
| Gate | The whole suite, and every check watched failing | `python3 test/validate.py` → `PASS: agent-sync v1.15.0 — all checks green`, exit 0. `python3 test/validate.py --self-test` → `SELF-TEST PASS: every injected defect was caught (51 fixtures, 8 at a time)`, exit 0 — up from 43. `python3 test/claim_cell_test.py` → `PASS: … — 16 cases`, exit 0 — up from 9 | 2026-08-20 |
| Reproduced | The defect was real at the tagged version, not only in a description | Driven by hand against a fixture board at v1.14.0 before the fix: `release B-77` printed `released B-77`, exit **0**, `git diff --stat` empty; `residue` → `nothing on disk`; `reconcile` → `no mechanical divergence found`; `status` → `leases held: none` / `expired locks: none` | 2026-08-20 |

**What this row does NOT prove.** The sweep reads and clears the refs the configured remote
answers with; it says nothing about a remote that answers *partially*, and nothing about two
runs sweeping the same remote at the same moment — the compare-and-swap refuses the second
one, which is correct, and no fixture drives that race. `disputed` (a tag
naming one run while the live lease belongs to another) is reported and never cleared; that is
the contract, not a gap, and `a tag with a live lease is not cleared by another run` covers it.
Locks written before this change carry no `host`, and `classify_lock` still treats an absent
`host` as legal — so AS-03's separation applies only to locks taken after this change.

## AS-01 — a run reports what it leaves behind (shipped in v1.14.0, 2026-08-19)

Closes **M-49** and **M-50** of the Proof-of-Done manifesto. The defect was not a missing
function: the reaping code already existed in `release()`, and nothing could ever reach it
for a key nobody names. Every reader of lease state folds the TTL into the read, so
*expired* and *absent* were one answer.

| REQ | What must hold | Verified by | Last run |
|---|---|---|---|
| M-49a | `status` and `finish` enumerate expired locks as residue rather than reporting `none` | `check_status_reports_expired_locks_as_residue`, `check_finish_reports_what_the_run_leaves_behind` + self-tests `expired locks are not enumerated`, `finish says nothing about what the run leaves behind` | 2026-08-19 |
| M-49b | Only state this run PROVABLY owns and has spent is reapable; foreign and ambiguously owned state is reported and left alone, including when named on the command line | `check_residue_ownership_must_be_provable` — 10 classifier verdicts plus 5 locks on disk (own, foreign, owner-less, unreadable, live) + self-tests `a foreign expired lock is called this run's`, `unprovable ownership defaults to reapable` | 2026-08-19 |
| M-49c | The reason a lock was left alone is printed, never just the verdict | same check — every non-live verdict must carry a `why` | 2026-08-19 |
| M-50 | Teardown is verified by re-reading the state, not by the delete's return value | `check_reap_verifies_teardown_by_re_reading` — `Path.unlink` replaced with a no-op, so the delete *succeeds* and the state does not change; `reap` must report `remaining`, not `reaped` + self-test `teardown trusts the delete instead of re-reading`. Also driven by hand against a `chmod 500` lease directory: exit 1, `MINE is STILL PRESENT after the delete` | 2026-08-19 |
| Gate | The whole suite, and every check watched failing | `python3 test/validate.py` → `PASS: agent-sync v1.14.0 — all checks green`, exit 0. `python3 test/validate.py --self-test` → `SELF-TEST PASS: every injected defect was caught (43 fixtures, 8 at a time)`, exit 0 — up from 38 | 2026-08-19 |
| Measured | The family's residue is counted, not estimated | the classifier run read-only over every lock in the nine checkouts of `sshlg-skills`: **24 locks, 7 live, 17 expired** — `foreign` to any fresh session, `ambiguous` to a plain shell, `reapable` only by the session that took them. **0 reapable by any run today** | 2026-08-19 |
| Measured | The run that reported the residue deleted none of it | the same sweep after the commit: 17/17 still present | 2026-08-19 |

**Decided, not changed.** `release <KEY>` still reaps an expired lock in another run's
name and `reap` refuses to — the #4 incident (a lease at 604× its TTL that nothing could
clear) is why the first exists, and a person naming one key is what makes it safe. A sweep
has no such person. Both contracts are stated in `references/lease-protocol.md` so the two
are not "aligned" by widening the sweep; the existing behaviour is covered by
`test/claim_cell_test.py` (`an expired foreign lease can be reaped`).

**Not verified by this row.** The git lease mode's refs are not enumerated — the read walks
the lock directory, which both modes write, so a ref won on another machine (no local note)
is invisible to `residue`. Board row AS-01a. A `local` lock carries no `host`, so residue
cannot separate machines in that mode; that is the lease contract, deferred to AS-03 —
named on the board so the gap is not read as an oversight here. The `--self-test` fixture set is a defect suite, not coverage: it proves each
check fires, not that the classifier has no unreached verdict.

## v1.12.0 — the tarball stops carrying someone else's bytecode

| REQ | What must hold | Verified by | Last run |
|---|---|---|---|
| The published tarball contains no compiled Python | `npm pack --dry-run` after adding the `files[]` negations | 0 `.pyc` entries; **231.5 kB / 28 files → 125.8 kB / 27** | 2026-08-16 |
| The defect was real in the published artifact, not just locally | `npm pack @ssheleg/agent-sync@1.11.1 && tar tzf` | `…/scripts/__pycache__/agent_sync.cpython-312.pyc` — a different interpreter from this machine's 3.14, so it came off the publisher's | 2026-08-16 |
| The guard asks npm rather than walking the filesystem | removed the negations, ran `test/validate.py` | exit 1, naming the file and the remedy | 2026-08-16 |
| The guard is in the self-test | `python3 test/validate.py --self-test` | `SELF-TEST PASS … (38 fixtures, 8 at a time)`, up from 37 | 2026-08-16 |
| The release shipped | `npm view @ssheleg/agent-sync version`; CI on the tag | `1.12.0`; `validate` and `release` both `completed success` | 2026-08-16 |

## v1.5.3 — the tool stops reporting what is not true

| REQ | What must hold | Verified by | Last run |
|---|---|---|---|
| REQ-01 | Two runs are never handed one id | `check_reserve_is_race_free` + self-test `reserve reads only its own shard` | 2026-08-10 |
| REQ-02 | `renew` moves the timestamp expiry is computed from, in both lease modes | `check_renew_extends_the_lease` + self-test `renew moves no timestamp` | 2026-08-10 |
| REQ-03 | The config `init` writes, and the shipped example, pass `check`; `CONFIG_KEYS` equals the schema | `check_config_round_trip` + self-test `config key list drifts from the schema` | 2026-08-10 |
| REQ-04 | `release-id` fails on a backend that records nothing | `check_no_success_on_failed_publish` | 2026-08-10 |
| REQ-05 | `record`, `signal`, `journal` exit non-zero when the entry did not land | `check_no_success_on_failed_publish` + self-test `record reports success it did not achieve` | 2026-08-10 |
| REQ-06 | A store error is the tool's failure type, never a traceback | `check_no_success_on_failed_publish` (unwritable plane case) | 2026-08-10 |
| REQ-07 | A guard denial names the other run **and** its key | `check_guard_denial_names_only_what_it_knows` + self-test `guard names a holder without a key` | 2026-08-10 |
| REQ-08 | No published surface sells the refuted lease doctrine | `check_doctrine_is_current` + self-test `refuted doctrine on the listing` | 2026-08-10 |
| REQ-09 | Docs describe behaviour that exists | Read against the code, this run. **Not mechanically checked** except where a later REQ covers it | 2026-08-10 |

## v1.6.0 — the guarantees hold

| REQ | What must hold | Verified by | Last run |
|---|---|---|---|
| REQ-10 | Stealing an expired lease is one critical section; an abandoned section expires | `check_steal_is_atomic` (3 cases) + self-test `steal section is not exclusive` | 2026-08-10 |
| REQ-11 | `merge` shares one base between preflight and merge, or refuses | `check_merge_refuses_stale_target` + self-test `merge into a stale integration branch` | 2026-08-10 |
| REQ-12 | One pattern means one thing to `guard` and to `check` | `check_guard_and_check_agree_on_globs` + self-test `guard matches paths from the right` | 2026-08-10 |
| REQ-13 | A log past 2% unparseable is refused by every reader that replays one | `check_unparseable_log_fails_loudly` + self-test `unparseable logs are replayed anyway` | 2026-08-10 |
| REQ-14 | The stage numbers are stated once and quoted everywhere | `check_stage_binding_agrees` + self-test `stage binding loses its source` | 2026-08-10 |

## v1.7.0 — quiet failures

| REQ | What must hold | Verified by | Last run |
|---|---|---|---|
| REQ-15 | `status` carries `check`'s verdict | `check_status_reports_the_setup_verdict` + self-test `status hides the setup verdict` | 2026-08-10 |
| REQ-16 | Credentials come from this tree or from `AGENT_SYNC_ENV`, never from an arbitrary parent | `check_env_discovery_is_bounded` + self-test `no way to name the credentials file` | 2026-08-10 |
| REQ-17 | An out-of-order signal is still reported as new | `check_watermark_survives_a_late_entry` + self-test `watermark is positional again` | 2026-08-10 |
| REQ-18 | Nothing is declared that nothing uses | `check_no_orphan_logs`, `check_no_dead_declarations` + self-tests `a log nothing writes`, `posix-only spelling returns` | 2026-08-10 |
| REQ-19 | The coordinator runs wherever python3 does | `check_no_dead_declarations` (POSIX spellings) | 2026-08-10 |
| REQ-20 | `merge` releases the lease it landed, not every lease | Read against the code; covered indirectly by `check_merge_refuses_stale_target`. **Weak** — see the backlog | 2026-08-10 |
| REQ-21 | `acquire`/`release` leaves the file byte-identical | `check_claim_round_trip_is_byte_exact` + self-test `claim round-trip rebuilds the row` | 2026-08-10 |
| REQ-22 | Guard latency stays out of the way | Measured, not gated: ~100 ms and 8 subprocesses per guarded edit with no run id in the environment, ~70 ms and 1 with one. **Never** enforced | 2026-08-10 |

## v1.7.1 — how the skill reads to the agent using it

| REQ | What must hold | Verified by | Last run |
|---|---|---|---|
| REQ-23 | Every verb a surface advertises is a verb the CLI has | `check_every_advertised_verb_exists` + self-test `the slash command offers a verb the CLI lacks` | 2026-08-10 |
| REQ-24 | The documents the tool generates carry the doctrine the skill teaches | `check_generated_docs_carry_current_doctrine` + self-test `generated project docs lag the doctrine` | 2026-08-10 |
| REQ-25 | `check` refuses a register the configured backend can never allocate | `check_registers_need_a_backend_that_can_reserve` + self-test `check blesses a register nobody can reserve` | 2026-08-10 |
| REQ-26 | `$SKILL_DIR` has a resolvable value in the skill body | `check_skill_gives_a_resolvable_script_path` + self-test `the script path is prose only` | 2026-08-10 |
| REQ-27 | Two agents contending for one task behave correctly end to end | Executed, not checked: second loses, sees the holder and repo, is denied the guarded file, cannot release what it does not hold. **Not gated** | 2026-08-10 |
| REQ-28 | The guard covers every tool shape and commit form | Executed, not checked: `Edit`/`Write`/`NotebookEdit`/absolute paths denied; `git commit`, `git -C <dir> commit`, `cd <dir> && git commit` blocked with a guarded file staged; `git log --grep=commit` and malformed JSON pass. **Partly gated** by `check_hooks_noop_without_config` | 2026-08-10 |

## Standing gaps

- **REQ-09**, **REQ-20**, **REQ-27** and **REQ-28** have no check that fails on their own. The last
  two are the multi-agent and hook scenarios: they were driven by hand this run and behaved
  correctly, which is evidence about today, not a guarantee about tomorrow. Board rows B-001 and
  B-009.
- **REQ-22** is a measurement, not a gate. If guard latency matters later it needs a budget and a
  check that fails when it is exceeded; asserting a timing in CI without one is how a flaky test
  gets deleted.
