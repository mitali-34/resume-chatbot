import pymupdf

pdf_path = "data/M_Resume.pdf"
markdown_path = "data/M_Resume.md"

document = pymupdf.open(pdf_path)

markdown = ""
for page in document:
    text = page.get_text()
    markdown += text + "\n\n"

document.close()

sections = [
    "Education",
    "Experience",
    "Projects",
    "Technical Skills",
    "Achievements & Certifications"

]

lines = markdown.splitlines()

new_lines = []

for line in lines:
    stripped = line.strip()

    if stripped in sections:
        new_lines.append(f"## {stripped}")
    else:
        new_lines.append(line)

markdown = "\n".join(new_lines)

with open(markdown_path, "w", encoding="utf-8") as file:
        file.write(markdown)


print(f"markdown file : {markdown_path}")