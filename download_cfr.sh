#!/usr/bin/env bash
set -euo pipefail

echo "downloading cfr.tsv from Cologne server"
echo "local file is app/correction_response/cfr.tsv"
cd app/correction_response/ || exit 1
URL="https://www.sanskrit-lexicon.uni-koeln.de/scans/csl-corrections/app/correction_response/cfr.tsv"
TMP_FILE="cfr.tsv.tmp"
rm -f "$TMP_FILE"
if ! curl -fsS --retry 3 --retry-delay 5 -o "$TMP_FILE" "$URL"; then
    rm -f "$TMP_FILE"
    echo "ERROR: Failed to download $URL" >&2
    exit 1
fi
if [ ! -s "$TMP_FILE" ]; then
    rm -f "$TMP_FILE"
    echo "ERROR: Downloaded file $TMP_FILE is empty" >&2
    exit 1
fi
mv -f "$TMP_FILE" cfr.tsv
echo "Suggest you edit this, go to bottom and remove lines with bad data"
