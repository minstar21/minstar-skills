"""Build offline starter and complete archives from reviewed Git objects."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import subprocess
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "library/RELEASE.json"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def checksums(files):
    return "".join(f"{digest(files[name])}  {name}\n" for name in sorted(files)
                   if name != "SHA256SUMS").encode()


def snapshot(tree):
    with ZipFile(io.BytesIO(git("archive", "--format=zip", tree))) as z:
        return {p.filename: z.read(p) for p in z.infolist() if not p.is_dir()}


def build(folder, label, files):
    path = folder / f"minstar-skills-{label}.zip"
    with ZipFile(path, "x") as z:
        for name in sorted(files):
            z.writestr(ZipInfo(name), files[name], ZIP_DEFLATED, compresslevel=9)
    with ZipFile(path) as z:
        if set(z.namelist()) != files.keys() or any(z.read(n) != files[n] for n in files):
            raise ValueError(f"Archive mismatch: {label}")
    print(f"{path.name}: {len(files)} files, {path.stat().st_size} bytes")
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--refresh", action="store_true", help="refresh two manifests from staged files")
    mode.add_argument("--out", type=Path, help="new folder for archives of HEAD")
    args = parser.parse_args()
    files = snapshot(git("write-tree").decode().strip() if args.refresh else "HEAD")
    release = json.loads(files[MANIFEST])
    paths = {n.removeprefix("library/") for n in files if n.startswith("library/") and n != MANIFEST}
    order = [n for n in release["files"] if n in paths] + sorted(paths - release["files"].keys())
    release["files"] = {n: digest(files["library/" + n]) for n in order}
    if args.refresh:
        files[MANIFEST] = (json.dumps(release, ensure_ascii=False, indent=2) + "\n").encode()
        for name, data in [(MANIFEST, files[MANIFEST]), ("SHA256SUMS", checksums(files))]:
            path = ROOT / name
            if path.is_symlink() or path.read_bytes().replace(b"\r\n", b"\n") != git("show", ":" + name):
                raise ValueError(f"Preserve unstaged changes first: {name}")
        (ROOT / MANIFEST).write_bytes(files[MANIFEST])
        (ROOT / "SHA256SUMS").write_bytes(checksums(files))
        return
    if release != json.loads(files[MANIFEST]) or files["SHA256SUMS"] != checksums(files):
        raise ValueError("Stale manifests in HEAD. Review and refresh before packaging.")
    starter = {n: b for n, b in files.items() if not n.startswith(("snapshot/", "examples/"))
               or Path(n).name.startswith(("LICENSE", "NOTICE"))}
    starter["SHA256SUMS"] = checksums(starter)
    args.out.mkdir(parents=True, exist_ok=False)
    archives = [build(args.out, "start", starter), build(args.out, "public", files)]
    (args.out / "SHA256SUMS").write_bytes(checksums({p.name: p.read_bytes() for p in archives}))


if __name__ == "__main__":
    main()
