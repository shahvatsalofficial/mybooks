from pathlib import Path
import shutil

CATEGORY_MAP = {
    ".pdf": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",
    ".png": "Images",
    ".jpg": "Images",
    ".svg": "Images",
    ".csv": "Data",
    ".json": "Data",
    ".xlsx": "Data",
    ".zip": "Archives",
}


def organize_folder(target_dir: Path, dry_run: bool = True) -> list[str]:
    actions: list[str] = []
    if not target_dir.is_dir():
        raise FileNotFoundError(f"Directory not found: {target_dir}")

    for item in sorted(target_dir.iterdir()):
        if not item.is_file() or item.name.startswith("."):
            continue
        category = CATEGORY_MAP.get(item.suffix.lower(), "Other")
        dest_dir = target_dir / category
        dest_path = dest_dir / item.name
        if dest_path.exists():
            dest_path = dest_dir / f"{item.stem}_copy{item.suffix}"

        actions.append(f"{item.name} -> {category}/{dest_path.name}")
        if not dry_run:
            dest_dir.mkdir(parents=True, exist_ok=True)
            shutil.move(str(item), str(dest_path))
    return actions


if __name__ == "__main__":
    sample = Path("./sandbox_downloads")
    sample.mkdir(exist_ok=True)
    for name in ["invoice.pdf", "prices.csv", "logo.png", "notes.md"]:
        (sample / name).write_text("demo", encoding="utf-8")

    for line in organize_folder(sample, dry_run=False):
        print(f"MOVED: {line}")
