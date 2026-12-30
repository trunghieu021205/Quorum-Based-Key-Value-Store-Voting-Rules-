# Gifford quorum validator

For `N` replicas, the validator requires `NR + NW > N` to guarantee read/write overlap and `NW > N/2` so any two write quorums intersect. Read-heavy, balanced, write-heavy, invalid, and crash-availability configurations are included in the console trace.

Run `python quorum.py`. Install pytest using `python -m pip install -r requirements.txt` and run `python -m pytest -q`.
