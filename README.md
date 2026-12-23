# Downloads File Sorter

[Türkçe](README.tr.md)

[![tests](https://github.com/tayronuk/downloads-file-sorter/actions/workflows/tests.yml/badge.svg)](https://github.com/tayronuk/downloads-file-sorter/actions/workflows/tests.yml)

Cleans up a messy Downloads folder. It moves files into subfolders by type, shows you the plan first if you want, and can undo the last run. One Python file, nothing to install.

![Preview, sort and undo](docs/demo.png)

## Usage

You need Python 3.9 or newer.

```bash
git clone https://github.com/tayronuk/downloads-file-sorter.git
cd downloads-file-sorter
python main.py --dry-run
```

That only prints what would move. Remove `--dry-run` to sort for real.

| Command | What it does |
|---|---|
| `python main.py` | Sort your Downloads folder |
| `python main.py D:\Stuff` | Sort another folder |
| `python main.py --dry-run` | Show the plan, change nothing |
| `python main.py --undo` | Put the files from the last run back |

## Good to know

- Nothing gets overwritten. If `photo.jpg` is already there, the new one becomes `photo (1).jpg`.
- Folders, hidden files and unfinished downloads stay where they are.
- Undo only remembers the last run. The list is kept in `.file-sorter-log.json` inside the folder.
- To add a file type, edit `EXTENSIONS` at the top of `main.py`.

## License

MIT
