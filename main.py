import os

TEXT = """=ARRAYFORMULA(IF(A2:A="","",SUMIF(A2:A,A2:A,B2:B)))
Example (A=name, B=value, C=result):
Ana | 90 | 150
Ana | 60 | 150
Ben | 80 | 80
Cleo | 150 | 150
How it works: Paste once into C2 in Google Sheets. ARRAYFORMULA expands it down the whole column, so you never copy it row by row. For each row, IF returns blank when A is blank, avoiding stray zeros. Otherwise SUMIF scans all of A, finds rows matching this row's name, and sums their B values. So Ana rows show 90+60=150, Ben 80, Cleo 150. Open ranges include new rows automatically.
When to use: When you need a total for each repeating name, person, category or ID, without sorting, deduplicating, or a separate SUMIF per name.
Error checklist: Ranges: A and B must start on the same row or totals shift. Blank rows: keep them truly empty; a space in A counts as a name. Numbers as text: "90" stored as text is ignored; reformat as a number. Locale: where semicolons separate arguments, replace commas in the formula with semicolons."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
