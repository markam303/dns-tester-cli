"""Unit tests for output formatting and ranking."""

import pytest

from dns_tester.output import format_json, format_table, get_winner, rank_providers
from dns_tester.results import ProviderResult


@pytest.fixture
def sample_results():
    """Create sample benchmark results for testing."""
    return [
        ProviderResult(
            provider_name="Cloudflare",
            server="1.1.1.1",
            query_count=10,
            success_count=10,
            latencies_ms=[80.0, 85.0, 90.0, 82.0, 88.0, 86.0, 84.0, 89.0, 83.0, 87.0],
        ),
        ProviderResult(
            provider_name="Google",
            server="8.8.8.8",
            query_count=10,
            success_count=10,
            latencies_ms=[70.0, 75.0, 80.0, 72.0, 78.0, 74.0, 71.0, 79.0, 73.0, 76.0],
        ),
        ProviderResult(
            provider_name="Quad9",
            server="9.9.9.9",
            query_count=10,
            success_count=9,
            latencies_ms=[85.0, 90.0, 88.0, 87.0, 86.0, 89.0, 84.0, 91.0, 83.0],
        ),
    ]


class TestRanking:
    """Tests for provider ranking."""

    def test_rank_by_avg_latency(self, sample_results):
        """Test that providers are ranked by average latency."""
        ranked = rank_providers(sample_results)
        assert ranked[0].provider_name == "Google"
        assert ranked[1].provider_name == "Cloudflare"
        assert ranked[2].provider_name == "Quad9"

    def test_tiebreaker_by_stddev(self):
        """Test consistency tiebreaker when avg latency is equal."""
        results = [
            ProviderResult(
                provider_name="Provider A",
                server="1.0.0.1",
                query_count=5,
                success_count=5,
                latencies_ms=[100.0, 100.0, 100.0, 100.0, 100.0],
            ),
            ProviderResult(
                provider_name="Provider B",
                server="2.0.0.2",
                query_count=5,
                success_count=5,
                latencies_ms=[80.0, 120.0, 100.0, 100.0, 100.0],
            ),
        ]
        ranked = rank_providers(results)
        assert ranked[0].provider_name == "Provider A"
        assert ranked[0].stddev_ms == 0.0

    def test_empty_results(self):
        """Test ranking with empty results."""
        ranked = rank_providers([])
        assert ranked == []


class TestGetWinner:
    """Tests for winner selection."""

    def test_get_winner_returns_fastest(self, sample_results):
        """Test that winner is the fastest provider."""
        ranked = rank_providers(sample_results)
        winner = get_winner(ranked)
        assert winner == "Google"

    def test_get_winner_empty(self):
        """Test winner with empty results."""
        winner = get_winner([])
        assert winner is None


class TestOutputFormatting:
    """Tests for output formatting."""

    def test_format_table_contains_all_providers(self, sample_results):
        """Test that table contains all providers."""
        ranked = rank_providers(sample_results)
        table = format_table(ranked)
        assert "Cloudflare" in table
        assert "Google" in table
        assert "Quad9" in table

    def test_format_table_highlights_winner(self, sample_results):
        """Test that winner is marked with asterisk."""
        ranked = rank_providers(sample_results)
        table = format_table(ranked)
        assert "Google*" in table

    def test_format_table_contains_metrics(self, sample_results):
        """Test that table contains latency columns."""
        ranked = rank_providers(sample_results)
        table = format_table(ranked)
        assert "ms" in table

    def test_format_json_is_valid_json(self, sample_results):
        """Test that JSON output is valid."""
        json_output = format_json(sample_results)
        import json

        data = json.loads(json_output)
        assert "winner" in data
        assert "ranked_results" in data
        assert len(data["ranked_results"]) == 3

    def test_format_json_winner_matches_ranking(self, sample_results):
        """Test that JSON winner matches ranking."""
        json_output = format_json(sample_results)
        import json

        data = json.loads(json_output)
        ranked = rank_providers(sample_results)
        assert data["winner"] == ranked[0].provider_name

    def test_format_table_empty(self):
        """Test table formatting with empty results."""
        table = format_table([])
        assert "No results" in table

    def test_format_json_empty(self):
        """Test JSON formatting with empty results."""
        json_output = format_json([])
        import json

        data = json.loads(json_output)
        assert data["winner"] is None
        assert data["ranked_results"] == []
