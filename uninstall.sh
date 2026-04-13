#!/usr/bin/env bash
set -euo pipefail

INSTALL_DIR="${HOME}/.scaffolds/ios-app-scaffold"
SHELL_RC="${HOME}/.zshrc"
START_MARK="# >>> ios-app-scaffold >>>"
END_MARK="# <<< ios-app-scaffold <<<"

if [ -f "${SHELL_RC}" ]; then
  TMP_FILE="$(mktemp)"
  awk -v s="${START_MARK}" -v e="${END_MARK}" '
  BEGIN { skip = 0 }
  $0 == s { skip = 1; next }
  $0 == e { skip = 0; next }
  skip == 0 { print }
  ' "${SHELL_RC}" > "${TMP_FILE}"
  mv "${TMP_FILE}" "${SHELL_RC}"
fi

if [ -d "${INSTALL_DIR}" ]; then
  rm -rf "${INSTALL_DIR}"
fi

echo "Uninstalled ios-app-scaffold bootstrap."
echo "Reload shell: source ${SHELL_RC}"
