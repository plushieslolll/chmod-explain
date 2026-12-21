# chmod-explain

Decode Linux octal permissions including setuid setgid and sticky bits.

Pass the mode only. Lowercase s or t includes execute, uppercase S or T indicates the special bit without execute. No files are modified.

## Try it

Requires Python 3.10+ with no third-party packages. Run from the downloaded repository.

```sh
python3 chmod-explain.py 2750
```

```text
rwxr-s---
setgid
```

## JSON Lines

Write octal modes and special bits as newline-delimited JSON for use in scripts. The default text output stays unchanged.

```sh
python3 chmod-explain.py --jsonl 2750
```

First output record

```json
{"mode": "2750", "permissions": "rwxr-s---", "setuid": false, "setgid": true, "sticky": false}
```

## Test

Run `python3 test_cli.py` to check the command line examples.
