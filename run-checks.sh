#!/usr/bin/env bash
set -euo pipefail

report=${1:-STATIC_ANALYSIS.md}
printf '## ДЗ 6. Результаты проверок\n' > "$report"
failed=0
run_check() {
    local title=$1 status=0 fence
    shift
    local output
    output=$(mktemp)
    if "$@" > "$output" 2>&1; then
        status=0
    else
        status=$?
        failed=1
    fi
    fence=$(awk '{while (match($0, /`+/)) {if (RLENGTH > max) max=RLENGTH; $0=substr($0, RSTART+RLENGTH)}} END {for (i=0; i<max+3; i++) printf "`"}' "$output")
    {
        printf '\n### %s\n\n' "$title"
        printf 'Команда:'
        printf ' `%s`' "$@"
        printf '\n\nКод возврата: **%s**\n\n%s text\n' "$status" "$fence"
        cat "$output"
        printf '\n%s\n' "$fence"
    } >> "$report"
    cat "$output"
    python -c 'from pathlib import Path; import sys; Path(sys.argv[1]).unlink()' "$output"
}
run_check '1. Black' black --check --diff src tests
run_check '2. Flake8' flake8 src --extend-ignore=CCR001
run_check '3. Когнитивная сложность' flake8 src --select=CCR001 --max-cognitive-complexity=7
run_check '4. Pyrefly' pyrefly check --config pyrefly.toml
vulture_targets=(src)
if [[ -f vulture_whitelist.py ]]; then
    vulture_targets+=(vulture_whitelist.py)
fi
run_check '5. Vulture' vulture "${vulture_targets[@]}"
run_check '6. Bandit' bandit -r src
run_check '7. Pytest' python -m pytest
exit "$failed"
