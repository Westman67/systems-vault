#!/usr/bin/env bash
# Safe helper to sync Systems Vault project-local skill overrides (.claude/skills/)
# into ~/.config/skillshare/skills/ and run `skillshare sync`.
#
# Dry-run by default. Pass --apply to perform the backup + copy + sync.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CONTENT_ROOT="$(cd "${SCRIPT_DIR}/../../.." && pwd)"
LOCAL_SKILLS="$(cd "${CONTENT_ROOT}/.." && pwd)/.claude/skills"
GLOBAL_SKILLS="${HOME}/.config/skillshare/skills"
BACKUP_DIR="${HOME}/.local/share/vault-skill-backups/$(date +%Y%m%d-%H%M%S)-post-endo"

OVERRIDES=(
  "vault-complete"
  "conditions-mentioned"
  "complete-system"
  "medical-vault-control-center"
  "integrate-photos"
  "exam-study-map"
)

APPLY=false
if [[ "${1:-}" == "--apply" ]]; then
  APPLY=true
fi

echo "Local overrides:  ${LOCAL_SKILLS}"
echo "Global Skillshare: ${GLOBAL_SKILLS}"
echo "Mode: $([[ "${APPLY}" == true ]] && echo "APPLY (backup -> update -> skillshare sync)" || echo "DRY RUN (pass --apply to execute)")"
echo ""

for skill in "${OVERRIDES[@]}"; do
  src="${LOCAL_SKILLS}/${skill}/SKILL.md"
  dst_dir="${GLOBAL_SKILLS}/${skill}"
  dst="${dst_dir}/SKILL.md"

  if [[ ! -f "${src}" ]]; then
    echo "[SKIP] Missing local override: ${src}"
    continue
  fi

  if [[ "${APPLY}" == false ]]; then
    if [[ -f "${dst}" ]]; then
      echo "[DRY RUN] Would backup & update ${dst}"
    else
      echo "[DRY RUN] Would create new global skill ${dst}"
    fi
  else
    mkdir -p "${BACKUP_DIR}"
    if [[ -d "${dst_dir}" ]]; then
      cp -R "${dst_dir}" "${BACKUP_DIR}/${skill}"
    fi
    mkdir -p "${dst_dir}"
    cp "${src}" "${dst}"
    echo "[UPDATED] ${dst} (backup in ${BACKUP_DIR})"
  fi
done

echo ""
if [[ "${APPLY}" == true ]]; then
  if command -v skillshare >/dev/null 2>&1; then
    echo "Running: skillshare sync"
    skillshare sync
  else
    echo "Note: 'skillshare' CLI not on PATH; run 'skillshare sync' manually."
  fi
else
  echo "No files modified. Re-run with --apply to sync these 6 skills into Skillshare."
fi
