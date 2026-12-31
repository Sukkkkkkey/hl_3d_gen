#!/usr/bin/env bash
# Source from the checkout root. Export overrides before sourcing this file.
export MINI3D_HOME="${MINI3D_HOME:-$PWD/.work}"
export CORE="${CORE:-$MINI3D_HOME/data/core-6305b350}"
export D="${D:-$MINI3D_HOME/data/part-005709c8}"
export VOUT="${VOUT:-$MINI3D_HOME/runs/full55}"
export VT="${VT:-$MINI3D_HOME/debug/full55}"
export O="${O:-$MINI3D_HOME/runs}"
mkdir -p "$O" "$VOUT" "$VT" .deps
