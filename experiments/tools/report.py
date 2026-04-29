#!/usr/bin/env python3
import argparse
import json
import re
from pathlib import Path


def read_lines(path):
    p = Path(path)
    return p.read_text(encoding="utf-8").splitlines() if p.exists() else []


def main():
    parser = argparse.ArgumentParser(description="Summarize a LEGOSim baseline run.")
    parser.add_argument("--profile", required=True)
    parser.add_argument("--log", required=True)
    parser.add_argument("--bench", default="bench.txt")
    parser.add_argument("--delay", default="delayInfo.txt")
    parser.add_argument("--out-dir", default="reports")
    args = parser.parse_args()

    profile = json.loads(Path(args.profile).read_text(encoding="utf-8"))
    log_text = Path(args.log).read_text(encoding="utf-8") if Path(args.log).exists() else ""
    cycles = [int(v) for v in re.findall(r"Benchmark elapses (\d+) cycle", log_text)]
    bench = read_lines(args.bench)
    delay = read_lines(args.delay)
    traffic_flits = sum(int(float(line.split()[4])) for line in bench if line.strip())

    summary = {
        "application": profile["application"],
        "architecture": profile["architecture"],
        "requirements": profile["requirements"],
        "final_cycle": cycles[-1] if cycles else None,
        "round_cycles": cycles,
        "transactions": len(bench),
        "traffic_flits": traffic_flits,
        "delay_records": len(delay),
    }

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")

    md = [
        f"# {profile['application']} Baseline Report",
        "",
        f"- Baseline architecture: {profile['architecture']['summary']}",
        f"- Requirement focus: {profile['requirements']}",
        f"- Final converged cycle: {summary['final_cycle']}",
        f"- Inter-chiplet transactions: {summary['transactions']}",
        f"- Estimated traffic: {summary['traffic_flits']} flits",
        f"- Delay records: {summary['delay_records']}",
        "",
        "## Notes",
        "",
        profile["notes"],
    ]
    (out_dir / "report.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
