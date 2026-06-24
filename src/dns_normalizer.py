#!/usr/bin/env python3
import csv
from pathlib import Path

with Path("data/passive_dns.csv").open(newline="", encoding="utf-8") as handle:
    for row in csv.DictReader(handle):
        if "northstar" in row["name"] or "northstar" in row["value"]:
            print(row)