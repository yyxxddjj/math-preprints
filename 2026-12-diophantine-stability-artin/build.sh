#!/bin/sh
# Build a fresh copy of the English paper and verify the finite examples.
set -eu
cd "$(dirname "$0")"
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
cp ./*.tex ./refs.bib "$out/"
python3 verify.py > "$out/checks.json"
cmp checks.json "$out/checks.json"
(
  cd "$out"
  export TZ=UTC LC_ALL=C SOURCE_DATE_EPOCH=1798502400 FORCE_SOURCE_DATE=1
  latexmk -pdf -halt-on-error -interaction=nonstopmode main.tex
  if grep -E 'undefined references|Citation .* undefined|Reference .* undefined|Overfull|Missing character' main.log
  then
    exit 1
  fi
)
cp "$out/main.pdf" 2026-12-diophantine-stability-artin-en.pdf
echo "Built 2026-12-diophantine-stability-artin-en.pdf and verified checks.json."
