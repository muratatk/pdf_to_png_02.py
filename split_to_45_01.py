import os

# ファイルのパスとフォルダの設定
input_file_path = r"C:\Users\knk01040\Desktop\新聞記事TEXT_DATA\2024_06_新聞記事.txt"
output_folder_path = r"C:\Users\knk01040\Desktop\新聞記事TEXT_DATA\新聞記事TEXT_2024_06_分割"

# フォルダが存在しない場合は作成
if not os.path.exists(output_folder_path):
    os.makedirs(output_folder_path)

# 1ファイルあたりの文字数
chunk_size = 450000

# テキストファイルの読み込み
with open(input_file_path, 'r', encoding='utf-8') as file:
    text = file.read()

# テキストをチャンクに分割
chunks = [text[i:i + chunk_size] for i in range(0, len(text), chunk_size)]

# 分割されたテキストをファイルに書き込む
for i, chunk in enumerate(chunks):
    output_file_path = os.path.join(output_folder_path, f"2024_06_新聞記事_{i+1:02}.txt")
    with open(output_file_path, 'w', encoding='utf-8') as output_file:
        output_file.write(chunk)

print("分割完了")