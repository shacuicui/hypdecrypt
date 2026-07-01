import zipfile
from pathlib import Path


def extract_feapp(feapp_path: Path, password: str, out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(feapp_path) as zf:
        zf.extractall(path=out_dir, pwd=password.encode())
    count = sum(1 for _ in out_dir.rglob("*") if _.is_file())
    print(f"Extracted {count} files to {out_dir}")
