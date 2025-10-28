import configparser
from PyPDF2 import PdfReader, PdfWriter

# INIファイル読み込み
config = configparser.ConfigParser()
config.read("config.ini", encoding="utf-8")

input_pdf = config["PDF"]["input"]
output_pdf = config["PDF"]["output"]
title_length = int(config["PDF"].get("title_length", 30))

# PDF読み込みとしおり作成
reader = PdfReader(input_pdf)
writer = PdfWriter()

for page_num, page in enumerate(reader.pages):
    writer.add_page(page)
    text = page.extract_text()
    if text:
        title = text.split("\n")[0][:title_length]
    else:
        title = f"ページ {page_num + 1}"
    writer.add_outline_item(title, page_num)

# 出力
with open(output_pdf, "wb") as f:
    writer.write(f)

print(f"✅ 完了: {output_pdf} にしおりを作成しました。")
