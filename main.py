import pandas as pd
from pypdf import PdfReader, PdfWriter
from pathlib import Path

# 1️⃣ Auto-detect files (Excel and PDF)
excel_file = next(Path(".").glob("*.xlsx"), Path("name_list.xlsx"))
pdf_file = next(Path(".").glob("*.pdf"), Path("document.pdf"))

print(f"📁 Using: Excel='{excel_file.name}', PDF='{pdf_file.name}'")

# 2️⃣ Initialize output folder
output_dir = Path("Split")
output_dir.mkdir(exist_ok=True)

try:
    # 3️⃣ Load Name List
    df = pd.read_excel(excel_file)
    names = df["Name"].dropna().astype(str).tolist()

    # 4️⃣ Load PDF
    reader = PdfReader(pdf_file)
    pages = reader.pages

    print(f"🚀 Splitting {len(names)} pages...")

    # 5️⃣ Split and Save
    for i, name in enumerate(names):
        if i >= len(pages):
            break

        writer = PdfWriter()
        writer.add_page(pages[i])

        # Clean name and save
        clean_name = "".join(c for c in name if c.isalnum() or c in (' ', '_')).strip()
        output_path = output_dir / f"{clean_name}.pdf"
        
        with open(output_path, "wb") as f:
            writer.write(f)
        
        print(f"✅ Saved: {output_path.name}")

    print("\n✨ Done!")

except Exception as e:
    print(f"❌ Error: {e}")
