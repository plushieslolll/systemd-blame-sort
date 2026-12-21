# systemd-blame-sort

Filter slow systemd units by startup time in milliseconds.

Pipe `systemd-analyze blame`. Unit activations can overlap, so these durations do not add up to boot time.

## Try it

Requires Python 3.10+ with no third-party packages. Run from the downloaded repository.

```sh
python3 systemd-blame-sort.py 500 < example.txt
```

```text
63000 ms c.mount
1320 ms b.service
```

Replace example.txt with your own input or pipe text to the script.

## JSON Lines

Write unit startup times as newline-delimited JSON for use in scripts. The default text output stays unchanged.

```sh
python3 systemd-blame-sort.py --jsonl 500 < example.txt
```

First output record

```json
{"unit": "c.mount", "milliseconds": 63000.0}
```

## Test

Run `python3 test_cli.py` to check the command line examples.

## Input notes

The previous six-significant-digit display rounded 1000001 ms to 1e+06. Durations now display as fixed-point milliseconds with up to three fractional digits.
