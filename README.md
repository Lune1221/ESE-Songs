# ESE genre mirror

[ESE (Every Song Ever)](https://ese.tjadataba.se/ESE/ESE) をジャンル別にダウンロードするための仕組みです。
本体データはこのリポジトリには置かず、GitHub Actions が毎週ジャンルごとに zip 化して **Releases** に載せます。

## ダウンロード
[Releases → latest](../../releases/tag/latest) から欲しいジャンルの `ESE_xx_....zip` を取得。
分割されている場合(`.zip`, `.z01`, `.z02`…)は全パートを同じフォルダに置き、7-Zip で `.zip` を開きます。

## GitHub を使わず直接取りたい場合
```bash
./download_genre.sh "02 Anime"
```

## ジャンル一覧
01 Pop / 02 Anime / 03 Vocaloid / 04 Children and Folk / 05 Variety /
06 Classical / 07 Game Music / 08 Live Festival Mode / 09 Namco Original / 10 Taiko Towers
