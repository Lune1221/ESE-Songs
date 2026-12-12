#!/usr/bin/env python3
"""ESE のジャンルフォルダを1ファイルずつ取得する(標準ライブラリのみ / a-Shell 対応)
使い方:
  python3 ese_dl.py list                 # ジャンル一覧
  python3 ese_dl.py "02 Anime"           # そのジャンルを ./ESE/02 Anime に保存
途中で止まっても、再実行すれば取得済みファイルはスキップして続きから再開します。
"""
import json, os, sys, time, urllib.parse, urllib.request

BASE = "https://ese.tjadataba.se"
REPO = "ESE/ESE"
BRANCH = "master"
OUT = "ESE"
HDR = {"User-Agent": "ese-genre-dl/1.0"}

def get(url, retries=4):
    for i in range(retries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=HDR), timeout=60)
        except Exception as e:
            if i == retries - 1:
                raise
            time.sleep(2 * (i + 1))

def api_list(path):
    q = urllib.parse.quote(path)
    url = f"{BASE}/api/v1/repos/{REPO}/contents/{q}?ref={BRANCH}"
    return json.load(get(url))

def walk(path):
    for e in api_list(path):
        if e["type"] == "dir":
            yield from walk(e["path"])
        elif e["type"] == "file":
            yield e["path"]

def walk_tree(genre):
    """git/trees API で一括取得(ページ分割)。フォルダを1つずつ辿るより圧倒的に速い"""
    sha = None
    for e in api_list(""):
        if e["type"] == "dir" and e["name"] == genre:
            sha = e["sha"]
    if not sha:
        raise RuntimeError("ジャンルが見つかりません: " + genre)
    files, page = [], 1
    while True:
        url = f"{BASE}/api/v1/repos/{REPO}/git/trees/{sha}?recursive=true&per_page=1000&page={page}"
        d = json.load(get(url))
        tree = d.get("tree") or []
        files += [genre + "/" + t["path"] for t in tree if t["type"] == "blob"]
        print(f"  一覧取得中... {len(files)} 件", flush=True)
        if not tree or page * 1000 >= (d.get("total_count") or 0):
            break
        page += 1
    return files

def download(path):
    dest = os.path.join(OUT, path)
    # LFS 実体も返してくれる /media/ を使う
    url = f"{BASE}/{REPO}/media/branch/{BRANCH}/{urllib.parse.quote(path)}"
    r = get(url)
    size = int(r.headers.get("Content-Length") or -1)
    if os.path.exists(dest) and size >= 0 and os.path.getsize(dest) == size:
        r.close()
        return "skip"
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    tmp = dest + ".part"
    with open(tmp, "wb") as f:
        while True:
            chunk = r.read(1 << 20)
            if not chunk:
                break
            f.write(chunk)
    os.replace(tmp, dest)
    return "ok"

def main():
    if len(sys.argv) < 2:
        print(__doc__); return
    if sys.argv[1] == "list":
        for e in api_list(""):
            if e["type"] == "dir":
                print(e["name"])
        return
    genre = sys.argv[1]
    print(f"ファイル一覧を取得中: {genre}")
    try:
        files = walk_tree(genre)
    except Exception as e:
        print(f"一括取得に失敗({e})。フォルダを順に辿る方式に切り替えます", flush=True)
        files = []
        for p in walk(genre):
            files.append(p)
            if len(files) % 50 == 0:
                print(f"  一覧取得中... {len(files)} 件", flush=True)
    print(f"{len(files)} 個のファイル")
    failed = 0
    for i, p in enumerate(files, 1):
        try:
            s = download(p)
        except Exception as e:
            print(f"[{i}/{len(files)}] 失敗: {p} ({e})")
            failed += 1
            continue
        print(f"[{i}/{len(files)}] {s}: {p}")
        time.sleep(0.2)  # サーバーに優しく
    print("完了。失敗があれば、同じコマンドを再実行してください。")
    if failed:
        print(f"失敗: {failed} 件")
        sys.exit(1)

main()
