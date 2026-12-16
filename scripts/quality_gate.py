"""Evaluate a local JMeter CSV/JTL file, without executing any network requests."""
import argparse
import csv
import math
from pathlib import Path

def summarize(path):
    elapsed = []
    failures = 0
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not {"elapsed", "success"}.issubset(reader.fieldnames or []):
            raise ValueError("JTL must have elapsed and success columns")
        for line, row in enumerate(reader, 2):
            try:
                ms = float(row["elapsed"])
                success = row["success"].lower()
                if not math.isfinite(ms) or ms < 0 or success not in {"true", "false"}:
                    raise ValueError
            except (TypeError, ValueError, AttributeError):
                raise ValueError(f"Invalid JTL sample on line {line}") from None
            elapsed.append(ms)
            failures += success == "false"
    if not elapsed:
        raise ValueError("No samples found; cannot evaluate performance")
    elapsed.sort()
    return {"samples": len(elapsed), "p95_ms": elapsed[math.ceil(.95 * len(elapsed)) - 1],
            "error_pct": 100 * failures / len(elapsed)}

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("jtl")
    parser.add_argument("--max-p95-ms", type=float, required=True)
    parser.add_argument("--max-error-pct", type=float, required=True)
    parser.add_argument("--min-samples", type=int, default=1)
    args = parser.parse_args(argv)
    if not (math.isfinite(args.max_p95_ms) and args.max_p95_ms >= 0 and
            0 <= args.max_error_pct <= 100 and args.min_samples > 0):
        parser.error("Thresholds must be finite and non-negative; min samples must be positive")
    try:
        result = summarize(args.jtl)
    except (OSError, ValueError) as error:
        parser.exit(2, f"Cannot evaluate: {error}\n")
    print(f"Samples: {result['samples']}; p95: {result['p95_ms']:.1f} ms; errors: {result['error_pct']:.2f}%")
    passed = (result["p95_ms"] <= args.max_p95_ms and result["error_pct"] <= args.max_error_pct
              and result["samples"] >= args.min_samples)
    print("PASS" if passed else "FAIL")
    return 0 if passed else 1

if __name__ == "__main__":
    raise SystemExit(main())
