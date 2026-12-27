
from pathlib import Path

from src.pdf_extractor import extract_pdf_text
from src.text_cleaner import clean_text


def get_pdf_files(documents_folder="documents"):
    """Find all PDF files in the documents folder."""

    documents_path = Path(documents_folder)

    if not documents_path.exists():
        raise FileNotFoundError(
            f"Documents folder not found: {documents_path}"
        )

    return sorted(documents_path.glob("*.pdf"))


def process_document(pdf_path, output_folder="output"):
    """Extract, clean and save PDF content as Markdown."""

    pdf_path = Path(pdf_path)
    output_path = Path(output_folder)

    output_path.mkdir(parents=True, exist_ok=True)

    pages = extract_pdf_text(str(pdf_path))

    markdown_content = []

    markdown_content.append(f"# {pdf_path.stem}")
    markdown_content.append("")

    for page in pages:

        cleaned_text = clean_text(page["text"])

        markdown_content.append(
            f"## Page {page['page_number']}"
        )

        markdown_content.append("")
        markdown_content.append(cleaned_text)
        markdown_content.append("")

    output_file = output_path / f"{pdf_path.stem}.md"

    output_file.write_text(
        "\n".join(markdown_content),
        encoding="utf-8"
    )

    return output_file


def process_all_documents(
    documents_folder="documents",
    output_folder="output"
):
    """Process every PDF in the documents folder."""

    pdf_files = get_pdf_files(documents_folder)

    if not pdf_files:
        print("No PDF files found.")
        return

    print(f"Found {len(pdf_files)} PDF files.")

    for pdf_file in pdf_files:
        print(f"\nProcessing: {pdf_file.name}")

        output_file = process_document(
            pdf_file,
            output_folder
        )

        print(f"Saved: {output_file}")


def identify_product_line(pdf_path):

    filename = Path(pdf_path).stem.lower()

    product_mapping = {
        "health": "Health Insurance",
        "education": "Education Insurance",
        "motor_vehicle": "Motor Vehicle Insurance",
        "term_life": "Term Life Insurance"
    }

    for keyword, product_name in product_mapping.items():

        if keyword in filename:
            return product_name

    return "General Insurance"


if __name__ == "__main__":
    process_all_documents()
