---
description: Review and commit project changes, then rebase onto origin/main.
---

Work from the project root. Treat the following as the literal commit message:

$ARGUMENTS

1. If the message is blank, ask for one before proceeding.
2. Review `git status --short`, `git diff`, `git diff --cached`, and any untracked files. Stop and flag suspected secrets or unintended changes.
3. Stage the reviewed project changes with `git add -A` and verify the staged diff with `git diff --cached`.
4. Run `git commit -m` with the supplied message safely quoted as a single argument.
5. Only after the commit succeeds, run `git pull --rebase origin main`. Report the result and any conflicts.
