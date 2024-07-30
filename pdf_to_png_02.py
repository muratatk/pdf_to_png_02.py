#popplerを使用せずPyMuPDF(fitz）を使用する。

import os
import fitz  # PyMuPDF

# PDFファイルがあるディレクトリ
pdf_dir = r'C:\\Users\\knk01040\\Desktop\\新聞記事_2022_10'
# PNGファイルを保存するディレクトリ
png_dir = r'C:\\Users\\knk01040\\Desktop\\png_新聞記事_2022_10'

# PNGディレクトリが存在しない場合は作成
if not os.path.exists(png_dir):
    os.makedirs(png_dir)

# PDFディレクトリ内のすべてのファイルを検索
for pdf_file in os.listdir(pdf_dir):
    if pdf_file.endswith('.pdf'):
        # PDFファイルのフルパス
        pdf_path = os.path.join(pdf_dir, pdf_file)

        # PDFを開く
        pdf_document = fitz.open(pdf_path)

        # 各ページを個別のPNGファイルとして保存
        for page_num in range(len(pdf_document)):
            # ページを取得
            page = pdf_document.load_page(page_num)
            # イメージとしてレンダリング
            pix = page.get_pixmap()
            # PNGファイル名（元のPDF名にページ番号を追加）
            png_file = f"{os.path.splitext(pdf_file)[0]}_page_{page_num + 1}.png"
            # PNGファイルのフルパス
            png_path = os.path.join(png_dir, png_file)
            # PNGとして保存
            pix.save(png_path)