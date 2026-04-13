#!/usr/bin/env bash
set -euo pipefail

REPO_URL="${1:-}"
if [ -z "$REPO_URL" ]; then
  cat <<'EOF'
Usage:
  ./install.sh <github_repo_url> [command_name]

Example:
  ./install.sh git@github.com:frank/ios-app-scaffold.git ios-new
EOF
  exit 1
fi

COMMAND_NAME="${2:-ios-new}"
INSTALL_DIR="${HOME}/.scaffolds/ios-app-scaffold"
SHELL_RC="${HOME}/.zshrc"
START_MARK="# >>> ios-app-scaffold >>>"
END_MARK="# <<< ios-app-scaffold <<<"

mkdir -p "${HOME}/.scaffolds"
if [ -d "${INSTALL_DIR}/.git" ]; then
  git -C "${INSTALL_DIR}" remote set-url origin "${REPO_URL}"
  git -C "${INSTALL_DIR}" pull --ff-only
else
  git clone "${REPO_URL}" "${INSTALL_DIR}"
fi

if ! command -v python3 >/dev/null 2>&1; then
  echo "python3 not found. Install Python 3 first."
  exit 1
fi

if ! command -v xcodegen >/dev/null 2>&1; then
  echo "xcodegen not found. Install with: brew install xcodegen"
fi

touch "${SHELL_RC}"
TMP_FILE="$(mktemp)"

awk -v s="${START_MARK}" -v e="${END_MARK}" '
BEGIN { skip = 0 }
$0 == s { skip = 1; next }
$0 == e { skip = 0; next }
skip == 0 { print }
' "${SHELL_RC}" > "${TMP_FILE}"

cat >> "${TMP_FILE}" <<EOF
${START_MARK}
${COMMAND_NAME}() {
  local repo="\$HOME/.scaffolds/ios-app-scaffold"
  if [ -d "\$repo/.git" ]; then
    git -C "\$repo" pull --ff-only >/dev/null 2>&1 || true
  fi
  "\$repo/bin/create_ios_app" "\$@"
}
${END_MARK}
EOF

mv "${TMP_FILE}" "${SHELL_RC}"

echo "Installed."
echo "Command: ${COMMAND_NAME}"
echo "Reload shell: source ${SHELL_RC}"
echo "Try: ${COMMAND_NAME} MyBankApp --bundle-id com.frank.mybankapp"
