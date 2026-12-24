#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CANONICAL_SKILLS_DIR="${AGENT_SKILLS_DIR:-$HOME/.agents/skills}"

echo "==> Installing Gemini Notebook Learning Studio skills into: ${CANONICAL_SKILLS_DIR}"
mkdir -p "${CANONICAL_SKILLS_DIR}"

for skill_name in domain-research-learning-studio frontend-design prompt-optimizer; do
  src="${REPO_DIR}/skills/${skill_name}"
  dest="${CANONICAL_SKILLS_DIR}/${skill_name}"
  if [ ! -d "${src}" ]; then
    echo "ERROR: Missing skill directory ${src}" >&2
    exit 1
  fi
  rm -rf "${dest}"
  cp -R "${src}" "${dest}"
  echo "  [+] Installed ${skill_name} -> ${dest}"
done

chmod +x "${CANONICAL_SKILLS_DIR}/domain-research-learning-studio/scripts/"*.py || true

echo "==> Bootstrapping companion prompt skills & multi-agent symlinks..."
if command -v python3 >/dev/null 2>&1; then
  python3 "${CANONICAL_SKILLS_DIR}/domain-research-learning-studio/scripts/bootstrap_deps.py" \
    --install \
    --skip-auth-check \
    --skills-dir "${CANONICAL_SKILLS_DIR}"
else
  echo "WARNING: python3 not found in PATH; skipped companion skill auto-bootstrap." >&2
fi

echo ""
echo "==> Done! Next step: verify your Gemini Notebook login once with:"
echo "    nlm login --check   (or run 'nlm login' if not yet authenticated)"
