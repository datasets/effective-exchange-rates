"""Build monthly effective exchange rates by economy from the Bank for International Settlements.

Source: BIS bulk download of dataflow WS_EER (Effective exchange rates), https://data.bis.org/static/bulk/WS_EER_csv_flat.zip
(one flat CSV, about 300 MB, with daily and monthly, nominal and real, broad and narrow series). The CSV is read
as a stream from the zip and only the monthly series are kept.

Writes data/eer-monthly.csv. Standard library only. Run: python3 scripts/build.py
"""
import csv
import io
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL = "https://data.bis.org/static/bulk/WS_EER_csv_flat.zip"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
TYPE = {"R": "real", "N": "nominal"}
BASKET = {"B": "broad", "N": "narrow"}


def code_label(v):
    """BIS flat files write coded values as 'CODE: Label'."""
    code, _, label = v.partition(": ")
    return code, label


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": UA})
    raw = urllib.request.urlopen(req, timeout=300).read()
    out = []
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        name = next(n for n in z.namelist() if n.endswith(".csv"))
        with z.open(name) as f:
            for r in csv.DictReader(io.TextIOWrapper(f, encoding="utf-8-sig")):
                if not r["FREQ:Frequency"].startswith("M:") or not r["OBS_VALUE:Observation Value"]:
                    continue
                assert r["UNIT_MEASURE:Unit of measure"] in ("", "882: Index, 2020 = 100"), r["UNIT_MEASURE:Unit of measure"]
                iso2, country = code_label(r["REF_AREA:Reference area"])
                out.append([r["TIME_PERIOD:Time period or range"], country, iso2,
                            TYPE[code_label(r["EER_TYPE:Type"])[0]], BASKET[code_label(r["EER_BASKET:Basket"])[0]],
                            r["OBS_VALUE:Observation Value"]])
    out.sort(key=lambda x: (x[1], x[3], x[4], x[0]))
    keys = {(x[0], x[2], x[3], x[4]) for x in out}
    assert len(keys) == len(out) and len(out) > 80000, (len(keys), len(out))
    with open(ROOT / "data" / "eer-monthly.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["month", "country", "iso2", "type", "basket", "index_2020_100"])
        w.writerows(out)
    print(f"{len(out)} rows, {min(k[0] for k in keys)} to {max(k[0] for k in keys)}, {len({k[1] for k in keys})} economies")


if __name__ == "__main__":
    main()
