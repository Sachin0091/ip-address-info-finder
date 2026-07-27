# IP Address Information Finder

A CLI tool that looks up geolocation and network info — country, region,
city, ISP, organization, ASN, timezone, coordinates — for any IP address, or
your own public IP if none is given. Uses the free [ip-api.com](https://ip-api.com)
JSON API (no API key required for non-commercial use).

## Features
- Look up any public IPv4/IPv6 address, or omit it to check your own
- Human-readable table output, or `--json` for raw API output
- Clear error handling for invalid IPs or network failures

## Usage
```bash
python ip_lookup.py                # your own public IP
python ip_lookup.py 8.8.8.8        # Google DNS
python ip_lookup.py 1.1.1.1 --json # raw JSON output
```

## Example
```
$ python ip_lookup.py 8.8.8.8
IP            : 8.8.8.8
Country       : United States
Region        : Virginia
City          : Ashburn
ZIP           : 20149
Coordinates   : 39.03, -77.5
Timezone      : America/New_York
ISP           : Google LLC
Organization  : Google Public DNS
ASN           : AS15169 Google LLC
```

## Notes
- Uses a free, rate-limited public API (ip-api.com) over HTTP. Do not use
  this for high-volume or production lookups — see their terms for limits
  and their paid HTTPS tier.

## Requirements
Python 3.10+, standard library only.
