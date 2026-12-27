import os
import subprocess
import sys
from pathlib import Path


def test_readme_with_micro_sign_in_ascii_locale(tmp_path):
    root = Path(__file__).resolve().parents[1]
    header = "Länge [µm]\n==========\n\n"
    (tmp_path / "readme_header.rst").write_text(header, encoding="utf-8")

    # Exercise the script with both an ASCII console and a non-UTF-8 locale.
    env = dict(os.environ, LC_ALL="C", PYTHONCOERCECLOCALE="0", PYTHONUTF8="0",
               PYTHONIOENCODING="ascii", PYTHONPATH=str(root), MPLBACKEND="Agg")
    subprocess.run([sys.executable, str(root / "doc_creator" / "doc_creator.py")],
                   cwd=tmp_path, env=env, check=True)

    readme = (tmp_path / "auto_readme.rst").read_text(encoding="utf-8")
    assert readme.startswith(header)
    assert "µm/s" in readme
