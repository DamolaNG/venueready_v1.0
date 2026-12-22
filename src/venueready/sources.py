"""The six official Martyn's Law documents that VenueReady reads."""

from pathlib import Path

from pypdf import PdfReader

RAW = Path(__file__).resolve().parents[2] / "data" / "raw"

SOURCES = [
    {"title": "Statutory guidance", "file": "01_statutory_guidance.pdf", "url": "https://assets.publishing.service.gov.uk/media/6a7599ba3a690e9ef0ea6d16/Web_accessible_PDF_-_Terrorism__Protection_of_Premises__Act_2025_Stat_Guidance_CORRECTED.pdf"},
    {"title": "Supplement A: counting people", "file": "02_supplement_a_counting_people.pdf", "url": "https://assets.publishing.service.gov.uk/media/69d7c689eff9f7b7e0b3d26d/Web_accessible_-_Terrorism__Protection_of_Premises__Act_2025_-_Non-statutory_Supplementary_Document_A.pdf"},
    {"title": "Supplement B: scope examples", "file": "03_supplement_b_scope_examples.pdf", "url": "https://assets.publishing.service.gov.uk/media/69d7c6afeff9f7b7e0b3d26e/Web_accessible_-_Terrorism__Protection_of_Premises__Act_2025_-_Non-statutory_Supplementary_Document_B.pdf"},
    {"title": "Supplement C: further resources", "file": "04_supplement_c_further_resources.pdf", "url": "https://assets.publishing.service.gov.uk/media/6a7c836c24cc3b8ca3fd9876/Web_accessible_-_Terrorism__Protection_of_Premises__Act_2025_-_Non-statutory_Supplementary_Document_C_CORRECTED.pdf"},
    {"title": "Notification guidance", "file": "05_notification_guidance.pdf", "url": "https://assets.publishing.service.gov.uk/media/6a54a9302467584757371da1/260703_-_Terrorism__Protection_of_Premises__Act_2025_-_Guidance_-_Notification_Requirement.pdf"},
    {"title": "Principal use guidance", "file": "06_principal_use_guidance.pdf", "url": "https://assets.publishing.service.gov.uk/media/6aa2d1675f6e942efe37f136/GOV.UK_TPOP_Principal_Use_Guidance.pdf"},
]


def page_count(file_name):
    path = RAW / file_name
    if not path.exists():
        return None
    return len(PdfReader(path).pages)


def main():
    for source in SOURCES:
        pages = page_count(source["file"])
        if pages is None:
            print(f"{source['title']}: file missing, run ./scripts/setup.sh")
        else:
            print(f"{source['title']}: {pages} pages")


if __name__ == "__main__":
    main()