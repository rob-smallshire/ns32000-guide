#!/bin/sh
# Refresh data/ from the projects beside this one: ns32k-research, ns32k-probe and panasm.
set -e
cd "$(dirname "$0")/.."
exec uv run --with-editable ../panasm --with-editable ../ns32k-probe python -m ns32000_guide.refresh "${1:-..}"
