"""Benchmark ranking and output formatting."""

from typing import Any

from dns_tester.results import ProviderResult


def rank_providers(results: list[ProviderResult]) -> list[ProviderResult]:
    """Rank DNS providers by performance.

    Primary sort: lowest average latency
    Tiebreaker: lowest standard deviation (more consistent)

    Args:
        results: List of ProviderResult objects.

    Returns:
        Sorted list of ProviderResult objects.
    """
    return sorted(
        results,
        key=lambda r: (r.avg_latency_ms, r.stddev_ms),
    )


def get_winner(results: list[ProviderResult]) -> str | None:
    """Get the name of the winning provider.

    Args:
        results: List of ranked ProviderResult objects.

    Returns:
        Name of the fastest provider, or None if no results.
    """
    if not results:
        return None
    return results[0].provider_name


def format_table(results: list[ProviderResult]) -> str:
    """Format results as a human-readable table.

    Args:
        results: List of ProviderResult objects (should be ranked).

    Returns:
        Formatted table string.
    """
    if not results:
        return "No results to display."

    header = f"{'Provider':<12} {'Avg (ms)':<10} {'P95 (ms)':<10} {'Jitter':<10} {'Success':<8}"
    separator = "-" * len(header)

    winner = get_winner(results)

    rows: list[str] = []
    for r in results:
        marker = "*" if r.provider_name == winner else ""
        row = f"{r.provider_name:<12} {r.avg_latency_ms:<10.2f} {r.p95_latency_ms:<10.2f} {r.jitter_ms:<10.2f} {r.success_rate:<7.1f}%{marker}"
        rows.append(row)

    return (
        f"{header}\n{separator}\n" + "\n".join(rows) + f"\n\nWinner: {winner}*"
        if winner
        else ""
    )


def format_json(results: list[ProviderResult]) -> str:
    """Format results as JSON.

    Args:
        results: List of ProviderResult objects.

    Returns:
        JSON string.
    """
    import json

    ranked = rank_providers(rank_providers(results))
    output: dict[str, Any] = {
        "winner": get_winner(ranked),
        "ranked_results": [r.to_dict() for r in ranked],
    }
    return json.dumps(output, indent=2)
