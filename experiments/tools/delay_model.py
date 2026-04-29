#!/usr/bin/env python3
import argparse
import json
from pathlib import Path


def load_profile(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def main():
    parser = argparse.ArgumentParser(description="Generate delayInfo.txt from bench.txt.")
    parser.add_argument("--bench", default="bench.txt")
    parser.add_argument("--out", default="delayInfo.txt")
    parser.add_argument("--profile", required=True)
    args = parser.parse_args()

    profile = load_profile(args.profile)
    width = int(profile["architecture"]["grid_width"])
    base = int(profile["network"]["base_latency"])
    hop = int(profile["network"]["hop_latency"])
    flit = int(profile["network"]["flit_latency"])
    ack = int(profile["network"].get("ack_latency", 2))

    lines = []
    bench_path = Path(args.bench)
    if bench_path.exists():
        for raw in bench_path.read_text(encoding="utf-8").splitlines():
            if not raw.strip():
                continue
            src_cycle, _dst_cycle, src, dst, flits, desc = [int(float(v)) for v in raw.split()]
            src_x, src_y = src % width, src // width
            dst_x, dst_y = dst % width, dst // width
            hops = abs(src_x - dst_x) + abs(src_y - dst_y)
            forward = base + hops * hop + flits * flit
            dst_delay = forward + int(profile["network"].get("receive_overhead", 1))
            lines.append(f"{src_cycle} {src} {dst} {desc} 4 {forward} {dst_delay} {ack} {ack}")

    Path(args.out).write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")
    print(f"delay records: {len(lines)}")


if __name__ == "__main__":
    main()
