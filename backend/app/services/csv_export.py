"""Helpers for CSV files that people open in Excel."""

# Excel only reads a UTF-8 file as UTF-8 when it starts with a byte order mark (otherwise Arabic text turns into
# symbols), and it splits the columns with the list separator of the computer's regional settings (often ";"),
# which puts every column of a comma separated file into one cell. The "sep=," line pins the separator.
EXCEL_PREFIX = "﻿sep=,\r\n"


def excel_csv(text: str) -> str:
    return EXCEL_PREFIX + text
