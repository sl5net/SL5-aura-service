
from pathlib import Path
import subprocess
import sys

DIAG_DIR = Path(__file__).resolve().parent

RENAMES = {
    "rule_match_probe.sh": "probe_run_rule_args_and_bg_skeleton.sh",
    "rule_match_probe2.sh": "probe_command_flags_and_xtrace_run_rule.sh",
    "rule_match_probe3.sh": "probe_analyze_xtrace_file_sizes.sh",
    "rule_match_probe4.sh": "probe_git_rules_and_fzf_keybindings.sh",
    "rule_match_probe5.sh": "probe_run_rule_enter_and_extract_example.sh",
    "rule_match_probe6.sh": "probe_preview_rule_extract_mode.sh",
    "rule_match_probe7.sh": "probe_smart_cache_preview_and_command_flags.sh",
    "rule_match_probe9.sh": "probe_active_maps_cache_staleness.sh",
    "rule_match_probe10.sh": "probe_preview_rule_direct_on_git_map.sh",
    "rule_match_probe11.sh": "probe_commit_and_example_writers.sh",
    "rule_match_probe12.sh": "probe_validate_example_and_map_reloader.sh",
    "rule_match_probe13.sh": "probe_validate_map_structure_and_example_order.sh",
}


def is_git_tracked(path: Path) -> bool:
    try:
        res = subprocess.run(
            ["git", "ls-files", "--error-unmatch", str(path)],
            cwd=DIAG_DIR,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=False,
        )
        return res.returncode == 0
    except OSError:
        return False


def main() -> int:
    dry_run = "--dry-run" in sys.argv[1:]
    for old_name, new_name in RENAMES.items():
        src = DIAG_DIR / old_name
        dst = DIAG_DIR / new_name
        if not src.exists():
            print(f"SKIP missing: {old_name}")
            continue
        if dst.exists():
            print(f"SKIP target exists: {new_name}")
            continue
        if dry_run:
            print(f"DRY-RUN: {old_name} -> {new_name}")
            continue
        if is_git_tracked(src):
            subprocess.run(["git", "mv", str(src), str(dst)], cwd=DIAG_DIR, check=True)
        else:
            src.rename(dst)
        print(f"RENAMED: {old_name} -> {new_name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
