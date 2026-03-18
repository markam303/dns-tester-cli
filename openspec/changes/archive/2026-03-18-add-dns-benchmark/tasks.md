## 1. Project Setup
- [ ] 1.1 Set up uv project structure (pyproject.toml)
- [ ] 1.2 Add dnspython dependency
- [ ] 1.3 Configure black + isort (pyproject.toml)

## 2. Core Benchmark Logic
- [ ] 2.1 Create DNS provider configuration (Cloudflare, Google, Quad9, OpenDNS)
- [ ] 2.2 Implement async DNS query function
- [ ] 2.3 Build concurrent benchmark runner (N queries per provider)
- [ ] 2.4 Calculate metrics: latency avg/median/p95, jitter, stddev, success rate

## 3. Ranking Algorithm
- [ ] 3.1 Implement primary sort: lowest average latency
- [ ] 3.2 Implement tiebreaker: consistency (lower stddev = better)
- [ ] 3.3 Generate ranked results with winner selection

## 4. CLI Interface
- [ ] 4.1 Create CLI using argparse/click
- [ ] 4.2 Add flags: --queries, --timeout, --output (json/text), --providers
- [ ] 4.3 Format output: table view with winner highlighted

## 5. Testing
- [ ] 5.1 Write unit tests for metrics calculations
- [ ] 5.2 Write integration test for CLI
- [ ] 5.3 Achieve 90%+ coverage

## 6. Documentation
- [ ] 6.1 Add README with usage examples
- [ ] 6.2 Document --help output
