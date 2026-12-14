"""Free, fail-closed caller allowlist for the stateless forecast service."""
from __future__ import annotations

import ipaddress
from collections.abc import Iterable


def parse_trusted_cidrs(value: str) -> tuple[ipaddress.IPv4Network | ipaddress.IPv6Network, ...]:
    networks = []
    for item in value.split(","):
        candidate = item.strip()
        if not candidate:
            continue
        networks.append(ipaddress.ip_network(candidate, strict=False))
    if not networks:
        raise ValueError("At least one trusted caller CIDR is required")
    return tuple(networks)


def is_trusted_caller(
    client_host: str,
    trusted_networks: Iterable[ipaddress.IPv4Network | ipaddress.IPv6Network],
) -> bool:
    try:
        address = ipaddress.ip_address(client_host)
    except ValueError:
        return False
    return any(address.version == network.version and address in network for network in trusted_networks)
