from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill


def export_excel_report(records: list[dict], out_path: Path) -> None:
    wb = Workbook()
    ws = wb.active
    ws.title = "Price_Report"
    ws.freeze_panes = "A2"

    headers = ["SKU", "Title", "Current Price", "Target Price", "Deal"]
    ws.append(headers)

    header_fill = PatternFill(start_color="306998", end_color="306998", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF")
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font

    for item in records:
        ws.append(
            [
                item["sku"],
                item["title"],
                float(item["current_price"]),
                float(item["target_price"]),
                "YES" if item["current_price"] <= item["target_price"] else "NO",
            ]
        )

    for row in ws.iter_rows(min_row=2, min_col=3, max_col=4):
        for cell in row:
            cell.number_format = "$#,##0.00"

    ws.column_dimensions["A"].width = 14
    ws.column_dimensions["B"].width = 30
    ws.column_dimensions["C"].width = 16
    ws.column_dimensions["D"].width = 16
    ws.column_dimensions["E"].width = 10
    wb.save(out_path)


if __name__ == "__main__":
    sample = [
        {"sku": "MECH-KB", "title": "Compact Keyboard", "current_price": 82.5, "target_price": 85.0},
        {"sku": "USB-HUB", "title": "USB-C 7-Port Hub", "current_price": 42.0, "target_price": 35.0},
    ]
    dest = Path("./sandbox_report.xlsx")
    export_excel_report(sample, dest)
    print(f"Workbook saved: {dest.name} ({dest.stat().st_size} bytes)")
