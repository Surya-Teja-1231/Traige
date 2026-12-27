
from pathlib import Path

from src.pdf_extractor import extract_pdf_text
from src.text_cleaner import clean_text


documents_folder = Path("documents")
output_folder = Path("output")

output_folder.mkdir(exist_ok=True)

pdf_files = sorted(documents_folder.glob("*.pdf"))

print(f"Found {len(pdf_files)} PDF files")


for pdf_file in pdf_files:

    print(f"\nProcessing: {pdf_file.name}")

    pages = extract_pdf_text(str(pdf_file))

    output_file = output_folder / f"{pdf_file.stem}_extracted.txt"

    with open(output_file, "w", encoding="utf-8") as file:

        for page in pages:

            file.write(
                f"\n\n--- PAGE {page['page_number']} ---\n\n"
            )

            if page["needs_ocr"]:
                file.write("[OCR REQUIRED: No extractable text]\n")
                continue

            cleaned_text = clean_text(page["text"])

            file.write(cleaned_text)

    print(f"Pages extracted: {len(pages)}")
    print(f"Pages requiring OCR: {sum(p['needs_ocr'] for p in pages)}")
    print(f"Saved: {output_file}")

print("\nAll documents processed!")
