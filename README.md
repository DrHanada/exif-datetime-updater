# EXIF DateTime Updater

JPEGファイル名に含まれる撮影日時を、EXIFの撮影日時へ設定するPythonツールです。

## 対応ファイル名

`IMG_YYYYMMDDHHMMSS_任意の番号.jpg`

例: `IMG_20241231183045_001.jpg`

このファイル名から、以下のEXIF項目へ `2024:12:31 18:30:45` を設定します。

- `DateTimeOriginal`
- `DateTimeDigitized`
- `Image DateTime`

## 必要環境

- Python 3.8以上
- Tkinter（標準で含まれない場合はOS側で別途インストール）

## インストール

```bash
python -m pip install --upgrade pip
python -m pip install -e .
```

または依存ライブラリのみインストールする場合:

```bash
python -m pip install -r requirements.txt
```

## 使用方法

```bash
exif-datetime-updater
```

または:

```bash
python exif_datetime_updater.py
```

フォルダ選択ダイアログからJPEGファイルを含むフォルダを選択してください。処理内容が失敗した場合は、選択フォルダ内の `_record.txt` に成功数・失敗数・エラー内容を保存します。

## 注意

- 処理前に対象ファイルをバックアップしてください。
- 対応形式はファイル名末尾が `.jpg` または `.jpeg` のファイルです。
- 元のファイル名がこの形式でない場合、または日付形式が不正な場合はスキップします。
- ファイルを上書き保存します。

## バージョン

現在のバージョンは `0.1.0` です。
