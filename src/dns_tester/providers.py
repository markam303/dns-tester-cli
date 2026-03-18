"""DNS Provider configurations."""

from dataclasses import dataclass
from typing import Literal


@dataclass(frozen=True)
class DNSProvider:
    """Configuration for a DNS provider."""

    name: str
    servers: tuple[str, ...]
    query_type: str = "A"


CLOUDFLARE: DNSProvider = DNSProvider(
    name="Cloudflare",
    servers=("1.1.1.1", "1.0.0.1"),
    query_type="A",
)

GOOGLE: DNSProvider = DNSProvider(
    name="Google",
    servers=("8.8.8.8", "8.8.4.4"),
    query_type="A",
)

QUAD9: DNSProvider = DNSProvider(
    name="Quad9",
    servers=("9.9.9.9", "149.112.112.112"),
    query_type="A",
)

OPENDNS: DNSProvider = DNSProvider(
    name="OpenDNS",
    servers=("208.67.222.222", "208.67.220.220"),
    query_type="A",
)

ALL_PROVIDERS: dict[str, DNSProvider] = {
    "cloudflare": CLOUDFLARE,
    "google": GOOGLE,
    "quad9": QUAD9,
    "opendns": OPENDNS,
}

ProviderName = Literal["cloudflare", "google", "quad9", "opendns"]
