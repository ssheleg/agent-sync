#!/usr/bin/env python3
"""FIX-SY-04.03: one key per guarded register, whatever the caller types.

The finding (fabric-agent-contract, relayed on the board 2026-12-03, agent-sync 1.23.7
through 1.23.10): `agent_sync.py acquire docs/backlog.md` won the lease
`docs%2Fbacklog.md`, a task-shaped key named after the file, while `Sync.guard` and every
other run serialize one register on its resource key (`res--<repo>--docs-backlog-md`,
`Sync.resource_key`). The two keys never met: a run holding the path key and a run holding
the resource key both won, and both could edit one register at once.

The fix under test, with two real processes per case (`AGENT_SYNC_RUN_ID` alpha and beta):
`acquire` of a guarded path also takes that path's resource key, bound to the path key, and
gives the path key back when the resource key is another run's, naming the holder and the
two commands to use instead; a key that is not a guarded path takes one lease as before;
releasing the path key releases its resource key; `status` flags a held lease whose key is
a guarded path.

Standard library only.
"""
import importlib.util
import io
import json
import os
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import _sandbox  # noqa: E402 - a temp HOME and no inherited session id, before anything runs
_sandbox.isolate()

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, os.pardir, os.pardir, "plugins", "agent-sync", "skills",
                      "agent-sync", "scripts", "agent_sync.py")

_spec = importlib.util.spec_from_file_location("agent_sync", SCRIPT)
A = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(A)

REG = "registry/decisions.md"
failures = []


def case(name, fn):
    try:
        fn()
        print(f"  ok  {name}")
    except AssertionError as e:
        failures.append(f"{name}: {e}")
        print(f"FAIL  {name}: {e}")


def project(git_leases=False):
    d = tempfile.mkdtemp()
    subprocess.run(["git", "-C", d, "init", "-q"], check=True)
    subprocess.run(["git", "-C", d, "config", "user.email", "t@t"], check=True)
    subprocess.run(["git", "-C", d, "config", "user.name", "t"], check=True)
    os.makedirs(os.path.join(d, ".claude"))
    cfg = {"backend": "fs", "gated": True, "leaseTtlSeconds": 600,
           "renewIntervalSeconds": 60, "idRegisters": {},
           "guardedFiles": ["registry/*.md"], "claimTags": {}, "gates": [],
           "mirror": {"enabled": False, "sources": []}}
    if git_leases:
        # The plane the finding was seen on: leases as refs on a shared remote.
        bare = tempfile.mkdtemp()
        subprocess.run(["git", "init", "-q", "--bare", bare], check=True)
        subprocess.run(["git", "-C", d, "remote", "add", "origin", bare], check=True)
        cfg.update({"leaseBackend": "git", "leaseRemote": "origin"})
    with open(os.path.join(d, ".claude", "agent-sync.json"), "w") as fh:
        json.dump(cfg, fh)
    os.makedirs(os.path.join(d, "registry"))
    open(os.path.join(d, "registry", "decisions.md"), "w").write("# reg\n")
    open(os.path.join(d, "README.md"), "w").write("# readme\n")
    subprocess.run(["git", "-C", d, "add", "-A"], check=True)
    subprocess.run(["git", "-C", d, "commit", "-qm", "seed"], check=True)
    return os.path.realpath(d)


def cli(d, run, *args):
    env = dict(os.environ, AGENT_SYNC_RUN_ID=run)
    return subprocess.run([sys.executable, SCRIPT, *args], cwd=d, env=env,
                          capture_output=True, text=True, timeout=120)


def sync_as(d, rid):
    os.chdir(d)
    s = A.Sync()
    s.rid = rid
    return s


def quiet(fn):
    buf = io.StringIO()
    real_o, real_e = sys.stdout, sys.stderr
    sys.stdout = sys.stderr = buf
    try:
        return fn(), buf.getvalue()
    finally:
        sys.stdout, sys.stderr = real_o, real_e


def res_key(d):
    return sync_as(d, "r-key").resource_key(os.path.join(d, REG))


def held_by(d, rid):
    return set(sync_as(d, "r-" + rid).held())


def t_path_then_resource(git_leases=False):
    """The race as reported: a path-key holder, then a resource-key contender."""
    d = project(git_leases)
    res = res_key(d)
    a = cli(d, "alpha", "acquire", REG)
    assert a.returncode == 0, f"alpha could not take the path key: {a.stdout}{a.stderr}"
    b = cli(d, "beta", "acquire", res)
    assert b.returncode != 0, (
        f"alpha holds {REG} and beta still won {res}: two runs hold one register "
        f"({b.stdout.strip()})")
    assert "alpha" in b.stdout, f"the loss does not name the holder: {b.stdout}"


def t_resource_then_path(git_leases=False):
    """The other order: the guard's resource claim first, then a path acquire."""
    d = project(git_leases)
    res = res_key(d)
    b = cli(d, "beta", "acquire", "TASK-B")
    assert b.returncode == 0, b.stdout + b.stderr
    (ok, why), _o = quiet(lambda: sync_as(d, "r-beta").guard(os.path.join(d, REG)))
    assert ok and res in held_by(d, "beta"), f"beta's guard took no resource claim: {why}"
    a = cli(d, "alpha", "acquire", REG)
    assert a.returncode != 0, (
        f"beta holds {res} through its guard and alpha still won {REG}: "
        f"two runs hold one register ({a.stdout.strip()})")
    assert "beta" in a.stdout and res in a.stdout, \
        f"the refusal names neither the holder nor the register's key: {a.stdout}"
    assert "acquire <TASK-ID>" in a.stdout and f"acquire {res}" in a.stdout, \
        f"the refusal does not name the two commands to use instead: {a.stdout}"
    assert not held_by(d, "alpha"), \
        f"alpha kept a path key after losing the register: {held_by(d, 'alpha')}"


def t_path_spellings_share_one_key():
    d = project()
    a = cli(d, "alpha", "acquire", REG)
    assert a.returncode == 0, a.stdout + a.stderr
    b = cli(d, "beta", "acquire", "./" + REG)
    assert b.returncode != 0, \
        f"two spellings of one register were both won: {b.stdout.strip()}"
    c = cli(d, "gamma", "acquire", os.path.join(d, REG))
    assert c.returncode != 0, \
        f"the absolute spelling of a held register was won: {c.stdout.strip()}"


def t_path_acquire_holds_both_and_says_so():
    d = project()
    res = res_key(d)
    a = cli(d, "alpha", "acquire", REG)
    assert a.returncode == 0, a.stdout + a.stderr
    assert {REG, res} <= held_by(d, "alpha"), \
        f"a path acquire holds {held_by(d, 'alpha')}, not the path and its register key"
    assert res in a.stdout, f"the win does not name the register key it also took: {a.stdout}"
    (ok, why), _o = quiet(lambda: sync_as(d, "r-alpha").guard(os.path.join(d, REG)))
    assert ok, f"the holder of both keys was refused its own register: {why}"


def t_release_path_releases_resource():
    d = project()
    res = res_key(d)
    assert cli(d, "alpha", "acquire", REG).returncode == 0
    r = cli(d, "alpha", "release", REG)
    assert r.returncode == 0, r.stdout + r.stderr
    assert not held_by(d, "alpha"), \
        f"releasing the path key left {held_by(d, 'alpha')} held"
    b = cli(d, "beta", "acquire", res)
    assert b.returncode == 0, f"the register stayed taken after release: {b.stdout}"


def t_task_and_unguarded_keys_unchanged():
    d = project()
    a = cli(d, "alpha", "acquire", "TASK-A")
    assert a.returncode == 0 and held_by(d, "alpha") == {"TASK-A"}, \
        f"a task id took more than its own key: {held_by(d, 'alpha')}"
    b = cli(d, "beta", "acquire", "README.md")
    assert b.returncode == 0 and held_by(d, "beta") == {"README.md"}, \
        f"an unguarded path took more than its own key: {held_by(d, 'beta')}"


def t_status_flags_a_path_key():
    """A path key taken without its register key (an older agent-sync, or the bare
    `Sync.acquire`) is the dangerous shape: `status` names it and the key to use."""
    d = project()
    res = res_key(d)
    (won, _), _o = quiet(lambda: sync_as(d, "legacy").acquire(REG))
    assert won
    st = cli(d, "alpha", "status")
    out = st.stdout + st.stderr
    assert REG in out and res in out and "guarded" in out, \
        f"status does not flag the path-keyed lease on a guarded register:\n{out}"


def t_status_quiet_when_none():
    d = project()
    assert cli(d, "alpha", "acquire", "TASK-A").returncode == 0
    st = cli(d, "alpha", "status")
    assert "path key on a guarded" not in st.stdout, \
        f"status flagged a task-keyed lease:\n{st.stdout}"


def main():
    case("path key, then resource key: the second loses (the reported race)",
         t_path_then_resource)
    case("resource key, then path key: the second loses, keeps nothing, names both keys",
         t_resource_then_path)
    case("git lease plane: path key, then resource key: the second loses",
         lambda: t_path_then_resource(git_leases=True))
    case("git lease plane: resource key, then path key: the second loses, keeps nothing",
         lambda: t_resource_then_path(git_leases=True))
    case("two spellings of one register path share its key", t_path_spellings_share_one_key)
    case("a path acquire holds the path and its register key, and says so",
         t_path_acquire_holds_both_and_says_so)
    case("releasing the path key releases its register key", t_release_path_releases_resource)
    case("a task id or an unguarded path still takes one key", t_task_and_unguarded_keys_unchanged)
    case("status flags a held lease whose key is a guarded path", t_status_flags_a_path_key)
    case("status says nothing of it when only task keys are held", t_status_quiet_when_none)
    if failures:
        print(f"\n{len(failures)} failure(s)")
        return 1
    print("\nall green")
    return 0


if __name__ == "__main__":
    sys.exit(main())
