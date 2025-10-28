# PDF 自動しおり生成ツール

![Python](https://img.shields.io/badge/Python-3.9%2B-informational)
![License: MIT](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/status-stable-brightgreen)

## 概要
PDF の各ページからテキストを抽出し、先頭行をタイトルとして **しおり（ブックマーク）** を自動生成するシンプルなユーティリティです。設定は `config.ini` で管理し、Windows では `start.bat` のダブルクリックで実行できます。

- 先頭行をしおりに採用（抽出不可時は「ページ n」）
- しおりタイトルの最大長を `title_length` で制御
- 入出力パスは `config.ini` から読み込み

## 使いどころ
- 章や節の見出しがページ先頭に配置された報告書、論文、技術文書
- 内製レポートの閲覧性向上、レビュー効率化

---

## 目次
- [動作要件](#動作要件)
- [セットアップ](#セットアップ)
- [クイックスタート](#クイックスタート)
- [設定ファイル仕様（configini）](#設定ファイル仕様configini)
- [処理フロー](#処理フロー)
- [エラーハンドリング](#エラーハンドリング)
- [プロジェクト構成](#プロジェクト構成)
- [今後の拡張予定](#今後の拡張予定)
- [ライセンス](#ライセンス)

---

## 動作要件
- Python 3.9 以上
- pip で `PyPDF2` をインストール可能な環境
- Windows（`start.bat` を利用する場合）／他 OS でも Python 実行で動作

## セットアップ
```bash
# 仮想環境は任意（推奨）
python -m venv .venv
. .venv/Scripts/activate  # Windows PowerShell の例

pip install -r requirements.txt
```
> `requirements.txt` には `PyPDF2` を定義しています。

## クイックスタート
1. `config.ini` の `input` と `output` を対象に合わせて編集します。
2. （Windows）`start.bat` をダブルクリックするか、以下を実行します：
   ```bash
   python bookmark_auto.py
   ```
3. `output` に指定したパスに **しおり付き PDF** が生成されます。

## 設定ファイル仕様（`config.ini`）
```ini
[PDF]
input = ../Input/入力対象.pdf
output = ../Output/出力ファイル.pdf
title_length = 30
```
- **input**: 入力 PDF の相対または絶対パス
- **output**: 出力 PDF の保存先パス
- **title_length**: しおりタイトルの最大文字数（先頭行を超える場合は切り詰め）

## 処理フロー
1. `config.ini` を読み込み
2. 入力 PDF を読み込み
3. 各ページについて：
   - ページを新しい PDF へ追加
   - テキスト抽出 → 先頭行を取得 → `title_length` で切り詰め
   - 先頭行が取得できない場合は `ページ n` を採用
   - `add_outline_item()` でしおりを登録
4. 出力 PDF を保存し、完了メッセージを出力

## エラーハンドリング
| 想定エラー | 主な原因 | 対処 | 
|---|---|---|
| `FileNotFoundError` | 入力 PDF が存在しない | `config.ini` の `input` を修正 |
| `PermissionError` | 出力先に書込権限がない | 保存先ディレクトリの権限を確認 |
| `UnicodeDecodeError` | INI が文字化け | `UTF-8` で保存し直す |

> 画像主体の PDF（テキストが抽出できない）では「ページ n」になります。OCR 拡張は「今後の拡張予定」を参照してください。

## プロジェクト構成
```
.
├─ bookmark_auto.py        # メインスクリプト
├─ config.ini              # 入出力パス / タイトル長
├─ start.bat               # Windows 実行用
├─ requirements.txt        # 依存ライブラリ（PyPDF2）
├─ docs/
│  └─ PDF_bookmark_spec.md # 詳細仕様（本ドキュメントの元資料）
├─ Input/                  # 入力PDF（任意）
└─ Output/                 # 出力PDF（任意）
```

## 今後の拡張予定
- **OCR 対応**：画像 PDF からのテキスト抽出（`pytesseract` 連携）
- **階層しおり**：章・節などを解析し階層化
- **GUI 版**：Tkinter 等でファイル選択 UI を提供

## ライセンス
本リポジトリは MIT ライセンスの下で配布します。詳細は `LICENSE` を参照してください。

---

### 貢献方法（任意）
Issue / Pull Request を歓迎します。Bug 再現手順、期待する動作、環境情報（OS / Python / PyPDF2）をご提示ください。

### 変更履歴（例）
- 2025-10-29: 初版公開
