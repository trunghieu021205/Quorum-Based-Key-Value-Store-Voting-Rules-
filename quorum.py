from dataclasses import dataclass


@dataclass(frozen=True)
class QuorumConfig:
    n: int
    nr: int
    nw: int
    crashes: int = 0

    def valid(self):
        return (
            self.n > 0
            and 1 <= self.nr <= self.n
            and 1 <= self.nw <= self.n
            and self.nr + self.nw > self.n
            and self.nw > self.n / 2
        )

    def readable(self):
        return 0 <= self.crashes <= self.n and self.nr <= self.n - self.crashes

    def writable(self):
        return 0 <= self.crashes <= self.n and self.nw <= self.n - self.crashes


def validate(n, nr, nw, crashes=0):
    config = QuorumConfig(n, nr, nw, crashes)
    return config.valid(), {
        "read_available": config.readable(),
        "write_available": config.writable(),
    }


if __name__ == "__main__":
    scenarios = [
        ("Read-heavy", QuorumConfig(5, 2, 4)),
        ("Balanced", QuorumConfig(5, 3, 3)),
        ("Write-heavy", QuorumConfig(5, 4, 4)),
        ("Invalid overlap", QuorumConfig(5, 2, 2)),
        ("Crash-limited", QuorumConfig(5, 3, 3, crashes=3)),
    ]
    for label, config in scenarios:
        print(
            f"{label}: valid={config.valid()}, "
            f"read_available={config.readable()}, write_available={config.writable()}"
        )
