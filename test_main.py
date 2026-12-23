import pytest

import main


def make(folder, *names):
    for name in names:
        (folder / name).write_text(name, encoding="utf-8")


def files(folder):
    return sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file())


def test_sorts_by_type(tmp_path):
    make(tmp_path, "a.JPG", "b.pdf", "c.xyz")
    assert main.sort_folder(tmp_path) == 3
    assert (tmp_path / "Images/a.JPG").exists()
    assert (tmp_path / "Documents/b.pdf").exists()
    assert (tmp_path / "Others/c.xyz").exists()


def test_never_overwrites(tmp_path):
    (tmp_path / "Images").mkdir()
    (tmp_path / "Images/a.jpg").write_text("old")
    make(tmp_path, "a.jpg")
    main.sort_folder(tmp_path)
    assert (tmp_path / "Images/a.jpg").read_text() == "old"
    assert (tmp_path / "Images/a (1).jpg").read_text() == "a.jpg"


def test_undo_restores_everything(tmp_path):
    make(tmp_path, "a.jpg", "ş ğ.pdf")
    before = files(tmp_path)
    main.sort_folder(tmp_path)
    assert main.undo(tmp_path) == 2
    assert files(tmp_path) == before
    assert not (tmp_path / "Images").exists()


def test_dry_run_changes_nothing(tmp_path, capsys):
    make(tmp_path, "a.jpg")
    main.main([str(tmp_path), "--dry-run"])
    assert files(tmp_path) == ["a.jpg"]
    assert "a.jpg -> Images/a.jpg" in capsys.readouterr().out


def test_leaves_folders_and_unfinished_downloads(tmp_path):
    (tmp_path / "stuff").mkdir()
    make(tmp_path / "stuff", "x.jpg")
    make(tmp_path, "movie.mp4.crdownload", ".hidden")
    assert main.sort_folder(tmp_path) == 0


def test_missing_folder(tmp_path):
    with pytest.raises(SystemExit):
        main.main([str(tmp_path / "nope")])
