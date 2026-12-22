#!/usr/bin/env python3
"""Packs skills/three-small-steps into three-small-steps.zip. The same files always give the same zip."""
import io
import os
import zipfile

ROOT = os.path.dirname(os.path.abspath(__file__))
NAME = "three-small-steps"


def build():
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for folder, folders, files in os.walk(os.path.join(ROOT, "skills", NAME)):
            folders[:] = sorted(f for f in folders if f != "__pycache__")
            for f in sorted(files):
                if f.startswith("."):
                    continue
                path = os.path.join(folder, f)
                info = zipfile.ZipInfo(os.path.relpath(path, os.path.join(ROOT, "skills")).replace(os.sep, "/"))
                info.external_attr = 0o644 << 16
                info.compress_type = zipfile.ZIP_DEFLATED
                with open(path, "rb") as src:
                    z.writestr(info, src.read())
    return out.getvalue()


if __name__ == "__main__":
    with open(os.path.join(ROOT, f"{NAME}.zip"), "wb") as f:
        f.write(build())
