#!/usr/bin/env bash
# Build the navigation models (.glb) into the app, and the venue components into
# the console (previews and specs into out/ and out/components/).
#
#   ./build.sh                          # every vehicle, into ../app/assets/models
#   ./build.sh matatu bus               # some
#   OUT=../mobile/assets/models ./build.sh
#   RENDER=0 ./build.sh                 # skip the preview renders (faster)
#
#   ./build.sh components               # every venue component, into ../console/public/models/components
#   ./build.sh counter tree             # some (vehicles and components can be mixed)
#   COMPONENTS_OUT=/tmp/c ./build.sh components
#
# Needs the navigo-blender image: docker build -t navigo-blender .
set -euo pipefail
cd "$(dirname "$0")"

IMAGE="${IMAGE:-navigo-blender}"
OUT_DIR="${OUT:-../app/assets/models}"
COMPONENTS_DIR="${COMPONENTS_OUT:-../console/public/models/components}"
mkdir -p "$OUT_DIR" "$COMPONENTS_DIR" out/components
HERE="$(pwd)"
OUT_ABS="$(cd "$OUT_DIR" && pwd)"
COMPONENTS_ABS="$(cd "$COMPONENTS_DIR" && pwd)"
# Docker on Windows (Git Bash) wants C:/… paths and no MSYS path rewriting.
if command -v cygpath >/dev/null 2>&1; then
  HERE="$(cygpath -m "$HERE")"; OUT_ABS="$(cygpath -m "$OUT_ABS")"; COMPONENTS_ABS="$(cygpath -m "$COMPONENTS_ABS")"
  export MSYS_NO_PATHCONV=1
fi

ALL=(matatu bus car boda bicycle train_sgr_loco train_sgr_coach train_commuter ferry plane puck)
COMPONENTS=(column wall glassfront railing planter kiosk mobilemoney counter checkout shelving infodesk vending bin securityarch
            foodcounter cafetable bench seatrow ticketcounter faregate departureboard shelter baymarker
            tree shrub lamppost fence picnictable stall tablestall totem hangingsign)
MODELS=()
for a in "$@"; do
  if [ "$a" = "components" ]; then MODELS+=("${COMPONENTS[@]}"); else MODELS+=("$a"); fi
done
[ ${#MODELS[@]} -eq 0 ] && MODELS=("${ALL[@]}")
EXTRA=()
[ "${RENDER:-1}" = "0" ] && EXTRA+=(--no-render)

for m in "${MODELS[@]}"; do
  # A venue component (components/) goes to the console; a vehicle (models/) to the app.
  if [ -f "components/${m}.py" ]; then
    script="components/${m}.py"; out="$COMPONENTS_ABS"; previews=/work/out/components
  else
    script="models/${m}.py"; out="$OUT_ABS"; previews=/work/out
  fi
  docker run --rm -v "${HERE}:/work" -v "${out}:/out" -w /work "$IMAGE" \
    -P "$script" -- --out /out --previews "$previews" "${EXTRA[@]}" 2>&1 \
    | grep -E "^\[${m}\]|Error|Traceback|WARNING" || true
done
