#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CASE_DIR="${1:?usage: experiments/run_baseline.sh <case-dir>}"
CASE_DIR="$(cd "$CASE_DIR" && pwd)"
PROFILE="$CASE_DIR/profile.json"
CONFIG="$CASE_DIR/benchmark.yml"
REPORT_DIR="$CASE_DIR/reports"

export SIMULATOR_ROOT="$ROOT"

if [[ ! -x "$ROOT/interchiplet/bin/interchiplet" ]]; then
  cmake -S "$ROOT/interchiplet" -B "$ROOT/interchiplet/build" -DLEGOSIM_ENABLE_CUDA=OFF -DBoost_NO_BOOST_CMAKE=ON
  cmake --build "$ROOT/interchiplet/build" -j"$(getconf _NPROCESSORS_ONLN 2>/dev/null || sysctl -n hw.ncpu)"
fi

rm -rf "$CASE_DIR"/proc_r* "$CASE_DIR/bench.txt" "$CASE_DIR/delayInfo.txt" "$REPORT_DIR"
mkdir -p "$REPORT_DIR"

"$ROOT/interchiplet/bin/interchiplet" "$CONFIG" --cwd "$CASE_DIR" -t 3 -e 0.01 -w 6 -f 4 \
  > "$REPORT_DIR/run.log" 2>&1

"$ROOT/experiments/tools/report.py" \
  --profile "$PROFILE" \
  --log "$REPORT_DIR/run.log" \
  --bench "$CASE_DIR/bench.txt" \
  --delay "$CASE_DIR/delayInfo.txt" \
  --out-dir "$REPORT_DIR"
