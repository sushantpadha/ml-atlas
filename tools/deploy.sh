#!/bin/sh
set -eu

case "${1-}" in
  --help|-h)
    echo 'Usage: npm run deploy -- [--check]'
    echo 'Run the release checks on clean main. Use --check to stop before dispatch.'
    exit 0
    ;;
  --check|'') ;;
  *) echo 'Usage: npm run deploy -- [--check]' >&2; exit 2 ;;
esac
[ "$#" -le 1 ] || { echo 'Pass at most one option.' >&2; exit 2; }

cd "$(git rev-parse --show-toplevel)"

fail() {
  echo "$*" >&2
  exit 1
}

check_checkout() {
  [ "$(git branch --show-current)" = main ] ||
    fail 'Switch to main before running release checks.'
  [ -z "$(git status --porcelain)" ] ||
    fail 'Commit or stash your changes before running release checks.'
}

check_checkout
checked_sha=$(git rev-parse HEAD)

npm ci
git -c core.hooksPath=.githooks hook run pre-commit
check_checkout
npm run check
npx --no-install tsx --test 'tools/**/*.test.ts'
npm run browser
check_checkout
[ "$(git rev-parse HEAD)" = "$checked_sha" ] ||
  fail 'HEAD changed during release checks. Run the checks again.'

if [ "${1-}" = --check ]; then
  echo "Release checks passed for $checked_sha."
  exit 0
fi

remote_main=$(git ls-remote --exit-code origin refs/heads/main)
remote_sha=$(printf '%s\n' "$remote_main" | cut -f 1)
[ "$remote_sha" = "$checked_sha" ] ||
  fail 'Local main must match origin/main before deployment.'

gh workflow run pages.yml --repo "$(git remote get-url origin)" --ref main \
  --raw-field "checked_sha=$checked_sha"
