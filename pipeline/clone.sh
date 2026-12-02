#!/usr/bin/env bash
# Step 3b. Run from a conference folder. Shallow-clones every repository in repos/urls.txt into
# repos/<owner>__<repo>/ (1 h timeout each). Git LFS files and submodules are not fetched.
# Already-cloned folders are skipped, so it is safe to rerun.
#   1. First pass, 6 in parallel.
#   2. Repositories that failed for another reason than not existing (dropped connections on large
#      repositories, timeouts) are retried 2 at a time; if that fails too, a partial clone without
#      files over 1 MB and with only the top-level files checked out (--filter=blob:limit=1m --sparse).
# From 2026-12-01 to 12-02 new repositories were not cloned (disk space); since the clones moved to
# /data/ecervera/OSRR (repos/ is a symlink there) they are cloned again by default. NEW_CLONES=0
# ../../pipeline/clone.sh only checks new repositories with `git ls-remote` and logs them not_cloned
# (it exists) or failed, keeping the clones made before.
# Results go to repos/clone_log.tsv (url, folder, result), written at the end from the folders on
# disk: ok (cloned now) | exists (cloned before) | partial (partial clone) | not_cloned | failed. A
# failed clone leaves git's error in repos/<folder>.err.
[ -f curation.py ] && [ -f repos/urls.txt ] || { echo "Run from a conference folder after list_repos.py" >&2; exit 1; }
cd repos
export GIT_LFS_SKIP_SMUDGE=1 GIT_TERMINAL_PROMPT=0 NEW_CLONES=${NEW_CLONES:-1}
export GONE='could not read Username|not found|does not exist|Could not resolve host|certificate'  # not worth a retry

folder() { echo "$(basename "$(dirname "$1")")__$(basename "$1")"; }
# Cloned = has a commit, or git finished cloning (an empty repository has no commit). An interrupted
# clone leaves a .git without either, and is cloned again.
cloned() { [ -f "$1/.git/clone-complete" ] || { [ -d "$1/.git" ] && git -C "$1" rev-parse -q --verify HEAD >/dev/null; }; }
export -f folder cloned

clone_one() {   # $1 url, $2 mode (full|retry)
    url=$1; dir=$(folder "$url")
    cloned "$dir" && return
    if [ "$NEW_CLONES" != 1 ]; then      # only check that it exists
        rm -rf "$dir"
        if timeout 120 git ls-remote "$url" HEAD >/dev/null 2>"$dir.err"; then
            rm -f "$dir.err"; echo not_cloned > "$dir.result"
        fi
        return
    fi
    rm -rf "$dir"
    if timeout 3600 git clone --quiet --depth 1 "$url" "$dir" 2>"$dir.err"; then
        rm -f "$dir.err"; touch "$dir/.git/clone-complete"; echo ok > "$dir.result"; return
    fi
    rm -rf "$dir"
    [ "$2" = retry ] || return
    grep -qiE "$GONE" "$dir.err" && return
    if timeout 3600 git clone --quiet --depth 1 --filter=blob:limit=1m --sparse "$url" "$dir" 2>"$dir.err"; then
        rm -f "$dir.err"; touch "$dir/.git/clone-complete"; echo partial > "$dir.result"
    else
        rm -rf "$dir"
    fi
}
export -f clone_one

URLS=$(grep -v '^\s*$' urls.txt)
[ -z "$URLS" ] && { : > clone_log.tsv; echo "no repositories"; exit 0; }
echo "$URLS" | xargs -P 6 -I{} bash -c 'clone_one "$1" full' _ {}
# Retry what failed, unless git said the repository doesn't exist (or the host is gone).
echo "$URLS" | while read -r u; do
    d=$(folder "$u")
    cloned "$d" && continue
    [ -f "$d.result" ] && continue          # not_cloned
    grep -qiE "$GONE" "$d.err" 2>/dev/null && continue
    echo "$u"
done | xargs -r -P 2 -I{} bash -c 'clone_one "$1" retry' _ {}

: > clone_log.tsv.new
echo "$URLS" | while read -r u; do
    d=$(folder "$u")
    if cloned "$d"; then
        r=$(cat "$d.result" 2>/dev/null || echo exists)
        [ "$r" = exists ] && [ -f "$d/.git/info/sparse-checkout" ] && r=partial
    elif [ "$(cat "$d.result" 2>/dev/null)" = not_cloned ]; then
        r=not_cloned
    else
        r=failed
    fi
    rm -f "$d.result"
    printf '%s\t%s\t%s\n' "$u" "$d" "$r" >> clone_log.tsv.new
done
mv clone_log.tsv.new clone_log.tsv
cut -f3 clone_log.tsv | sort | uniq -c
