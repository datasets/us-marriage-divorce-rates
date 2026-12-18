#!/bin/sh
# Download the three CDC/NCHS marriage and divorce workbooks into archive/ (frozen snapshot, 2000-2024 edition).
# The file names carry the last year ("-00-24"), so a new edition needs new URLs: see README, Upkeep.
set -eu
cd "$(dirname "$0")/../archive"
UA="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
for f in national-marriage-divorce-rates-00-24.xlsx state-marriage-rates-90-95-00-24.xlsx state-divorce-rates-90-95-00-24.xlsx; do
  curl -sSf -A "$UA" -o "$f" "https://www.cdc.gov/nchs/data/dvs/marriage-divorce/$f"
  sleep 2
done
shasum -a 256 *.xlsx > SHA256SUMS
