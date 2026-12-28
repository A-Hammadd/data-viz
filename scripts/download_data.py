from __future__ import annotations

import argparse
import urllib.parse
from pathlib import Path
import pooch

ZENODO_RECORD = "25156331"
FILE_TEMPLATE = (
    "On_Time_Reporting_Carrier_On_Time_Performance_(1987_present)_2025_{month}.csv"
)


def zenodo_file_url(record_id: str, file_name: str) -> str:
    encoded = urllib.parse.quote(file_name)
    return f"https://zenodo.org/records/{record_id}/files/{encoded}?download=1"


def download_month(
    month: int,
    record_id: str = ZENODO_RECORD,
    raw_dir: Path = Path("data/raw"),
    known_hash: str | None = None,
) -> Path:
    raw_dir.mkdir(parents=True, exist_ok=True)
    file_name = FILE_TEMPLATE.format(month=month)
    url = zenodo_file_url(record_id, file_name)
    return Path(
        pooch.retrieve(
            url=url,
            known_hash=known_hash,
            fname=file_name,
            path=raw_dir,
            progressbar=True,
        )
    )


def download_all(
    record_id: str = ZENODO_RECORD,
    raw_dir: Path = Path("data/raw"),
    months: range | list[int] = range(1, 13),
) -> dict[int, Path]:
    paths: dict[int, Path] = {}
    for m in months:
        paths[m] = download_month(m, record_id=record_id, raw_dir=raw_dir)
    return paths