import re
from pathlib import Path
from pypdf import PdfReader
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Preformatted

source = Path("01-inputs/chicmic_anonymized.pdf")
output = Path("data/dirty")
output.mkdir(parents=True, exist_ok=True)

text = "\n".join(page.extract_text() or "" for page in PdfReader(source).pages)

variants = {
    "01_missing_ctc.pdf": re.sub(r"CTC:.*(?:\n|$)", "", text, count=1),
    "02_empty_location.pdf": re.sub(r"Location:.*", "Location:", text, count=1),
    "03_changed_ctc_unit.pdf": re.sub(
        r"CTC:.*", "CTC: Rs 2,64,000 - Rs 3,60,000 p.a.", text, count=1
    ),
    "04_split_company_name.pdf": text.replace(
        "ChicMic Studios", "ChicMic Stu\ndios", 1
    ),
    "05_second_role.pdf": text + "\n\nAdditional Job Title: AI Developer\n",
    "06_hinglish_line.pdf": text.replace(
        "Eligible candidate for profile:",
        "Eligible candidate for profile:\nCandidates ko basic HTML aur testing ki knowledge honi chahiye.",
        1
    ),
}

style = ParagraphStyle(
    "DocumentText", fontName="Courier", fontSize=8, leading=11
)

for filename, content in variants.items():
    doc = SimpleDocTemplate(str(output / filename), pagesize=A4)
    doc.build([Preformatted(content, style)])
    print("Created:", filename)

print("\nTotal variants:", len(variants))
