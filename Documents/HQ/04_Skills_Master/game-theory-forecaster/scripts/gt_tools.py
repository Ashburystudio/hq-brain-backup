#!/usr/bin/env python3
"""Game Theory Forecaster Toolkit: 2x2 Nash Solver & Immutable Brier Ledger.

Stdlib-only CLI for solving 2x2 bimatrix games (pure, dominant, mixed Indifference
Principle, Pareto optimality check) and managing an append-only Brier-scored
prediction ledger.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import pathlib
import sys
from typing import List, Optional, Tuple

DEFAULT_LEDGER = pathlib.Path(
    r"C:\Users\Bots\Documents\Game Theory\ledger\predictions.csv"
)

LEDGER_FIELDS = [
    "id",
    "created_utc",
    "arena",
    "question",
    "deadline_utc",
    "probability",
    "benchmark_source",
    "benchmark_prob",
    "game_type",
    "key_players",
    "tripwires",
    "status",
    "actual_outcome",
    "brier_score",
    "benchmark_brier",
    "resolved_utc",
    "postmortem_note",
]


def parse_matrix(spec: str) -> List[List[float]]:
    """Parse a 2x2 payoff matrix string formatted as 'a,b;c,d'."""
    rows = [r.strip() for r in spec.strip().split(";") if r.strip()]
    if len(rows) != 2:
        raise ValueError(f"Expected 2 rows separated by ';', got {len(rows)}: {spec!r}")
    matrix: List[List[float]] = []
    for row in rows:
        cols = [c.strip() for c in row.split(",") if c.strip()]
        if len(cols) != 2:
            raise ValueError(f"Expected 2 columns separated by ',', got {len(cols)}: {row!r}")
        matrix.append([float(cols[0]), float(cols[1])])
    return matrix


def parse_labels(spec: str, default: Tuple[str, str]) -> Tuple[str, str]:
    """Parse a pair of comma-separated strategy labels."""
    if not spec:
        return default
    parts = [p.strip() for p in spec.split(",") if p.strip()]
    if len(parts) != 2:
        raise ValueError(f"Expected exactly 2 labels separated by ',', got {spec!r}")
    return (parts[0], parts[1])


def solve_2x2(
    p1: List[List[float]],
    p2: List[List[float]],
    rlabels: Tuple[str, str],
    clabels: Tuple[str, str],
) -> int:
    """Analyze a 2x2 bimatrix game and print equilibria, dominance, and Pareto flags."""
    a, b = p1[0]
    c, d = p1[1]
    e, f = p2[0]
    g, h = p2[1]

    print("=== 2x2 PAYOFF MATRIX (Player 1, Player 2) ===")
    print(f"              {clabels[0]:>14}   {clabels[1]:>14}")
    print(f"{rlabels[0]:<12}  ({a:g}, {e:g})         ({b:g}, {f:g})")
    print(f"{rlabels[1]:<12}  ({c:g}, {g:g})         ({d:g}, {h:g})\n")

    # Strictly dominant strategies
    p1_dom = None
    if a > c and b > d:
        p1_dom = rlabels[0]
    elif c > a and d > b:
        p1_dom = rlabels[1]

    p2_dom = None
    if e > f and g > h:
        p2_dom = clabels[0]
    elif f > e and h > g:
        p2_dom = clabels[1]

    print(f"Strictly Dominant (P1): {p1_dom or 'None'}")
    print(f"Strictly Dominant (P2): {p2_dom or 'None'}")

    # Pure-strategy Nash equilibria
    pure_ne = []
    for i in (0, 1):
        for j in (0, 1):
            if p1[i][j] >= p1[1 - i][j] and p2[i][j] >= p2[i][1 - j]:
                pure_ne.append((i, j))

    if pure_ne:
        labels = [f"({rlabels[i]}, {clabels[j]}) = ({p1[i][j]:g}, {p2[i][j]:g})" for i, j in pure_ne]
        print("Pure Nash Equilibria:   " + "; ".join(labels))
    else:
        print("Pure Nash Equilibria:   None")

    # Pareto optimality check on each pure NE
    for i, j in pure_ne:
        dominators = []
        for r in (0, 1):
            for col in (0, 1):
                if (r, col) == (i, j):
                    continue
                if (p1[r][col] >= p1[i][j] and p2[r][col] >= p2[i][j]) and (
                    p1[r][col] > p1[i][j] or p2[r][col] > p2[i][j]
                ):
                    dominators.append(
                        f"({rlabels[r]}, {clabels[col]}) = ({p1[r][col]:g}, {p2[r][col]:g})"
                    )
        if dominators:
            print(
                f"WARNING [Stability != Optimality Trap]: Equilibrium ({rlabels[i]}, {clabels[j]}) "
                f"is Pareto-dominated by {', '.join(dominators)}"
            )

    # Interior mixed-strategy Nash equilibrium via Indifference Principle
    # P1 mixes (p, 1-p) so E[P2|C1] == E[P2|C2] -> p = (h - g) / ((e - g) + (h - f))
    # P2 mixes (q, 1-q) so E[P1|R1] == E[P1|R2] -> q = (d - b) / ((a - c) + (d - b))
    denom_p = (e - g) + (h - f)
    denom_q = (a - c) + (d - b)
    if abs(denom_p) > 1e-12 and abs(denom_q) > 1e-12:
        p = (h - g) / denom_p
        q = (d - b) / denom_q
        if 0.0 < p < 1.0 and 0.0 < q < 1.0:
            ev1 = p * q * a + p * (1 - q) * b + (1 - p) * q * c + (1 - p) * (1 - q) * d
            ev2 = p * q * e + p * (1 - q) * f + (1 - p) * q * g + (1 - p) * (1 - q) * h
            print(
                f"Mixed Nash Equilibrium: P1 plays {rlabels[0]}={p:.4f}, {rlabels[1]}={1 - p:.4f} | "
                f"P2 plays {clabels[0]}={q:.4f}, {clabels[1]}={1 - q:.4f}"
            )
            print(f"Mixed Expected Payoffs: EV1={ev1:.4f}, EV2={ev2:.4f}")
        else:
            print("Mixed Nash Equilibrium: None (strictly interior mix does not exist)")
    else:
        print("Mixed Nash Equilibrium: None (degenerate/indifferent payoff differences)")

    return 0


def validate_prob(val: float, name: str) -> float:
    """Enforce calibrated probability strictly within [0.01, 0.99]."""
    if not (0.01 <= val <= 0.99):
        raise ValueError(f"{name} must be between 0.01 and 0.99 (got {val}); never predict 0 or 1.")
    return round(val, 4)


def validate_date(date_str: str) -> str:
    """Validate ISO YYYY-MM-DD deadline format."""
    try:
        dt.date.fromisoformat(date_str)
    except ValueError as exc:
        raise ValueError(f"Invalid deadline '{date_str}'; expected YYYY-MM-DD.") from exc
    return date_str


def ensure_ledger(path: pathlib.Path) -> None:
    """Create ledger CSV with header if it does not yet exist."""
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        with path.open("w", encoding="utf-8", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=LEDGER_FIELDS)
            writer.writeheader()


def read_rows(path: pathlib.Path) -> List[dict]:
    """Load all rows from the prediction ledger."""
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def cmd_log(args: argparse.Namespace) -> int:
    """Append a new immutable prediction row to the ledger."""
    ledger = pathlib.Path(args.ledger)
    question = args.question.strip()
    if not question:
        raise ValueError("Question cannot be empty.")
    deadline = validate_date(args.deadline.strip())
    prob = validate_prob(args.prob, "--prob")
    bench_prob_str = ""
    if args.benchmark_prob is not None:
        bench_prob_str = f"{validate_prob(args.benchmark_prob, '--benchmark-prob'):.4f}"

    ensure_ledger(ledger)
    rows = read_rows(ledger)
    next_num = len(rows) + 1
    pred_id = f"GT-{next_num:03d}"
    existing_ids = {r.get("id") for r in rows}
    while pred_id in existing_ids:
        next_num += 1
        pred_id = f"GT-{next_num:03d}"

    now_utc = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    new_row = {
        "id": pred_id,
        "created_utc": now_utc,
        "arena": args.arena.strip(),
        "question": question,
        "deadline_utc": deadline,
        "probability": f"{prob:.4f}",
        "benchmark_source": (args.benchmark_source or "").strip(),
        "benchmark_prob": bench_prob_str,
        "game_type": args.game_type.strip(),
        "key_players": args.players.strip(),
        "tripwires": args.tripwires.strip(),
        "status": "OPEN",
        "actual_outcome": "",
        "brier_score": "",
        "benchmark_brier": "",
        "resolved_utc": "",
        "postmortem_note": "",
    }
    with ledger.open("a", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=LEDGER_FIELDS)
        writer.writerow(new_row)

    print(f"LOGGED {pred_id} | prob={prob:.4f} | deadline={deadline} | arena={new_row['arena']}")
    return 0


def cmd_resolve(args: argparse.Namespace) -> int:
    """Resolve an OPEN prediction once and compute exact Brier score."""
    ledger = pathlib.Path(args.ledger)
    if not ledger.exists():
        raise FileNotFoundError(f"Ledger not found: {ledger}")
    if args.outcome not in (0, 1):
        raise ValueError("--outcome must be 0 or 1.")
    note = args.note.strip()
    if not note:
        raise ValueError("--note postmortem summary cannot be empty.")

    rows = read_rows(ledger)
    target_idx: Optional[int] = None
    for idx, row in enumerate(rows):
        if row.get("id") == args.id.strip():
            target_idx = idx
            break
    if target_idx is None:
        raise KeyError(f"Prediction ID '{args.id}' not found in ledger.")

    row = rows[target_idx]
    if row.get("status") == "RESOLVED":
        raise RuntimeError(
            f"Prediction '{args.id}' is already RESOLVED; past forecasts are immutable."
        )

    prob = float(row["probability"])
    brier = round((prob - args.outcome) ** 2, 4)
    bench_brier_str = ""
    if row.get("benchmark_prob"):
        bprob = float(row["benchmark_prob"])
        bench_brier_str = f"{round((bprob - args.outcome) ** 2, 4):.4f}"

    now_utc = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    # Preserve all original forecast fields verbatim; update only resolution fields
    row["status"] = "RESOLVED"
    row["actual_outcome"] = str(args.outcome)
    row["brier_score"] = f"{brier:.4f}"
    row["benchmark_brier"] = bench_brier_str
    row["resolved_utc"] = now_utc
    row["postmortem_note"] = note

    with ledger.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=LEDGER_FIELDS)
        writer.writeheader()
        writer.writerows(rows)

    print(f"RESOLVED {args.id} | outcome={args.outcome} | brier={brier:.4f}" + (
        f" | benchmark_brier={bench_brier_str}" if bench_brier_str else ""
    ))
    return 0


def cmd_scoreboard(args: argparse.Namespace) -> int:
    """Print Brier score calibration, arena breakdown, and market benchmark summary."""
    ledger = pathlib.Path(args.ledger)
    rows = read_rows(ledger)
    if not rows:
        print("Scoreboard: 0 predictions logged yet.")
        return 0

    open_rows = [r for r in rows if r.get("status") != "RESOLVED"]
    res_rows = [r for r in rows if r.get("status") == "RESOLVED"]

    print(f"=== GAME THEORY FORECASTER SCOREBOARD ===")
    print(f"Total: {len(rows)} | Open: {len(open_rows)} | Resolved: {len(res_rows)}")
    if not res_rows:
        print("No resolved predictions yet. Open predictions:")
        for r in open_rows:
            print(f"  - {r['id']} [{r['deadline_utc']}] p={r['probability']} | {r['question']}")
        return 0

    briers = [float(r["brier_score"]) for r in res_rows]
    mean_brier = sum(briers) / len(briers)
    skill_vs_coin = 1.0 - (mean_brier / 0.25)
    print(f"Mean Brier Score:       {mean_brier:.4f} (0.0000 = perfect, 0.2500 = coin flip)")
    print(f"Skill vs. Coin Flip:    {skill_vs_coin * 100:+.1f}%")

    bench_pairs = [
        (float(r["brier_score"]), float(r["benchmark_brier"]))
        for r in res_rows
        if r.get("benchmark_brier")
    ]
    if bench_pairs:
        bot_b = sum(x[0] for x in bench_pairs) / len(bench_pairs)
        mkt_b = sum(x[1] for x in bench_pairs) / len(bench_pairs)
        print(
            f"Head-to-Head vs Market ({len(bench_pairs)} calls): Bot={bot_b:.4f} vs Market={mkt_b:.4f}"
        )

    arenas = sorted({r.get("arena", "unknown") for r in res_rows})
    print("\nBy Arena:")
    for ar in arenas:
        sub = [float(r["brier_score"]) for r in res_rows if r.get("arena") == ar]
        print(f"  - {ar}: n={len(sub)}, mean_brier={sum(sub)/len(sub):.4f}")

    buckets = [(0.0, 0.2), (0.2, 0.4), (0.4, 0.6), (0.6, 0.8), (0.8, 1.01)]
    print("\nCalibration Buckets:")
    for lo, hi in buckets:
        sub = [r for r in res_rows if lo <= float(r["probability"]) < hi]
        if sub:
            avg_p = sum(float(r["probability"]) for r in sub) / len(sub)
            hit = sum(int(r["actual_outcome"]) for r in sub) / len(sub)
            print(f"  - {int(lo*100):>2}%-{min(100,int(hi*100)):<3}%: n={len(sub)}, avg_pred={avg_p:.2f}, actual_rate={hit:.2f}")

    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Game Theory Forecaster CLI Toolkit")
    sub = parser.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("solve2x2", help="Solve a 2x2 bimatrix game")
    s.add_argument("--p1", required=True, help="Player 1 payoffs 'a,b;c,d'")
    s.add_argument("--p2", required=True, help="Player 2 payoffs 'e,f;g,h'")
    s.add_argument("--rlabels", default="", help="Row labels 'R1,R2'")
    s.add_argument("--clabels", default="", help="Col labels 'C1,C2'")

    l = sub.add_parser("log", help="Append a new prediction to the immutable ledger")
    l.add_argument("--ledger", default=str(DEFAULT_LEDGER))
    l.add_argument("--arena", required=True)
    l.add_argument("--question", required=True)
    l.add_argument("--deadline", required=True, help="YYYY-MM-DD")
    l.add_argument("--prob", required=True, type=float)
    l.add_argument("--game-type", required=True)
    l.add_argument("--players", required=True)
    l.add_argument("--tripwires", required=True)
    l.add_argument("--benchmark-source", default="")
    l.add_argument("--benchmark-prob", type=float, default=None)

    r = sub.add_parser("resolve", help="Resolve an OPEN prediction")
    r.add_argument("--ledger", default=str(DEFAULT_LEDGER))
    r.add_argument("--id", required=True)
    r.add_argument("--outcome", required=True, type=int, choices=[0, 1])
    r.add_argument("--note", required=True)

    b = sub.add_parser("scoreboard", help="Print Brier score & calibration summary")
    b.add_argument("--ledger", default=str(DEFAULT_LEDGER))

    return parser


def main() -> int:
    parser = build_parser()
    # Normalize --p1 / --p2 so matrices starting with '-' (e.g. "-1,-3;0,-2") aren't treated as flags
    argv = sys.argv[1:]
    norm_argv: List[str] = []
    idx = 0
    while idx < len(argv):
        if argv[idx] in ("--p1", "--p2") and idx + 1 < len(argv):
            norm_argv.append(f"{argv[idx]}={argv[idx + 1]}")
            idx += 2
        else:
            norm_argv.append(argv[idx])
            idx += 1
    args = parser.parse_args(norm_argv)
    try:
        if args.cmd == "solve2x2":
            p1 = parse_matrix(args.p1)
            p2 = parse_matrix(args.p2)
            rl = parse_labels(args.rlabels, ("R1", "R2"))
            cl = parse_labels(args.clabels, ("C1", "C2"))
            return solve_2x2(p1, p2, rl, cl)
        if args.cmd == "log":
            return cmd_log(args)
        if args.cmd == "resolve":
            return cmd_resolve(args)
        if args.cmd == "scoreboard":
            return cmd_scoreboard(args)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
