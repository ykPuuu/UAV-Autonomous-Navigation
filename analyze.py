"""Offline position error evaluation for synchronized, same-frame trajectories."""
import argparse
import csv
from dataclasses import dataclass
import math

FIELDS = ("time_s", "ref_x", "ref_y", "ref_z", "est_x", "est_y", "est_z")


@dataclass(frozen=True)
class Sample:
    timestamp: float
    reference: tuple
    estimate: tuple


def load_csv(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        if not set(FIELDS).issubset(reader.fieldnames or []):
            raise ValueError("CSV missing required columns: " + ", ".join(FIELDS))
        for row in reader:
            try:
                values = [float(row[k]) for k in FIELDS]
            except (ValueError, TypeError) as error:
                raise ValueError(f"invalid value at CSV line {reader.line_num}") from error
            if not all(map(math.isfinite, values)):
                raise ValueError(f"non-finite value at CSV line {reader.line_num}")
            if rows and values[0] <= rows[-1].timestamp:
                raise ValueError("timestamps must be strictly increasing")
            rows.append(Sample(values[0], tuple(values[1:4]), tuple(values[4:7])))
    if not rows:
        raise ValueError("CSV contains no samples")
    return rows


def distance(a, b):
    return math.sqrt(sum((x-y)**2 for x, y in zip(a, b)))


def summarize(samples):
    if not samples:
        raise ValueError("at least one sample required")
    errors = [distance(s.reference, s.estimate) for s in samples]
    path = sum(distance(a.estimate, b.estimate)
               for a, b in zip(samples, samples[1:]))
    return {
        "samples": len(samples),
        "position_rmse_m": math.sqrt(sum(e*e for e in errors)/len(errors)),
        "max_error_m": max(errors),
        "estimated_distance_m": path,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", help="synchronized position pairs, meters and seconds")
    args = parser.parse_args()
    try:
        result = summarize(load_csv(args.csv))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    for key, value in result.items():
        print(f"{key}: {value:.6f}" if isinstance(value, float) else f"{key}: {value}")


if __name__ == "__main__":
    main()
