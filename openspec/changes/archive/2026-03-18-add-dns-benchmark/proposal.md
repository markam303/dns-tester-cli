# Change: Add DNS Server Performance Benchmark Tool

## Why
Users need to compare DNS providers (Cloudflare, Google, Quad9, OpenDNS) to identify the fastest and most consistent option for their location. Raw latency alone doesn't tell the full story—jitter and consistency matter for real-world DNS performance.

## What Changes
- New CLI tool `dns-tester` as the primary application entry point
- Support for 4 preset DNS providers with their anycast IPs
- Concurrent benchmark execution using Python async
- Metrics collected per provider: latency (avg/median/p95), jitter, consistency (stddev), success rate
- Automatic ranking by lowest average latency with consistency tiebreaker
- Human-readable output with optional JSON export

## Impact
- Affected specs: `dns-benchmark` (new capability)
- Affected code: New module structure under `src/dns_tester/` or `dns_tester/`
- Dependencies: dnspython, async I/O utilities
