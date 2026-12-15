"""Test environment: a throwaway SW dir and a throwaway git repo (never the live tree or $SCRATCH/hn_logs/node)."""
import os, subprocess, sys, tempfile, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
sys.path.insert(0, PKG)


def fresh(repo=True):
    t = tempfile.mkdtemp(prefix="swt_", dir=os.environ.get("SWARM_TEST_TMP") or None)
    os.environ["SWARM_SW"] = os.path.join(t, "sw")
    os.environ["SWARM_HELD"] = os.path.join(t, "held")
    os.environ["SWARM_PROJECTS"] = os.path.join(t, "projects")
    os.environ["SWARM_HOST"] = "testhost"
    os.environ.pop("SWARM_NOW", None)
    os.makedirs(os.environ["SWARM_HELD"]); os.makedirs(os.environ["SWARM_PROJECTS"])
    if repo:
        r = os.path.join(t, "repo")
        os.makedirs(os.path.join(r, "bs_optimizer/node"))
        os.makedirs(os.path.join(r, "bs_optimizer/active/gates/notes"))
        os.makedirs(os.path.join(r, "bs_optimizer/active/inbox"))
        for f in ("CHARTER.md", "SWARM_SETUP.md", "AUDIT_RUBRIC.md", "WORKER_GUIDE.md"):
            open(os.path.join(r, "bs_optimizer", f), "w").write("# %s\nrule 1\n" % f)
        open(os.path.join(r, "bs_optimizer/STATUS.json"), "w").write('{"directions": []}\n')
        open(os.path.join(r, "bs_optimizer/DESIGN_LEDGER.md"), "w").write(
            "# ledger\n\n| id | choice |\n|---|---|\n| DS-1 | the gain |\n| DS-2 | the scale |\n")
        g = ["git", "-C", r]
        subprocess.check_call(g + ["init", "-q"])
        subprocess.check_call(g + ["config", "user.email", "t@t"]); subprocess.check_call(g + ["config", "user.name", "t"])
        subprocess.check_call(g + ["add", "-A"]); subprocess.check_call(g + ["commit", "-qm", "init"])
        os.environ["SWARM_REPO"] = r
    return t


def commit(msg="c", **files):
    r = os.environ["SWARM_REPO"]
    for k, v in files.items():
        fp = os.path.join(r, k.replace("__", "/"))
        os.makedirs(os.path.dirname(fp), exist_ok=True)
        open(fp, "w").write(v)
    subprocess.check_call(["git", "-C", r, "add", "-A"])
    subprocess.check_call(["git", "-C", r, "commit", "-qm", msg])
    return subprocess.check_output(["git", "-C", r, "rev-parse", "--short", "HEAD"]).decode().strip()


class Tally:
    def __init__(self, name):
        self.name, self.n, self.f = name, 0, []
    def ok(self, cond, what):
        self.n += 1
        if not cond:
            self.f.append(what); print("FAIL", what)
    def done(self):
        print("%s: %d/%d PASS" % (self.name, self.n - len(self.f), self.n))
        return 1 if self.f else 0


def git(*a):
    import subprocess as _sp
    return _sp.check_output(["git", "-C", os.environ["SWARM_REPO"]] + list(a)).decode().strip()
