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

## Test

Run `python3 test_cli.py` to check the command line examples.
