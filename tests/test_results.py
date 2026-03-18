"""Unit tests for result metrics calculations."""


from dns_tester.results import ProviderResult, QueryResult


class TestProviderResultMetrics:
    """Tests for ProviderResult metric calculations."""

    def test_avg_latency_single_query(self):
        """Test average with single successful query."""
        result = ProviderResult(
            provider_name="Test",
            server="1.2.3.4",
            query_count=1,
            success_count=1,
            latencies_ms=[100.0],
        )
        assert result.avg_latency_ms == 100.0

    def test_avg_latency_multiple_queries(self):
        """Test average with multiple successful queries."""
        result = ProviderResult(
            provider_name="Test",
            server="1.2.3.4",
            query_count=3,
            success_count=3,
            latencies_ms=[50.0, 100.0, 150.0],
        )
        assert result.avg_latency_ms == 100.0

    def test_avg_latency_no_successes(self):
        """Test average when all queries fail."""
        result = ProviderResult(
            provider_name="Test",
            server="1.2.3.4",
            query_count=5,
            success_count=0,
            latencies_ms=[],
        )
        assert result.avg_latency_ms == 0.0

    def test_median_latency_odd_count(self):
        """Test median with odd number of latencies."""
        result = ProviderResult(
            provider_name="Test",
            server="1.2.3.4",
            query_count=5,
            success_count=5,
            latencies_ms=[10.0, 20.0, 30.0, 40.0, 50.0],
        )
        assert result.median_latency_ms == 30.0

    def test_median_latency_even_count(self):
        """Test median with even number of latencies."""
        result = ProviderResult(
            provider_name="Test",
            server="1.2.3.4",
            query_count=4,
            success_count=4,
            latencies_ms=[10.0, 20.0, 30.0, 40.0],
        )
        assert result.median_latency_ms == 25.0

    def test_p95_latency(self):
        """Test 95th percentile latency."""
        latencies = [float(i) for i in range(1, 101)]
        result = ProviderResult(
            provider_name="Test",
            server="1.2.3.4",
            query_count=100,
            success_count=100,
            latencies_ms=latencies,
        )
        assert result.p95_latency_ms == 95.0

    def test_success_rate_all_pass(self):
        """Test success rate when all queries succeed."""
        result = ProviderResult(
            provider_name="Test",
            server="1.2.3.4",
            query_count=10,
            success_count=10,
            latencies_ms=[100.0] * 10,
        )
        assert result.success_rate == 100.0

    def test_success_rate_partial(self):
        """Test success rate with partial failures."""
        result = ProviderResult(
            provider_name="Test",
            server="1.2.3.4",
            query_count=10,
            success_count=7,
            latencies_ms=[100.0] * 7,
        )
        assert result.success_rate == 70.0

    def test_success_rate_all_fail(self):
        """Test success rate when all queries fail."""
        result = ProviderResult(
            provider_name="Test",
            server="1.2.3.4",
            query_count=5,
            success_count=0,
            latencies_ms=[],
        )
        assert result.success_rate == 0.0

    def test_stddev_single_value(self):
        """Test standard deviation with single value."""
        result = ProviderResult(
            provider_name="Test",
            server="1.2.3.4",
            query_count=1,
            success_count=1,
            latencies_ms=[100.0],
        )
        assert result.stddev_ms == 0.0

    def test_stddev_identical_values(self):
        """Test standard deviation with identical values."""
        result = ProviderResult(
            provider_name="Test",
            server="1.2.3.4",
            query_count=5,
            success_count=5,
            latencies_ms=[100.0, 100.0, 100.0, 100.0, 100.0],
        )
        assert result.stddev_ms == 0.0

    def test_to_dict(self):
        """Test conversion to dictionary."""
        result = ProviderResult(
            provider_name="Cloudflare",
            server="1.1.1.1",
            query_count=10,
            success_count=10,
            latencies_ms=[50.0, 100.0, 150.0],
        )
        data = result.to_dict()
        assert data["provider"] == "Cloudflare"
        assert data["server"] == "1.1.1.1"
        assert data["query_count"] == 10
        assert data["success_count"] == 10
        assert "latency" in data
        assert "avg_ms" in data["latency"]
        assert "jitter_ms" in data
        assert "consistency_stddev_ms" in data


class TestQueryResult:
    """Tests for QueryResult."""

    def test_successful_query(self):
        """Test successful query result."""
        result = QueryResult(
            server="1.1.1.1",
            latency_ms=50.5,
            success=True,
            error=None,
        )
        assert result.success is True
        assert result.error is None
        assert result.latency_ms == 50.5

    def test_failed_query(self):
        """Test failed query result."""
        result = QueryResult(
            server="1.1.1.1",
            latency_ms=5000.0,
            success=False,
            error="timeout",
        )
        assert result.success is False
        assert result.error == "timeout"
