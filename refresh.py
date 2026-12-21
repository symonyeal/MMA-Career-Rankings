"""Refresh the ranking snapshot end to end.

Copies the current Greco CSV inputs into data/raw/<date>/, stages every source
into data/snapshots/<date>/, writes the combined fight table, runs the Rust
model (`mma`: ratings, boards, RANKINGS.md, README tables, site data and the
top-100 audit), then updates the dated entry in data/CHANGELOG.md.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
from datetime import date
from pathlib import Path

import pandas as pd

from project_helpers import PROJECT_ROOT

from loaders.career_coverage import require_coverage
from loaders.combined_fights import write_combined_fights
from loaders.ufcstats_loader import (
    GRECO_FILES,
    build_snapshot,
    default_greco_dir,
)
from loaders.datalab_loader import DEFAULT_DATALAB_DIR, build_snapshot as build_datalab_snapshot
from loaders.fightmatrix_loader import build_snapshot as build_fightmatrix_snapshot
from loaders.fightmatrix_profiles import build_public_profile_snapshot
from loaders.odds_ingest_mdabbert import run as ingest_mdabbert_odds
from loaders.pre_unified import stage_pre_unified_scope
from loaders.scope import DEFAULT_PUBLISHED_SCOPE


def _coverage_line(summary: dict) -> str:
    """The per-fighter career-coverage figure, or why there isn't one."""
    if not summary or not summary.get("eligible"):
        return str(summary.get("status", "not measured"))
    return (
        f"{summary['whole_career_merged']:,}/{summary['eligible']:,} eligible fighters "
        f"({summary['whole_career_share']:.1%}) have whole-career rows merged; "
        f"median recorded pre-UFC bouts {summary['median_pre_ufc_bouts_merged']:.0f} merged "
        f"vs {summary['median_pre_ufc_bouts_unmerged']:.0f} unmerged. Run "
        f"build_sherdog_careers.py if the share is low."
    )


def stage_scopes(snapshot_dir: Path) -> dict[str, object]:
    """Write every non-UFC scope artifact the inputs support.

    A scope outside the published one is optional: a failure is reported, not raised. A scope the
    published fit reads (``src/scope.txt``) must stage, or the refresh stops here instead of
    publishing boards built on fewer sources.
    """
    from loaders.majors_scope import stage_majors_scope  # local: pulls bs4

    staged: dict[str, object] = {}
    for name, stage in (("pre_unified", stage_pre_unified_scope),
                        ("majors", stage_majors_scope)):
        try:
            staged[name] = stage(snapshot_dir)
            print(f"[refresh] staged scope {name}: "
                  f"{staged[name].get('rateable_bouts', staged[name].get('bouts'))} bouts")
        except (FileNotFoundError, ValueError) as exc:
            if name in DEFAULT_PUBLISHED_SCOPE.split(","):
                raise
            staged[name] = f"not staged: {type(exc).__name__}: {exc}"
            print(f"[refresh] scope {name} not staged: {exc}")
    return staged


DEFAULT_MDABBERT_CSV = PROJECT_ROOT / "data" / "external" / "api_sources" / "ultimate_ufc_dataset" / "ufc-master.csv"


def copy_raw_inputs(greco_dir: Path, raw_dir: Path) -> None:
    raw_dir.mkdir(parents=True, exist_ok=True)
    for filename in GRECO_FILES.values():
        src = greco_dir / filename
        if not src.exists():
            raise FileNotFoundError(f"missing Greco CSV: {src}")
        dst = raw_dir / filename
        if src.resolve() != dst.resolve():
            shutil.copy2(src, dst)


def previous_snapshot_dir(project_root: Path, snapshot_date: str) -> Path | None:
    snapshots_root = project_root / "data" / "snapshots"
    if not snapshots_root.exists():
        return None
    # Releases are named by date alone. A suffixed folder such as
    # 2026-08-13-fightmatrix-public is a research run, and it sorts after its
    # release, so it must not be read as the previous one.
    candidates = []
    for path in snapshots_root.iterdir():
        if (
            path.is_dir()
            and re.fullmatch(r"\d{4}-\d{2}-\d{2}", path.name)
            and path.name < snapshot_date
            and (path / "ratings_current.parquet").exists()
        ):
            candidates.append(path)
    return max(candidates, key=lambda p: p.name) if candidates else None


def stage_previous_ranks(snapshot: Path, previous: Path | None) -> None:
    """Freeze the last published positions so a rebuild needs only this snapshot."""
    if previous is None:
        return
    ranks = {"snapshot": previous.name}
    for key, board in (("at", "completeness_gated"), ("pr", "prime_elite"), ("cr", "current")):
        ranks[key] = {}
        for gender, suffix in (("M", ""), ("F", "_women")):
            table = pd.read_parquet(previous / f"{board}_board{suffix}.parquet",
                                    columns=["fighter", "status", "rank"])
            ranked = table.loc[table.status == "ranked"].set_index("fighter", verify_integrity=True)
            ranks[key][gender] = ranked["rank"].astype(int).to_dict()
    (snapshot / "previous.json").write_text(json.dumps(ranks, sort_keys=True) + "\n", encoding="utf-8")


def mover_lines(current_path: Path, previous_path: Path | None, limit: int = 10) -> list[str]:
    if previous_path is None:
        return ["- Movers: no previous ratings snapshot found for comparison."]

    current = pd.read_parquet(current_path)[["fighter", "mu_canonical"]]
    previous = pd.read_parquet(previous_path / "ratings_current.parquet")[["fighter", "mu_canonical"]]
    merged = current.merge(previous, on="fighter", suffixes=("_current", "_previous"))
    if merged.empty:
        return ["- Movers: no overlapping fighters found in previous snapshot."]

    merged["delta_mu"] = merged["mu_canonical_current"] - merged["mu_canonical_previous"]
    up = merged.sort_values("delta_mu", ascending=False).head(limit)
    down = merged.sort_values("delta_mu", ascending=True).head(limit)

    lines = [f"- Movers vs {previous_path.name} by mu_canonical:"]
    lines.append("  - Up: " + "; ".join(
        f"{row.fighter} {row.delta_mu:+.1f}" for row in up.itertuples(index=False)
    ))
    lines.append("  - Down: " + "; ".join(
        f"{row.fighter} {row.delta_mu:+.1f}" for row in down.itertuples(index=False)
    ))
    return lines


def _headline_top_line(snapshot_dir: Path, limit: int = 10) -> str:
    """The published men's top ``limit``, read from the board the model wrote."""
    board = pd.read_parquet(snapshot_dir / "completeness_gated_board.parquet")
    ranked = board[board["status"].eq("ranked")].head(limit)
    if ranked.empty:
        return "no fighter cleared the published evidence floor"
    return "; ".join(f"{row.fighter} {row.public_legacy_score:.1f}" for row in ranked.itertuples(index=False))


def append_changelog(project_root: Path, snapshot_date: str, counts: dict[str, int],
                     ratings_summary: dict, coverage: dict, previous_dir: Path | None) -> None:
    changelog = project_root / "data" / "CHANGELOG.md"
    snapshot_dir = project_root / "data" / "snapshots" / snapshot_date
    # The changelog quotes the published board: one gender, the published
    # rating-period floor. A combined men-and-women list is the ranking this
    # project refuses to publish, because no result connects the two groups.
    top_line = _headline_top_line(snapshot_dir)
    combined = json.loads((snapshot_dir / "combined_fights_summary.json").read_text(encoding="utf-8"))
    lines = [
        "",
        f"## {snapshot_date} - Refresh run",
        (f"- Canonical snapshot rebuilt from Greco CSVs: events={counts['events_kept']}, "
         f"fights={counts['fights_kept']}, rounds={counts['rounds_kept']}, "
         f"excluded={counts['excluded_bouts']}."),
        (f"- Staged {combined['rows']:,} rows across {combined['scope']}. "
         f"The published model rated {ratings_summary['rated_bouts']:,} bouts."),
        (f"- Ratings and dominance produced: fighters_rated={ratings_summary['current_fighters']}, "
         f"fighter_event_rows={ratings_summary['history_rows']}, "
         f"events_processed={ratings_summary['events_processed']}."),
        # Per-fighter coverage, not per-promotion. A low-loss Bradley-Terry
        # record has no interior maximum, so its rating grows with how many of
        # the fighter's bouts the corpus holds; a run built on two coverage
        # rules reads the crawl's shape as skill.
        f"- Career coverage: {_coverage_line(coverage)}",
        ("- Streams: canonical binary Glicko-2 comparison + method-aware WHR smoother; "
         "binary WHR remains a research comparison."),
        ("- Public scores: Public Legacy Score (the core board) and fixed 10-year Prime. "
         "Career Skill Mass is the skill diagnostic underneath the board; FightMatrix and the "
         "public anchor lists are sanity checks for top-100 outliers, never tuning targets."),
        "- Audit layers (integrity, dominance, odds, opponent context) do not enter the rating likelihood.",
        f"- Top 10 by Public Legacy Score: {top_line}",
    ]
    lines.extend(mover_lines(snapshot_dir / "ratings_current.parquet", previous_dir))
    content = changelog.read_text(encoding="utf-8")
    block = "\n".join(lines).strip() + "\n"
    section = re.compile(
        rf"(?ms)^## {re.escape(snapshot_date)} - Refresh run\n.*?(?=^## |\Z)"
    )
    if section.search(content):
        content = section.sub(block, content)
    else:
        content = content.rstrip() + "\n\n" + block
    changelog.write_text(content, encoding="utf-8", newline="\n")


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Command-line settings. With no flags, they reproduce the published release.

    The external sources used to be opt-in, so a refresh with no flags rated a
    different corpus from the published one: among other things it lost the 53
    birth dates that only the Fight Matrix profiles carry, and nothing said so.
    """
    parser = argparse.ArgumentParser(description="Stage the sources, run the model, update the changelog.")
    parser.add_argument("--snapshot-date", default=str(date.today()), help="YYYY-MM-DD snapshot label.")  # noqa: DTZ011 - the snapshot label is a local calendar date, not an instant
    parser.add_argument("--project-root", default=str(PROJECT_ROOT), help="Project root path.")
    parser.add_argument("--greco-dir", default=None, help="Path to Greco scrape_ufc_stats CSV directory.")
    parser.add_argument("--include-external", action=argparse.BooleanOptionalAction, default=True,
                        help="Load UFC-DataLab, Fight Matrix and the odds into the snapshot. On by "
                             "default because the published release reads them.")
    parser.add_argument("--include-odds", action="store_true",
                        help="Ingest the mdabbert ufc-master.csv even without --include-external.")
    parser.add_argument("--mdabbert-csv", default=str(DEFAULT_MDABBERT_CSV),
                        help="Path to mdabbert ufc-master.csv (odds lines).")
    parser.add_argument("--refresh-fightmatrix", action="store_true",
                        help="When --include-external is set, re-fetch FightMatrix HTML instead of using cache.")
    parser.add_argument(
        "--include-fightmatrix-profiles",
        action=argparse.BooleanOptionalAction,
        default=None,
        help="Stage the bounded public ranked-cohort profile histories and merge their non-UFC bouts. "
             "Defaults to --include-external: the published fit reads birth dates only they carry.",
    )
    parser.add_argument("--fightmatrix-profile-sleep", type=float, default=1.0)
    parser.add_argument("--fightmatrix-profile-limit", type=int, default=None)
    parser.add_argument(
        "--fightmatrix-insecure",
        action="store_true",
        help="Disable FightMatrix TLS verification only on a managed interception network.",
    )
    args = parser.parse_args(argv)
    if args.include_fightmatrix_profiles is None:
        args.include_fightmatrix_profiles = args.include_external
    if args.include_fightmatrix_profiles and not args.include_external:
        parser.error("--include-fightmatrix-profiles requires --include-external")
    return args


def main() -> None:
    args = parse_args()
    project_root = Path(args.project_root).resolve()
    greco_dir = (
        Path(args.greco_dir).resolve()
        if args.greco_dir
        else default_greco_dir(project_root, args.snapshot_date).resolve()
    )
    snapshot_dir = project_root / "data" / "snapshots" / args.snapshot_date
    raw_dir = project_root / "data" / "raw" / args.snapshot_date
    previous_dir = previous_snapshot_dir(project_root, args.snapshot_date)

    print(f"[refresh] project_root = {project_root}")
    print(f"[refresh] greco_dir    = {greco_dir}")
    print(f"[refresh] raw_dir      = {raw_dir}")
    print(f"[refresh] snapshot_dir = {snapshot_dir}")

    copy_raw_inputs(greco_dir, raw_dir)
    counts, _ = build_snapshot(greco_dir, snapshot_dir)
    stage_previous_ranks(snapshot_dir, previous_dir)
    if args.include_external:
        if DEFAULT_DATALAB_DIR.exists():
            build_datalab_snapshot(DEFAULT_DATALAB_DIR, snapshot_dir)
        else:
            print(f"[refresh] UFC-DataLab checkout not found, skipping: {DEFAULT_DATALAB_DIR}")
        build_fightmatrix_snapshot(
            snapshot_dir=snapshot_dir,
            cache_dir=project_root / "data" / "external" / "fightmatrix" / "html",
            refresh=args.refresh_fightmatrix,
        )
        if args.include_fightmatrix_profiles:
            profile_summary = build_public_profile_snapshot(
                snapshot_dir,
                cache_dir=project_root / "data" / "external" / "fightmatrix" / "profiles",
                refresh=args.refresh_fightmatrix,
                sleep_seconds=args.fightmatrix_profile_sleep,
                verify_tls=not args.fightmatrix_insecure,
                max_profiles=args.fightmatrix_profile_limit,
            )
            print(
                "[refresh] FightMatrix public profiles: "
                f"profiles={profile_summary['profiles_loaded']:,}, "
                f"bouts={profile_summary['unique_public_bouts']:,}, "
                f"rated_crossorg={profile_summary['rated_crossorg_bouts']:,}"
            )
    mdabbert_csv = Path(args.mdabbert_csv).resolve() if args.mdabbert_csv else None
    if args.include_odds or args.include_external:
        if mdabbert_csv and mdabbert_csv.exists():
            odds_info = ingest_mdabbert_odds(snapshot_dir, mdabbert_csv, keep_existing=False)
            print(
                "[refresh] mdabbert odds ingest: "
                f"loaded={odds_info['mdabbert_rows_loaded']:,}, "
                f"joined={odds_info['mdabbert_rows_joined']:,}, "
                f"snapshot odds_lines={odds_info['odds_lines_rows']:,}"
            )
        else:
            raise FileNotFoundError(f"odds source not found: {mdabbert_csv}")
    # Stage every scope the inputs allow; the model selects the published one.
    # Staging is cheap and reversible; rating is the decision.
    stage_scopes(snapshot_dir)
    write_combined_fights(snapshot_dir)
    # The published scope rates whole careers; refuse a corpus that holds them for only some fighters.
    coverage = require_coverage(snapshot_dir, "majors,pre_unified")

    subprocess.run(["cargo", "run", "--release", "--quiet", "--", str(snapshot_dir)], cwd=project_root, check=True)
    ratings_summary = json.loads((snapshot_dir / "rating_run.json").read_text(encoding="utf-8"))
    append_changelog(project_root, args.snapshot_date, counts, ratings_summary, coverage, previous_dir)
    print(f"[refresh] changelog appended: {project_root / 'data' / 'CHANGELOG.md'}")


if __name__ == "__main__":
    main()
