#!/usr/bin/env bash
# 使い方: ./download_genre.sh "01 Pop" [出力先ディレクトリ]
# ESE 本家から指定ジャンルだけを取得します(GitHub 不要)。要: git, git-lfs
set -euo pipefail
GENRE="${1:?ジャンル名を指定してください 例: \"02 Anime\"}"
DEST="${2:-Songs}"
SRC="https://ese.tjadataba.se/ESE/ESE.git"

git lfs install
GIT_LFS_SKIP_SMUDGE=1 git clone --depth 1 --filter=blob:none --sparse -b master "$SRC" "$DEST"
cd "$DEST"
git sparse-checkout set "$GENRE"
git lfs pull --include="$GENRE/**"
echo "完了: $DEST/$GENRE   (更新は git pull && git lfs pull --include=\"$GENRE/**\")"
