# Tayronuk File Sorter

A Python script that sorts the files in a folder into subfolders by type: Images, Documents, Videos, Music, Archives, Executables and Others. Handy for a messy Downloads folder.

## Usage

You only need Python 3.

```bash
git clone https://github.com/tayronuk/tayronuk-File-Sorter.git
cd tayronuk-File-Sorter
python main.py
```

By default it sorts a folder called `example` next to the script and creates it if it isn't there. Put some files in it and run the script again to try it.

To sort your real Downloads folder, change this line in `main.py`:

```python
TARGET_FOLDER = os.path.join(os.path.expanduser("~"), "Downloads")
```

Files are moved, not copied, and there is no undo. Folders inside the target folder are left alone.

To add a file type, edit the `EXTENSIONS` list at the top of `main.py`.

## License

MIT
