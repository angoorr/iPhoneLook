"""Install the exact pinned node archives and collect their audited requirements."""
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import re
import shutil
import tomllib
from urllib.request import urlopen
from zipfile import ZipFile

from packaging.requirements import Requirement

ROOT = Path("/opt/ComfyUI/custom_nodes")


def get_archive(pack):
    with urlopen(pack["url"], timeout=90) as response:
        data = response.read()
    if hashlib.sha256(data).hexdigest() != pack["sha256"]:
        raise ValueError(f"{pack['name']}: node archive checksum mismatch")
    return data


def install_packs(packs, root=ROOT, archive=get_archive):
    requirements = set()
    for pack in packs:
        target = root / pack["name"]
        with ZipFile(io.BytesIO(archive(pack))) as zip_file:
            for member in zip_file.infolist():
                parts = PurePosixPath(member.filename).parts
                if not parts or any(p in ("/","..") or ":" in p or chr(92) in p for p in parts):
                    raise ValueError(f"{pack['name']}: unsafe node archive path")
                parts = parts[1:] if pack.get("strip_root") else parts
                if not parts or member.is_dir():
                    continue
                path = target.joinpath(*parts)
                path.parent.mkdir(parents=True, exist_ok=True)
                with zip_file.open(member) as src, path.open("wb") as dst:
                    shutil.copyfileobj(src, dst)
        if not (target/"__init__.py").is_file():
            raise ValueError(f"{pack['name']}: Python node entry point missing")
        txt = target / "requirements.txt"
        if txt.is_file():
            requirements.update(line.strip() for line in txt.read_text(encoding="utf-8-sig").splitlines()
                                if line.strip() and not line.lstrip().startswith("#"))
        pyproject = target / "pyproject.toml"
        if pyproject.is_file():
            requirements.update(tomllib.loads(pyproject.read_text(encoding="utf-8"))["project"].get("dependencies", []))

    # These exact requirements are cv2 consumers. Keep one GUI wheel provider.
    requirements.discard("opencv-python-headless")
    requirements.update({"opencv-python==4.13.0.92", "numpy==2.3.5",
                         "diffusers==0.36.0", "peft==0.18.1"})
    for raw in requirements:
        Requirement(raw)
    # LiteGraph shows required inputs before optional inputs. Without this
    # schema adjustment it loads saved temporal values into color correction
    # and loads the saved "lab" choice into the prepend-frames integer.
    upscaler = root/"seedvr2_videoupscaler/src/interfaces/video_upscaler.py"
    schema = upscaler.read_text(encoding="utf-8")
    before = '                    default="lab",\n'
    after = before+'                    optional=True,\n'
    if schema.count(before) != 1:
        raise ValueError("Revalidate SeedVR2 input ordering for this pinned release")
    upscaler.write_text(schema.replace(before,after,1),encoding="utf-8")
    return sorted(requirements)


if __name__ == "__main__":
    packs = json.loads(Path("/tmp/packs.json").read_text())
    Path("/tmp/pack-requirements.txt").write_text("\n".join(install_packs(packs))+"\n")
