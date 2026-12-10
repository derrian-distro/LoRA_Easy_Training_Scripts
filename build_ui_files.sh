#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
UI_DIR="$SCRIPT_DIR/UI"
BUILD_DIR="$SCRIPT_DIR/BuiltUI"

if [[ ! -d "$UI_DIR" ]]; then
    echo "UI source directory not found: $UI_DIR" >&2
    exit 1
fi

run_uic() {
    local input_file="$1"
    local output_file="$2"

    if command -v uv >/dev/null 2>&1; then
        uv run pyside6-uic "$input_file" -o "$output_file"
        return
    fi

    if [[ ! -f "$SCRIPT_DIR/.venv/bin/activate" ]]; then
        echo "Neither uv nor .venv was found. Install uv or create the project virtualenv first." >&2
        exit 1
    fi

    # shellcheck disable=SC1091
    source "$SCRIPT_DIR/.venv/bin/activate"
    pyside6-uic "$input_file" -o "$output_file"
}

mkdir -p "$BUILD_DIR"

converted_count=0
while IFS= read -r -d '' ui_file; do
    relative_path="${ui_file#"$UI_DIR"/}"
    output_file="$BUILD_DIR/${relative_path%.ui}.py"

    mkdir -p "$(dirname "$output_file")"
    echo "Building $relative_path -> ${output_file#"$SCRIPT_DIR"/}"
    run_uic "$ui_file" "$output_file"

    ((converted_count += 1))
done < <(find "$UI_DIR" -type f -name '*.ui' -print0 | sort -z)

echo "Built $converted_count UI file(s) into ${BUILD_DIR#"$SCRIPT_DIR"/}/"
