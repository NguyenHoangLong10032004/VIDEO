# Nạp môi trường cho kit và bộ test:  source env.sh
_HERE="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" && pwd)"
[[ -f "$_HERE/.venv/bin/activate" ]] && source "$_HERE/.venv/bin/activate"
export KIT="$(cd "$_HERE/../02-kit/aichoceo-kit" && pwd)"
export PYTHONPATH="$KIT${PYTHONPATH:+:$PYTHONPATH}"
unset _HERE
