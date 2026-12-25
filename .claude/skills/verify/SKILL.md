---
name: verify
description: Check a change to this dotfiles repo by deploying it to a throwaway HOME and trying to break it. Use before a commit that touches bootstrap.sh, bin/, scripts/, launchagents/ or .config/. Not for README-only edits.
---

Never test against the real HOME.

1. Run `bash scripts/check.sh` in the background; it takes about 90 seconds. In the sandbox, `zsh -i` fails on a Homebrew temp file. Run that check outside the sandbox before you call it a fault.
2. Deploy to a throwaway HOME: `H=$(mktemp -d); HOME=$H bash bootstrap.sh -f`. Open what you changed under `$H` and run it from there with `HOME=$H`.
3. Try to break it. Give it a missing file, an empty file and a path with spaces. Run it twice. Use `/bin/bash` 3.2 and `/usr/bin/python3` 3.9.
4. Run `bash bootstrap.sh -n`. It writes nothing. It lists the real files a deploy would replace; name any that you did not change.
5. Say what you ran and what it showed. If something did not run, give the error.
