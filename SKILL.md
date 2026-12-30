---
name: rfakedatafromcsv-maintainer
description: Maintain, debug, package and release rFakeDataFromCsv, the Windows console tool that replays values from FD.csv to a node-object server over HTTP PUT. Use when the user reports problems with this tool or asks to change its behavior, rebuild the exe, or publish a release.
---

# rFakeDataFromCsv — maintenance notes

Single-file Python console app: `rFakeDataFromCsv3_5.py`. The user communicates in Traditional Chinese; reply in the language the user writes in.

## Flow

1. `read_ip_from_config()` reads `config.csv` (column A: host with scheme, port plus optional path, mode, token).
2. `init_from_csv('FD.csv')` reads the interval (row 1), the column count (row 2, never sent) and the data (row 3 onwards: note, uid, values).
3. The main loop calls `call_api_with_single_uid()`, which PUTs all uids to `<host>:<port[/path]>/api/object/insert_value_by_uid/`, then waits on `exit_event` for the interval.
4. `on_press` (a global pynput listener) sets `exit_event` when Q is pressed.

## Rules

- Never print, log or commit the token. `config.csv`, `FD.csv` and the old `.docx` manual (its screenshots show the token) are git-ignored.
- `NoRandom` is a string: `'1'` means rotate columns, anything else means random.
- The port row may or may not end in a slash; keep both working.
- A failed request must not end the loop. The column index still advances, so a failed column is not resent.
- `verify=False` is deliberate (3.5).

## Known limits

- Blank rows, or rows shorter than row 2, raise `IndexError`.
- Values are sent as strings.

## Test

Run against a local mock HTTP server in a temporary folder with its own `config.csv` and `FD.csv`; do not test against the real server without asking. Cover the three port forms, a dropped connection, a non-JSON response, and that the token is absent from the output. When stdout is a file it is block-buffered, so make the output large before killing the exe, or the check sees nothing.

## Release

1. Update `Reversion` and `CHANGELOG.md`.
2. Build: `python -m PyInstaller --onefile --console rFakeDataFromCsv3_5.py`, then test the exe.
3. Zip the exe, `config.example.csv`, `FD.example.csv` and `USER_GUIDE.md` as `rFakeDataFromCsv-vX.Y.Z-win-x64.zip`. Never include `config.csv` or `FD.csv`.
4. Commit, tag `vX.Y.Z`, push, and create the GitHub release with the zip.
