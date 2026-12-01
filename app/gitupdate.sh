#!/usr/bin/env bash
set -euo pipefail

git add .
if ! git diff --cached --quiet; then
    DATE=$(date +%F_%T)
    git commit -m "correction form submitted at $DATE"
fi
git log -1
git push origin HEAD:main

