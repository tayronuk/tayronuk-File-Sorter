"""Sort the files in a folder into subfolders by type."""
import argparse
import json
import shutil
import sys
from pathlib import Path

LOG_NAME = ".file-sorter-log.json"
OTHER = "Others"

EXTENSIONS = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".heic"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx", ".csv", ".md"],
    "Videos": [".mp4", ".mkv", ".flv", ".avi", ".mov", ".wmv"],
    "Music": [".mp3", ".wav", ".aac", ".flac"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Executables": [".exe", ".msi", ".bat", ".sh", ".apk", ".iso"],
}

# Half-finished downloads would break if they were moved.
SKIP = {".crdownload", ".part", ".tmp", ".download"}


def category(path):
    for name, extensions in EXTENSIONS.items():
        if path.suffix.lower() in extensions:
            return name
    return OTHER


def free_name(target, taken=()):
    """Return target, or 'name (1).ext' and so on if that name is in use."""
    candidate, number = target, 1
    while candidate.exists() or candidate in taken:
        candidate = target.with_name(f"{target.stem} ({number}){target.suffix}")
        number += 1
    return candidate


def plan(folder):
    moves = []
    taken = set()
    script = Path(__file__).resolve()
    for path in sorted(folder.iterdir()):
        if not path.is_file() or path.name.startswith(".") or path.name == "desktop.ini":
            continue
        if path.suffix.lower() in SKIP or path.resolve() == script:
            continue
        target = free_name(folder / category(path) / path.name, taken)
        taken.add(target)
        moves.append((path, target))
    return moves


def sort_folder(folder):
    done = []
    try:
        for source, target in plan(folder):
            target.parent.mkdir(exist_ok=True)
            try:
                shutil.move(source, target)
            except OSError as error:
                print(f"skipped {source.name}: {error}", file=sys.stderr)
                continue
            done.append([source.name, target.relative_to(folder).as_posix()])
            print(f"{source.name} -> {target.parent.name}/{target.name}")
    finally:
        if done:
            text = json.dumps(done, ensure_ascii=False, indent=1)
            (folder / LOG_NAME).write_text(text, encoding="utf-8")
    return len(done)


def undo(folder):
    log = folder / LOG_NAME
    if not log.exists():
        return 0
    count = 0
    left = []
    for name, moved_to in json.loads(log.read_text(encoding="utf-8")):
        current = folder / moved_to
        if not current.exists():
            print(f"skipped {moved_to}: it is not there any more", file=sys.stderr)
            continue
        try:
            shutil.move(current, free_name(folder / name))
        except OSError as error:
            print(f"skipped {moved_to}: {error}", file=sys.stderr)
            left.append([name, moved_to])
            continue
        count += 1
        try:
            current.parent.rmdir()  # only works when the folder is empty
        except OSError:
            pass
    if left:
        log.write_text(json.dumps(left, ensure_ascii=False, indent=1), encoding="utf-8")
    else:
        log.unlink()
    return count


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", nargs="?", type=Path, default=Path.home() / "Downloads",
                        help="folder to sort (default: your Downloads folder)")
    parser.add_argument("--dry-run", action="store_true", help="show what would move, change nothing")
    parser.add_argument("--undo", action="store_true", help="put the files from the last run back")
    args = parser.parse_args(argv)

    folder = args.folder.expanduser()
    if not folder.is_dir():
        parser.error(f"folder not found: {folder}")

    if args.undo:
        print(f"{undo(folder)} files put back")
    elif args.dry_run:
        moves = plan(folder)
        for source, target in moves:
            print(f"{source.name} -> {target.parent.name}/{target.name}")
        print(f"{len(moves)} files would move, nothing changed")
    else:
        print(f"{sort_folder(folder)} files moved")


if __name__ == "__main__":
    main()
