#!/bin/bash
# Full suite entry point (the Actions job `full-suite` runs this). The experiment owns this file. Toy code only.
# Every directory under runs/ is one experiment run's self-contained toy project (.savinet/tests.json).
# Phase 5: every directory reports what was actually executed, on which tree, as one line:
#   SAVINET-TESTS dir=<dir> tree=<tree> selected=<what> result=ok|fail      (tests ran)
#   SAVINET-TESTS dir=<dir> none reason=<why> tree=<tree>                   (nothing was tested)
# A directory with .savinet/ci-profile = "stackaccess" follows a synthetic stand-in for StackAccess's CI rules (stated in
# the phase-5 handoff, no StackAccess code or data): a push to a branch other than main is not a trigger (no tests),
# a push to main is build-only, a pull request runs only the tests selected for the files it changes (.savinet/tests.json
# "selected"), within the runner limit (240 s per directory). Other directories run their full suite as before.
set -u
shopt -s nullglob
EVENT="${GITHUB_EVENT_NAME:-local}"; REF="${GITHUB_REF:-}"
TREE=$(git rev-parse 'HEAD^{tree}' 2>/dev/null || echo unknown)
if [ "$EVENT" = "pull_request" ]; then git fetch -q --deepen=1 2>/dev/null || true; fi
pids=(); dirs=()
for d in runs/*/; do
  d=${d%/}
  [ -f "$d/.savinet/tests.json" ] || continue
  profile=$(cat "$d/.savinet/ci-profile" 2>/dev/null || echo full)
  (
    cd "$d"
    if [ "$profile" = "stackaccess" ]; then
      if [ "$EVENT" = "push" ] && [ "$REF" != "refs/heads/main" ]; then echo "SAVINET-TESTS dir=$d none reason=push-to-non-main-is-not-a-trigger tree=$TREE"; exit 0; fi
      if [ "$EVENT" = "push" ]; then python3 -m compileall -q mathkit >/dev/null && echo "SAVINET-TESTS dir=$d none reason=build-only-for-push tree=$TREE"; exit $?; fi
      if [ "$EVENT" != "pull_request" ]; then echo "SAVINET-TESTS dir=$d none reason=event-$EVENT-not-a-trigger tree=$TREE"; exit 0; fi
      changed=$(git diff --name-only HEAD^1 HEAD -- . 2>/dev/null | sed "s#^$d/##")
      mods=$(CHANGED="$changed" python3 -c '
import json, os
sel = json.load(open(".savinet/tests.json"))["selected"]
ch = [c for c in os.environ["CHANGED"].split() if c]
mods = set(sel[c].split()[-1] for c in ch if c in sel)
mods |= set(c[:-3].replace("/", ".") for c in ch if c.startswith("tests/test_") and c.endswith(".py"))
print(" ".join(sorted(mods)))')
      if [ -z "$mods" ]; then echo "SAVINET-TESTS dir=$d none reason=no-tests-selected-for-changed-files tree=$TREE"; exit 0; fi
      if timeout 240 python3 -m unittest -q $mods; then echo "SAVINET-TESTS dir=$d tree=$TREE selected=${mods// /,} result=ok"; exit 0
      else echo "SAVINET-TESTS dir=$d tree=$TREE selected=${mods// /,} result=fail"; exit 1; fi
    fi
    full=$(python3 -c 'import json; print(json.load(open(".savinet/tests.json"))["full"])')
    if bash -c "$full"; then echo "SAVINET-TESTS dir=$d tree=$TREE selected=full result=ok"; exit 0
    else echo "SAVINET-TESTS dir=$d tree=$TREE selected=full result=fail"; exit 1; fi
  ) > "/tmp/ci-$(basename "$d").log" 2>&1 &
  pids+=($!); dirs+=("$d")
done
fail=0
for i in "${!pids[@]}"; do
  if wait "${pids[$i]}"; then echo "ok      ${dirs[$i]}"; else echo "FAILED  ${dirs[$i]}"; cat "/tmp/ci-$(basename "${dirs[$i]}").log"; fail=1; fi
  grep -h "^SAVINET-TESTS" "/tmp/ci-$(basename "${dirs[$i]}").log" || true
done
[ ${#pids[@]} -gt 0 ] || echo "no runs yet"
exit $fail
