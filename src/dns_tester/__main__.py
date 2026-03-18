"""CLI interface for DNS Tester."""

import argparse
import asyncio
import sys

from dns_tester.benchmark import benchmark_providers
from dns_tester.output import format_json, format_table, rank_providers
from dns_tester.providers import ALL_PROVIDERS, ProviderName


def parse_args() -> argparse.Namespace:
    """Parse command line arguments.

    Returns:
        Parsed arguments namespace.
    """
    parser = argparse.ArgumentParser(
        prog="dns-tester",
        description="DNS Server Performance Benchmark Tool",
        epilog="Compares DNS providers and identifies the fastest option.",
    )
    parser.add_argument(
        "-q",
        "--queries",
        type=int,
        default=10,
        help="Number of queries per provider (default: 10)",
    )
    parser.add_argument(
        "-c",
        "--concurrency",
        type=int,
        default=5,
        help="Maximum concurrent queries per provider (default: 5)",
    )
    parser.add_argument(
        "-t",
        "--timeout",
        type=float,
        default=5.0,
        help="Query timeout in seconds (default: 5.0)",
    )
    parser.add_argument(
        "-d",
        "--domain",
        type=str,
        default="example.com",
        help="Domain name to query (default: example.com)",
    )
    parser.add_argument(
        "-p",
        "--providers",
        type=str,
        default=",".join(ALL_PROVIDERS.keys()),
        help=f"Comma-separated providers to test: {','.join(ALL_PROVIDERS.keys())} (default: all)",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output results as JSON",
    )
    parser.add_argument(
        "--version",
        action="version",
        version="%(prog)s 0.1.0",
    )
    return parser.parse_args()


def resolve_providers(provider_arg: str) -> list[ProviderName]:
    """Resolve provider argument to list of providers.

    Args:
        provider_arg: Comma-separated provider names.

    Returns:
        List of valid ProviderName values.

    Raises:
        ValueError: If an invalid provider is specified.
    """
    requested = [p.strip().lower() for p in provider_arg.split(",")]
    valid_providers = list(ALL_PROVIDERS.keys())

    invalid = [p for p in requested if p not in valid_providers]
    if invalid:
        raise ValueError(
            f"Invalid providers: {', '.join(invalid)}. "
            f"Valid options: {', '.join(valid_providers)}"
        )

    return requested  # type: ignore[return-value]


def main() -> int:
    """Main entry point.

    Returns:
        Exit code (0 for success, 1 for error).
    """
    args = parse_args()

    try:
        providers_to_test = resolve_providers(args.providers)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1

    providers = [ALL_PROVIDERS[p] for p in providers_to_test]

    print(f"Running benchmark: {args.queries} queries @ {args.domain}")
    print(f"Providers: {', '.join(p.name for p in providers)}")
    print()

    try:
        results = asyncio.run(
            benchmark_providers(
                providers=providers,
                query_name=args.domain,
                num_queries=args.queries,
                concurrency=args.concurrency,
                timeout=args.timeout,
            )
        )
    except Exception as e:
        print(f"Benchmark failed: {e}", file=sys.stderr)
        return 1

    ranked = rank_providers(results)

    if args.json:
        print(format_json(ranked))
    else:
        print(format_table(ranked))

    return 0


if __name__ == "__main__":
    sys.exit(main())
