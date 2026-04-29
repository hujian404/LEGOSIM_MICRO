#!/usr/bin/env python3
import argparse
import sys
import time


def emit(command):
    print(f"[INTERCMD] {command}", flush=True)


def wait_sync():
    line = sys.stdin.readline()
    if not line:
        return None
    return line.strip()


def main():
    parser = argparse.ArgumentParser(description="Small InterChiplet protocol workload.")
    parser.add_argument("--mode", choices=["write", "read"], required=True)
    parser.add_argument("--src", required=True, help="Source coordinate, e.g. 0,0")
    parser.add_argument("--dst", required=True, help="Destination coordinate, e.g. 1,0")
    parser.add_argument("--cycle", type=int, required=True)
    parser.add_argument("--bytes", type=int, default=256)
    parser.add_argument("--desc", type=int, default=0)
    parser.add_argument("--compute", type=int, default=0)
    args = parser.parse_args()

    src_x, src_y = [int(v) for v in args.src.split(",")]
    dst_x, dst_y = [int(v) for v in args.dst.split(",")]
    cycle = args.cycle + args.compute

    if args.compute > 0:
        time.sleep(min(args.compute / 100000.0, 0.02))

    command = args.mode.upper()
    emit(f"{command} {cycle} {src_x} {src_y} {dst_x} {dst_y} {args.bytes} {args.desc}")
    wait_sync()
    emit(f"CYCLE {cycle + max(1, args.bytes // 16)}")


if __name__ == "__main__":
    main()
