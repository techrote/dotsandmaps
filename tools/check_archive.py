#!/usr/bin/env python3
"""Validate workshop assets without launching Godot."""
import hashlib
import json
import struct
from pathlib import Path, PurePosixPath
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
INDEX = json.loads((ROOT / "maps/catalog.json").read_text(encoding="utf8"))["maps"]
assert len({(m["family"], m["edition"]) for m in INDEX}) == len(INDEX)
labels = set()
for edition in INDEX:
    archive = ROOT / edition["package"]
    assert hashlib.sha256(archive.read_bytes()).hexdigest() == edition["package_sha256"], archive
    assert (ROOT / edition["preview"]).is_file()
    with ZipFile(archive) as z:
        assert z.testzip() is None and len(z.namelist()) == len(set(z.namelist())), archive
        for name in z.namelist():
            p = PurePosixPath(name)
            assert not p.is_absolute() and ".." not in p.parts and "\\" not in name, name
        assert edition["launcher"] in z.namelist(), archive
        manifest = json.loads(z.read("archive-manifest.json"))
        assert manifest["save_entries"] == edition["save_entries"], archive
        for name, save in edition["save_entries"].items():
            raw = z.read(name)
            assert save["label"] not in labels, save
            labels.add(save["label"])
            assert hashlib.sha256(raw).hexdigest() == save["sha256"], name
            if save["format"] == "CYSSTRAT":
                assert raw[:8] == b"CYSSTRAT"
                version, manifest_size, payload_size = struct.unpack_from("<III", raw, 8)
                assert version == save["version"] and len(raw) == 52 + manifest_size + payload_size
                assert json.loads(raw[52:52 + manifest_size])["scene"]["version"] == version
            else:
                assert json.loads(raw)["version"] == save["version"]
        print(f"OK {edition['title']}: {len(edition['save_entries'])} named save(s)")
print(f"Verified {len(INDEX)} archives and {len(labels)} named save labels; package checks only.")
