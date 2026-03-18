# dns-benchmark Specification

## Purpose
TBD - created by archiving change add-dns-benchmark. Update Purpose after archive.
## Requirements
### Requirement: DNS Provider Benchmark
The system SHALL benchmark DNS providers by measuring query performance across multiple concurrent requests.

#### Scenario: Benchmark all preset providers
- **WHEN** user runs `dns-tester` with no provider flags
- **THEN** the system queries all 4 preset providers: Cloudflare, Google, Quad9, OpenDNS
- **AND** executes N concurrent queries per provider (default: 10)
- **AND** calculates performance metrics for each provider

#### Scenario: Benchmark specific providers
- **WHEN** user runs `dns-tester --providers cloudflare,google`
- **THEN** only Cloudflare and Google are benchmarked
- **AND** results are ranked among selected providers

---

### Requirement: Performance Metrics
The system SHALL calculate and report the following metrics for each DNS provider.

#### Scenario: Latency metrics calculated
- **WHEN** benchmark completes N queries
- **THEN** system calculates: average latency, median latency, p95 latency (in ms)

#### Scenario: Jitter calculated
- **WHEN** benchmark completes N queries
- **THEN** system calculates jitter as the average difference between consecutive query times

#### Scenario: Consistency metric
- **WHEN** benchmark completes N queries
- **THEN** system calculates standard deviation of latencies
- **AND** lower stddev = higher consistency score

#### Scenario: Success rate
- **WHEN** some DNS queries fail (timeout, NXDOMAIN, etc.)
- **THEN** success rate = successful queries / total queries * 100

---

### Requirement: Provider Ranking
The system SHALL rank DNS providers by performance and identify the winner.

#### Scenario: Winner selected by lowest average latency
- **WHEN** benchmark completes
- **THEN** providers are sorted primarily by average latency (ascending)
- **AND** the provider with lowest average latency is marked as "FASTEST"

#### Scenario: Tiebreaker by consistency
- **WHEN** two providers have identical average latency
- **THEN** the provider with lower standard deviation is ranked higher
- **AND** is considered more consistent

---

### Requirement: Output Formats
The system SHALL display results in human-readable and machine-readable formats.

#### Scenario: Human-readable table output
- **WHEN** user runs `dns-tester` without --json flag
- **THEN** results are displayed as a formatted table
- **AND** columns: Provider, Avg (ms), P95 (ms), Jitter, Success%
- **AND** winner row is highlighted with asterisk

#### Scenario: JSON output for scripting
- **WHEN** user runs `dns-tester --json`
- **THEN** results are output as valid JSON to stdout
- **AND** JSON includes all metrics per provider and ranking order

