"""Benchmark implementation using synchronous DNS queries with async concurrency."""

import asyncio
import time

import dns.message
import dns.query

from dns_tester.providers import DNSProvider
from dns_tester.results import ProviderResult, QueryResult


def query_dns_sync(
    provider: DNSProvider,
    query_name: str,
    timeout: float,
) -> QueryResult:
    """Perform a single DNS query to a provider.

    Args:
        provider: DNS provider configuration.
        query_name: Domain name to query.
        timeout: Query timeout in seconds.

    Returns:
        QueryResult with latency and status.
    """
    start_time = time.perf_counter()
    try:
        query_message = dns.message.make_query(query_name, provider.query_type)
        dns.query.tcp(query_message, where=provider.servers[0], timeout=timeout)
        elapsed_ms = (time.perf_counter() - start_time) * 1000
        return QueryResult(
            server=provider.servers[0],
            latency_ms=elapsed_ms,
            success=True,
            error=None,
        )
    except Exception as e:
        elapsed_ms = (time.perf_counter() - start_time) * 1000
        error_type = type(e).__name__
        return QueryResult(
            server=provider.servers[0],
            latency_ms=elapsed_ms,
            success=False,
            error=error_type,
        )


async def query_dns(
    provider: DNSProvider,
    query_name: str,
    timeout: float,
) -> QueryResult:
    """Perform a single async DNS query to a provider.

    Args:
        provider: DNS provider configuration.
        query_name: Domain name to query.
        timeout: Query timeout in seconds.

    Returns:
        QueryResult with latency and status.
    """
    return await asyncio.to_thread(query_dns_sync, provider, query_name, timeout)


async def benchmark_provider(
    provider: DNSProvider,
    query_name: str,
    num_queries: int,
    concurrency: int,
    timeout: float,
) -> ProviderResult:
    """Benchmark a single DNS provider with concurrent queries.

    Args:
        provider: DNS provider to benchmark.
        query_name: Domain name to query.
        num_queries: Total number of queries to execute.
        concurrency: Maximum concurrent queries.
        timeout: Query timeout in seconds.

    Returns:
        ProviderResult with aggregated metrics.
    """
    semaphore = asyncio.Semaphore(concurrency)

    async def bounded_query() -> QueryResult:
        async with semaphore:
            return await query_dns(provider, query_name, timeout)

    results: list[QueryResult] = await asyncio.gather(
        *[bounded_query() for _ in range(num_queries)],
        return_exceptions=True,
    )

    valid_results: list[QueryResult] = []
    for r in results:
        if isinstance(r, QueryResult):
            valid_results.append(r)
        elif isinstance(r, Exception):
            valid_results.append(
                QueryResult(
                    server=provider.servers[0],
                    latency_ms=0.0,
                    success=False,
                    error=str(r),
                )
            )

    return ProviderResult(
        provider_name=provider.name,
        server=provider.servers[0],
        query_count=len(valid_results),
        success_count=sum(1 for r in valid_results if r.success),
        latencies_ms=[r.latency_ms for r in valid_results if r.success],
    )


async def benchmark_providers(
    providers: list[DNSProvider],
    query_name: str,
    num_queries: int,
    concurrency: int,
    timeout: float,
) -> list[ProviderResult]:
    """Benchmark multiple DNS providers concurrently.

    Args:
        providers: List of DNS providers to benchmark.
        query_name: Domain name to query.
        num_queries: Number of queries per provider.
        concurrency: Maximum concurrent queries per provider.
        timeout: Query timeout in seconds.

    Returns:
        List of ProviderResult for each provider.
    """
    tasks = [
        benchmark_provider(provider, query_name, num_queries, concurrency, timeout)
        for provider in providers
    ]
    results = await asyncio.gather(*tasks, return_exceptions=True)

    final_results: list[ProviderResult] = []
    for r in results:
        if isinstance(r, ProviderResult):
            final_results.append(r)
    return final_results
