#!/usr/bin/env python3
"""Check active/gates/ROSTER.json against the live sessions (SWARM_SETUP §0a).

Run: python3 bs_optimizer/node/roster_check.py   (from anywhere; read-only, seconds)
Exit 0 and 'ROSTER OK' when every check passes; otherwise one 'ROSTER BAD: ...' line per problem, exit 1.
Checks:
  1. ROSTER.json is committed and has no uncommitted edits.
  2. Exactly one unreleased coordinator term, and it is the highest term; terms are consecutive.
  3. One active signer per role; no signer id active twice or both active and retired; every active
     signer is listed for its role in AUDITORS.json.
  4. The coordinator's and each master's socket exists and its pid is a live claude process.
  5. Older coordinator terms whose process is still alive are reported (they must not act).
  6. Live claude sessions whose working directory is inside Pushforward_hardness and which are not in
     the roster are listed (possible unregistered swarm sessions).
  7. For each master, the frame files changed since its rules_at commit (the diff its forks must read).
"""
import json, os, subprocess, sys

REPO = os.path.expanduser("~/Pushforward_hardness")
BSO = os.path.join(REPO, "bs_optimizer")
ROSTER = os.path.join(BSO, "active/gates/ROSTER.json")
AUDITORS = os.path.join(BSO, "active/gates/AUDITORS.json")
SOCKS = "/run/user/%d/cc-socks" % os.getuid()

bad, info = [], []


def git(*a):
    return subprocess.run(["git", "-C", REPO] + list(a), stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True).stdout


def alive_claude(pid):
    try:
        with open("/proc/%d/cmdline" % pid, "rb") as f:
            return b"claude" in f.read()
    except OSError:
        return False


def sock_pid(sock):
    base = os.path.basename(sock.replace("uds:", ""))
    return int(base.split(".")[0]) if base.split(".")[0].isdigit() else None


def check_session(what, ent):
    sock, pid = ent.get("socket", ""), ent.get("pid")
    path = sock.replace("uds:", "")
    if sock_pid(sock) != pid:
        bad.append("%s: socket %s does not match pid %s" % (what, sock, pid))
    if not os.path.exists(path):
        bad.append("%s: socket %s missing" % (what, path))
    if not alive_claude(pid):
        bad.append("%s: pid %s is not a live claude process" % (what, pid))


rel = os.path.relpath(ROSTER, REPO)
if not git("ls-files", rel).strip():
    bad.append("ROSTER.json is not committed")
elif git("status", "--porcelain", rel).strip():
    bad.append("ROSTER.json has uncommitted edits")

r = json.load(open(ROSTER))
aud = json.load(open(AUDITORS))

terms = r["coordinator_terms"]
nums = [t["term"] for t in terms]
if nums != list(range(nums[0], nums[0] + len(nums))):
    bad.append("coordinator terms not consecutive: %s" % nums)
open_terms = [t for t in terms if not t.get("released")]
if len(open_terms) != 1:
    bad.append("%d unreleased coordinator terms (need exactly 1)" % len(open_terms))
cur = max(terms, key=lambda t: t["term"])
if open_terms and open_terms[0] is not cur:
    bad.append("the unreleased term is not the highest term")
check_session("coordinator term %d" % cur["term"], cur)
for t in terms:
    if t is not cur and alive_claude(t["pid"]):
        info.append("older coordinator term %d (pid %d, %s) is still running: it must not act; released: %s"
                    % (t["term"], t["pid"], t.get("tmux"), t.get("released")))

active_ids, roster_pids = {}, {cur["pid"]}
for role, ent in r["roles"].items():
    sid = ent["signer"]
    if sid in active_ids:
        bad.append("signer %s active for two roles" % sid)
    active_ids[sid] = role
    if sid not in aud.get(role.split("_")[0], []):   # "theory_b" (second theory instance) signs as a theory auditor
        bad.append("signer %s not listed for role %s in AUDITORS.json" % (sid, role))
    check_session("%s master (%s)" % (role, sid), ent)
    roster_pids.add(ent["pid"])
for x in r.get("retired", []):
    if x["signer"] in active_ids:
        bad.append("signer %s is both active and retired" % x["signer"])
    if not x.get("retired"):
        bad.append("retired signer %s has no retirement time" % x["signer"])

# live claude sessions inside the repo that the roster does not know
if os.path.isdir(SOCKS):
    for s in sorted(os.listdir(SOCKS)):
        p = sock_pid(s)
        if p is None or p in roster_pids or not alive_claude(p):
            continue
        try:
            cwd = os.readlink("/proc/%d/cwd" % p)
        except OSError:
            cwd = "?"
        if os.path.realpath(cwd).startswith(os.path.realpath(REPO)):
            info.append("unregistered live session in the repo: pid %d socket %s/%s cwd %s" % (p, SOCKS, s, cwd))

# frame diff each master's forks must read
frame = [os.path.relpath(os.path.join(REPO, f), REPO) for f in r["frame_files"]]
for role, ent in r["roles"].items():
    stat = git("diff", "--shortstat", ent["rules_at"] + "..HEAD", "--", *frame).strip()
    info.append("%s master rules_at %s: frame diff to HEAD: %s" % (role, ent["rules_at"], stat or "none"))

for line in info:
    print("ROSTER INFO: " + line)
for line in bad:
    print("ROSTER BAD: " + line)
print("ROSTER OK (coordinator term %d, pid %d)" % (cur["term"], cur["pid"]) if not bad else "ROSTER NOT OK")
sys.exit(1 if bad else 0)
