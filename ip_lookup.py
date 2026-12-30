"""IP Address Information Finder

Looks up geolocation and network info (country, city, ISP, ASN, timezone,
etc.) for an IP address, or for your own public IP if none is given, using
the free ip-api.com JSON API (no key required).
"""
import argparse
import ipaddress
import json
import sys
import urllib.request

API_URL = "http://ip-api.com/json/{}?fields=status,message,country,countryCode,region,regionName,city,zip,lat,lon,timezone,isp,org,as,query"


def lookup(ip: str | None) -> dict:
    if ip:
        try:
            # Only a plain address may go into the URL. An IPv6 zone
            # ("fe80::1%anything") can hold any text, so it is refused.
            if "%" in ip:
                raise ValueError
            ip = str(ipaddress.ip_address(ip))
        except ValueError:
            raise RuntimeError("Not a valid IPv4 or IPv6 address") from None
    url = API_URL.format(ip or "")
    try:
        with urllib.request.urlopen(url, timeout=5) as resp:
            data = json.loads(resp.read().decode())
    except (OSError, ValueError) as e:
        raise RuntimeError(f"Network error: {e}")

    if data.get("status") != "success":
        raise RuntimeError(data.get("message", "Lookup failed"))
    return data


def main():
    parser = argparse.ArgumentParser(description="Look up geolocation/network info for an IP address.")
    parser.add_argument("ip", nargs="?", help="IP address to look up (omit for your own public IP)")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    args = parser.parse_args()

    try:
        info = lookup(args.ip)
    except RuntimeError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    if args.json:
        print(json.dumps(info, indent=2))
        return

    labels = [
        ("IP", "query"),
        ("Country", "country"),
        ("Region", "regionName"),
        ("City", "city"),
        ("ZIP", "zip"),
        ("Coordinates", None),
        ("Timezone", "timezone"),
        ("ISP", "isp"),
        ("Organization", "org"),
        ("ASN", "as"),
    ]
    for label, key in labels:
        if key is None:
            print(f"{label:<14}: {info.get('lat')}, {info.get('lon')}")
        else:
            print(f"{label:<14}: {info.get(key)}")


if __name__ == "__main__":
    main()
