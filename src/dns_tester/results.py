"""Benchmark result data structures."""

from dataclasses import dataclass
from typing import Any


@dataclass
class QueryResult:
    """Result of a single DNS query."""

    server: str
    latency_ms: float
    success: bool
    error: str | None = None


@dataclass
class ProviderResult:
    """Aggregated benchmark result for a DNS provider."""

    provider_name: str
    server: str
    query_count: int
    success_count: int
    latencies_ms: list[float]

    @property
    def avg_latency_ms(self) -> float:
        """Calculate average latency."""
        if not self.success_count:
            return 0.0
        return sum(self.latencies_ms) / self.success_count

    @property
    def median_latency_ms(self) -> float:
        """Calculate median latency."""
        if not self.latencies_ms:
            return 0.0
        sorted_latencies = sorted(self.latencies_ms)
        n = len(sorted_latencies)
        mid = n // 2
        if n % 2 == 0:
            return (sorted_latencies[mid - 1] + sorted_latencies[mid]) / 2
        return sorted_latencies[mid]

    @property
    def p95_latency_ms(self) -> float:
        """Calculate 95th percentile latency."""
        if not self.latencies_ms:
            return 0.0
        sorted_latencies = sorted(self.latencies_ms)
        n = len(sorted_latencies)
        idx = (n - 1) * 95 // 100
        return sorted_latencies[idx]

    @property
    def jitter_ms(self) -> float:
        """Calculate jitter (average difference between consecutive query times)."""
        if len(self.latencies_ms) < 2:
            return 0.0
        sorted_latencies = sorted(self.latencies_ms)
        diffs = [
            sorted_latencies[i + 1] - sorted_latencies[i]
            for i in range(len(sorted_latencies) - 1)
        ]
        return sum(diffs) / len(diffs)

    @property
    def stddev_ms(self) -> float:
        """Calculate standard deviation of latencies."""
        if len(self.latencies_ms) < 2:
            return 0.0
        avg = self.avg_latency_ms
        squared_diffs = [(lat - avg) ** 2 for lat in self.latencies_ms]
        return (sum(squared_diffs) / len(squared_diffs)) ** 0.5

    @property
    def success_rate(self) -> float:
        """Calculate success rate as percentage."""
        if self.query_count == 0:
            return 0.0
        return (self.success_count / self.query_count) * 100

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for JSON output."""
        return {
            "provider": self.provider_name,
            "server": self.server,
            "query_count": self.query_count,
            "success_count": self.success_count,
            "success_rate": self.success_rate,
            "latency": {
                "avg_ms": self.avg_latency_ms,
                "median_ms": self.median_latency_ms,
                "p95_ms": self.p95_latency_ms,
            },
            "jitter_ms": self.jitter_ms,
            "consistency_stddev_ms": self.stddev_ms,
        }
