from docling.document_converter import DocumentConverter


def main():
    # インスタンス作成
    converter = DocumentConverter()

    # PDFを変換
    doc = converter.convert("/content/attention.pdf")

    # Markdown形式で出力
    markdown_output = doc.document.export_to_markdown()

    # 表示
    print(markdown_output[:30000])


if __name__ == "__main__":
    main()
