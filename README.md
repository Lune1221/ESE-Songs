# ESE-Songs

[![Latest release](https://img.shields.io/github/release-date/Lune1221/ESE-Songs?label=last%20updated)](https://github.com/Lune1221/ESE-Songs/releases/tag/latest)
[![Downloads](https://img.shields.io/github/downloads/Lune1221/ESE-Songs/total?label=downloads)](https://github.com/Lune1221/ESE-Songs/releases/tag/latest)
[![Build](https://img.shields.io/github/actions/workflow/status/Lune1221/ESE-Songs/release-by-genre.yml?label=auto%20update)](https://github.com/Lune1221/ESE-Songs/actions/workflows/release-by-genre.yml)
[![Source](https://img.shields.io/badge/source-ESE-orange)](https://ese.tjadataba.se/ESE/ESE)

[ESE (Every Song Ever)](https://ese.tjadataba.se/ESE/ESE) の楽曲を、**ジャンルごとにまとめてダウンロード**できるようにするためのリポジトリです。
楽曲データそのものはこのリポジトリには置かず、GitHub Actions が ESE から取得して zip にし、**Releases** に載せています。

## ダウンロード

**👉 [Releases / latest](https://github.com/Lune1221/ESE-Songs/releases/tag/latest)**

欲しいジャンルの `ESE_xx_....zip` をダウンロードしてください。

[![01 Pop](https://img.shields.io/badge/01_Pop-download-blue?logo=github)](https://github.com/Lune1221/ESE-Songs/releases/tag/latest)
[![02 Anime](https://img.shields.io/badge/02_Anime-download-blue?logo=github)](https://github.com/Lune1221/ESE-Songs/releases/tag/latest)
[![03 Vocaloid](https://img.shields.io/badge/03_Vocaloid-download-blue?logo=github)](https://github.com/Lune1221/ESE-Songs/releases/tag/latest)
[![04 Children and Folk](https://img.shields.io/badge/04_Children_and_Folk-download-blue?logo=github)](https://github.com/Lune1221/ESE-Songs/releases/tag/latest)
[![05 Variety](https://img.shields.io/badge/05_Variety-download-blue?logo=github)](https://github.com/Lune1221/ESE-Songs/releases/tag/latest)
[![06 Classical](https://img.shields.io/badge/06_Classical-download-blue?logo=github)](https://github.com/Lune1221/ESE-Songs/releases/tag/latest)
[![07 Game Music](https://img.shields.io/badge/07_Game_Music-download-blue?logo=github)](https://github.com/Lune1221/ESE-Songs/releases/tag/latest)
[![08 Live Festival Mode](https://img.shields.io/badge/08_Live_Festival_Mode-download-blue?logo=github)](https://github.com/Lune1221/ESE-Songs/releases/tag/latest)
[![09 Namco Original](https://img.shields.io/badge/09_Namco_Original-download-blue?logo=github)](https://github.com/Lune1221/ESE-Songs/releases/tag/latest)
[![10 Taiko Towers](https://img.shields.io/badge/10_Taiko_Towers-download-blue?logo=github)](https://github.com/Lune1221/ESE-Songs/releases/tag/latest)

| ファイル名 | ジャンル |
|---|---|
| `ESE_01_Pop` | 01 Pop |
| `ESE_02_Anime` | 02 Anime |
| `ESE_03_Vocaloid` | 03 Vocaloid |
| `ESE_04_Children_and_Folk` | 04 Children and Folk |
| `ESE_05_Variety` | 05 Variety |
| `ESE_06_Classical` | 06 Classical |
| `ESE_07_Game_Music` | 07 Game Music |
| `ESE_08_Live_Festival_Mode` | 08 Live Festival Mode |
| `ESE_09_Namco_Original` | 09 Namco Original |
| `ESE_10_Taiko_Towers` | 10 Taiko Towers |

### 分割されている場合
GitHub の制限(1ファイル 2GiB まで)のため、大きいジャンルは `.zip` `.z01` `.z02` … のように分割されます。

1. 同じジャンルのファイルを**すべて同じフォルダ**にダウンロードする
2. **7-Zip** などで `.zip`(拡張子が `.zip` のもの)を開いて展開する

## 曲ごとにダウンロードしたい場合
1曲ずつの zip は [ESE-Songs-Individual](https://github.com/Lune1221/ESE-Songs-Individual) にあります。検索は https://lune1221.github.io/ese.html からできます。

## 自動更新
- 毎日1回、ESE に変更がないかチェックします。
- **変更があったジャンルの zip だけ**を作り直します(例: Namco Original に新曲が入ったら、そのジャンルだけ更新)。
- Release 内の `state_*.json` は更新チェック用の記録(内容の指紋と曲数)です。ダウンロードは不要です。

## iPad / スマホなど、分割 zip を扱えない場合
`ese_dl.py` を使うと、ESE から直接ジャンルを取得できます(Python 3 のみ。iPad なら無料アプリ **a-Shell** で動きます)。

```
python3 ese_dl.py list              # ジャンル一覧
python3 ese_dl.py "09 Namco Original"
```

途中で止まっても、再実行すれば続きから再開します。
ESE の証明書が期限切れのときは、自動で検証をスキップして続行します。

## 手動で更新したいとき
Actions タブ → **Build genre archives** → **Run workflow**
- 「ジャンル」欄に名前(例: `09 Namco Original`)を入れると、そのジャンルを強制的に作り直します。
- 「全ジャンルを強制的に作り直す」にチェックすると、全部作り直します。

## 出典・注意
楽曲・譜面の出典は [ESE (TJADB)](https://ese.tjadataba.se/ESE/ESE) です。権利は各権利者に帰属します。
