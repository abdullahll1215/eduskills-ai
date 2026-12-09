"""CSV files that open correctly when double-clicked in Excel."""
import csv
import io
from collections.abc import Iterable

# Excel splits a comma separated file with the list separator of the computer's regional settings (often ";"),
# which puts every column into one cell, and a "sep=," line makes it ignore the UTF-8 byte order mark, which
# garbles Arabic. A tab separated file in UTF-16 with a byte order mark is the one CSV form Excel opens with
# both the columns and the Unicode text intact, whatever the regional settings.
MEDIA_TYPE = "text/csv; charset=utf-16"


def excel_csv(rows: Iterable[Iterable[object]]) -> bytes:
    buf = io.StringIO()
    csv.writer(buf, delimiter="\t", lineterminator="\r\n").writerows(rows)
    return "﻿".encode("utf-16-le") + buf.getvalue().encode("utf-16-le")
