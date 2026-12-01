#!/bin/bash
# auditlog_commit.sh -- AUDIT_LOG sync for the coordinator's 10-min debt watcher (replaces the dropped post-commit hook).
# If bs_optimizer/AUDIT_LOG.md has no pending edits: node/auditlog_sync.py --apply, then commit AUDIT_LOG.md alone as
# "auto: AUDIT_LOG sync" (git commit -- <file>: nothing else staged is swept in).  Never pushes; always exits 0.
HERE=$(cd "$(dirname "$0")" && pwd); R=$(cd "$HERE/../.." && pwd); A=bs_optimizer/AUDIT_LOG.md
if ! git -C "$R" diff --quiet -- $A || ! git -C "$R" diff --cached --quiet -- $A; then echo "AUDITLOG skip: $A has pending edits"; exit 0; fi
python3 -I "$HERE/auditlog_sync.py" --apply || { echo "AUDITLOG sync failed"; exit 0; }
git -C "$R" diff --quiet -- $A && { echo "AUDITLOG nothing to commit"; exit 0; }
for t in 1 2 3 4 5; do git -C "$R" commit -q -m "auto: AUDIT_LOG sync" -- $A && { echo "AUDITLOG committed"; exit 0; }; sleep 3; done
echo "AUDITLOG commit failed (index lock?)"; exit 0
