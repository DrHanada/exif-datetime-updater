import os
from datetime import datetime
import tkinter as tk
from tkinter import filedialog

import piexif
from PIL import Image


def clean_exif_dict(exif_dict):
    for ifd in exif_dict:
        if isinstance(exif_dict[ifd], dict):
            keys_to_delete = []
            for tag in exif_dict[ifd]:
                value = exif_dict[ifd][tag]
                if isinstance(value, int) and tag in [41729]:  # ExifVersion
                    exif_dict[ifd][tag] = b"0230"
                elif isinstance(value, int) and not isinstance(tag, int):
                    keys_to_delete.append(tag)
            for tag in keys_to_delete:
                del exif_dict[ifd][tag]
    return exif_dict


def update_exif_datetime_from_filename(folder_path):
    log_lines = []
    fail_count = 0
    success_count = 0

    for filename in os.listdir(folder_path):
        if filename.lower().endswith((".jpg", ".jpeg")) and filename.startswith("IMG_"):
            try:
                name_part = os.path.splitext(filename)[0]
                parts = name_part.split("_")

                if len(parts) != 3:
                    msg = f"[スキップ] フォーマット不正: {filename}"
                    log_lines.append(msg)
                    fail_count += 1
                    continue

                date_str = parts[1]
                time_str = parts[2]

                dt = datetime.strptime(date_str + time_str, "%Y%m%d%H%M%S")
                exif_datetime = dt.strftime("%Y:%m:%d %H:%M:%S")

                file_path = os.path.join(folder_path, filename)

                if not os.path.isfile(file_path):
                    raise FileNotFoundError(f"ファイルが存在しません: {file_path}")

                img = Image.open(file_path)

                exif_data = img.info.get("exif", b"")
                try:
                    exif_dict = piexif.load(exif_data)
                except Exception:
                    exif_dict = {
                        "0th": {},
                        "Exif": {},
                        "GPS": {},
                        "1st": {},
                        "Interop": {},
                        "thumbnail": None,
                    }

                exif_dict = clean_exif_dict(exif_dict)

                exif_dict["Exif"][piexif.ExifIFD.DateTimeOriginal] = exif_datetime.encode()
                exif_dict["Exif"][piexif.ExifIFD.DateTimeDigitized] = exif_datetime.encode()
                exif_dict["0th"][piexif.ImageIFD.DateTime] = exif_datetime.encode()

                exif_bytes = piexif.dump(exif_dict)
                img.save(file_path, exif=exif_bytes)

                success_count += 1

            except Exception as e:
                msg = f"[失敗] {filename} → エラー: {str(e)}"
                log_lines.append(msg)
                fail_count += 1

    if log_lines:
        record_path = os.path.join(folder_path, "_record.txt")
        with open(record_path, "w", encoding="utf-8") as f:
            f.write(f"変更成功ファイル数: {success_count}\n")
            f.write(f"変更失敗ファイル数: {fail_count}\n")
            f.write("処理失敗内容:\n")
            for line in log_lines:
                f.write(line + "\n")
        print(f"失敗記録を保存しました → {record_path}")
    else:
        print(f"全ファイル処理成功（成功数: {success_count}）")


def main():
    root = tk.Tk()
    root.withdraw()
    folder_selected = filedialog.askdirectory(title="JPEGファイルのあるフォルダを選択してください")

    if folder_selected:
        update_exif_datetime_from_filename(folder_selected)
    else:
        print("フォルダが選択されませんでした。")


if __name__ == "__main__":
    main()
