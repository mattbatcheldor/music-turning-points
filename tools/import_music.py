"""Import only the Music pillar into a private production workspace."""
import argparse
import csv
import hashlib
import io
import json
import re
from pathlib import Path
from zipfile import ZipFile

def rows(raw):
    return list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))

if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("zip", type=Path)
    cli.add_argument("private_output", type=Path)
    args = cli.parse_args()
    out = args.private_output
    out.mkdir(parents=True, exist_ok=True)
    with ZipFile(args.zip) as archive:
        raw = archive.read("music-turning-points.csv")
        records = rows(raw)
        ids = {r["id"] for r in records}
        assert len(records) == len(ids) == 100
        assert {r["edition"] for r in records} == {f"{n:02}" for n in range(1,11)}
        assert all(r["pillar"] == "Music" for r in records)
        (out/"music-turning-points.csv").write_bytes(raw)
        (out/"records.json").write_text(json.dumps(records,ensure_ascii=False,indent=2))
        for table in ["source-claim-ledger","source-register","conflict-resolutions"]:
            subset = [r for r in rows(archive.read(table+".csv")) if any(ids.intersection(re.findall(r"MUS-\d{3}", v or "")) for v in r.values())]
            (out/(table+".json")).write_text(json.dumps(subset,ensure_ascii=False,indent=2))
        print(len(records),"cases. CSV SHA256",hashlib.sha256(raw).hexdigest())
