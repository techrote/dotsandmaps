#!/usr/bin/env python3
"""Compare blinded, adjudicated prompt trial scores within matched blocks."""
import argparse
import csv
import json
from collections import defaultdict
from statistics import mean

LIMITS = dict(delivery=1, camera=2, single_scene=1, fidelity=2, route=2,
              novelty=2, coherence=2, technical=1)
ID = ("experiment", "mode", "block", "arm", "specimen")


def rank(rows):
    data = defaultdict(lambda: defaultdict(lambda: defaultdict(dict)))
    modes = {}
    for line, row in enumerate(rows, 2):
        try:
            exp, mode, block, arm, specimen = (row[k].strip() for k in ID)
            s = {k: int(row[k]) for k in LIMITS}
        except (ValueError, KeyError, TypeError, AttributeError) as err:
            raise ValueError(f"line {line}: missing field or non-integer score") from err
        if not all((exp, block, arm, specimen)) or mode not in ("original", "refinement"):
            raise ValueError(f"line {line}: missing identifier or unrecognized mode")
        if modes.setdefault(exp, mode) != mode:
            raise ValueError(f"{exp}: original and refinement must not share an experiment")
        if any(not 0 <= s[k] <= bound for k, bound in LIMITS.items()):
            raise ValueError(f"line {line}: out-of-range score")
        if not s["delivery"] and any(s.values()):
            raise ValueError(f"line {line}: a confirmed delivery failure must be all zeros")
        keep = (s["delivery"] and s["camera"] == 2 and s["single_scene"] and
                s["technical"] and s["fidelity"] >= (2 if mode == "refinement" else 1)
                and s["route"] > 0)
        entry = data[exp][arm][block]
        if specimen in entry:
            raise ValueError(f"line {line}: duplicate specimen {exp}/{arm}/{block}/{specimen}")
        entry[specimen] = (s["delivery"], int(bool(keep)),
                           sum(s[key] for key in ("route", "novelty", "coherence")) / 6 if keep else 0)
    output = {}
    for exp, arms in sorted(data.items()):
        if "control" not in arms or len(arms) < 2:
            raise ValueError(f"{exp}: need control and at least one variant")
        control = arms["control"]
        coverage = {b: set(v) for b, v in control.items()}
        records = []
        for arm, blocks in arms.items():
            if {b: set(v) for b, v in blocks.items()} != coverage:
                raise ValueError(f"{exp}/{arm}: blocks and planned specimen IDs must match control")
            if arm == "control":
                continue

            def grouped(metric):
                a = [mean(v[metric] for v in blocks[b].values()) for b in coverage]
                c = [mean(v[metric] for v in control[b].values()) for b in coverage]
                return mean(a), mean(c), [x - y for x, y in zip(a, c)]

            delivered, delivered_control, _ = grouped(0)
            usable, usable_control, usable_deltas = grouped(1)
            _, _, utility_deltas = grouped(2)
            records.append(dict(arm=arm, delivered=delivered, control_delivered=delivered_control,
                                usable=usable, control_usable=usable_control,
                                paired_usable_delta=mean(usable_deltas),
                                paired_utility_delta=mean(utility_deltas),
                                block_wins=sum(d > 0 for d in usable_deltas),
                                block_ties=sum(d == 0 for d in usable_deltas),
                                block_losses=sum(d < 0 for d in usable_deltas)))
        records.sort(key=lambda r: (-r["paired_usable_delta"], -r["paired_utility_delta"], r["arm"]))
        output[exp] = dict(mode=modes[exp], blocks=len(coverage),
                           specimens_per_arm=sum(map(len, coverage.values())),
                           sample="exploratory (<12 blocks)" if len(coverage) < 12 else "pilot (12+ blocks)",
                           comparisons=records)
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path")
    args = parser.parse_args()
    with open(args.csv_path, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if set(reader.fieldnames or []) != set(ID) | set(LIMITS):
            parser.error("unexpected headers: use trial-template.csv")
        try:
            result = rank(reader)
        except ValueError as err:
            parser.error(str(err))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
