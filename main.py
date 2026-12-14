"""xotap: compact git utility for trailer parse (python)"""
import sys

def run(args: list[str]) -> int:
    print("xotap: trailer-parse ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
