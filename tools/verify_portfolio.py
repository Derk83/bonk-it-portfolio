#!/usr/bin/env python3
"""Check candidate publication files. This is a guard, not a full secret scanner.

With --tracked, inspect the Git index only; ignored private source files stay local.
Without --tracked, inspect the entire supplied root (useful for isolated fixtures).
No matching credential value is printed. Human screenshot/history review is required.
"""
import argparse
import ipaddress
import pathlib
import re
import subprocess
import sys
import urllib.parse

LAB = ipaddress.ip_network('10.77.50.0/24')
DOCS = [ipaddress.ip_network(x) for x in ('192.0.2.0/24', '198.51.100.0/24', '203.0.113.0/24', '127.0.0.0/8')]
# Reviewed public resolver addresses and exact generic network-policy prefixes.
# This is NOT an allowlist for arbitrary private host addresses with a /suffix.
RESOLVERS = {ipaddress.ip_address(x) for x in ('9.9.9.9', '149.112.112.112')}
POLICY_PREFIXES = {ipaddress.ip_network(x) for x in (
    '0.0.0.0/0', '0.0.0.0/8', '10.0.0.0/8', '100.64.0.0/10',
    '127.0.0.0/8', '169.254.0.0/16', '172.16.0.0/12', '192.0.0.0/24',
    '192.0.2.0/24', '192.88.99.0/24', '192.168.0.0/16', '198.18.0.0/15',
    '198.51.100.0/24', '203.0.113.0/24', '224.0.0.0/4', '240.0.0.0/4',
)}
CREDENTIALS = re.compile(r'-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,}')
IPV4 = re.compile(r'(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?![\d.])')
LIVE_DOMAIN = 'bonk' + 'systems.com'
BAD_EXTENSIONS = {'.pem', '.key', '.pfx', '.p12', '.iso', '.vhd', '.vhdx', '.qcow2', '.evtx', '.log'}


def restricted(path):
    return any(part in {'private', 'raw', 'artifacts', 'secrets'} or part.startswith('private-') or part.startswith('.env') for part in path.parts) or path.suffix.lower() in BAD_EXTENSIONS or 'unattend' in path.name.lower()


def verify(root, paths):
    errors = []
    for relative in paths:
        path = root / relative
        if restricted(relative):
            errors.append(f'{relative}: restricted path')
            continue
        if path.is_symlink():
            errors.append(f'{relative}: symlink not allowed')
            continue
        if not path.is_file():
            errors.append(f'{relative}: missing file')
            continue
        raw = path.read_bytes()
        try:
            text = raw.decode('utf-8')
        except UnicodeDecodeError:
            errors.append(f'{relative}: binary file needs manual review; do not include it in this automatic pass')
            continue
        if CREDENTIALS.search(text):
            errors.append(f'{relative}: credential pattern detected (value withheld)')
        if LIVE_DOMAIN in text.lower():
            errors.append(f'{relative}: live service domain detected')
        for match in IPV4.finditer(text):
            try:
                addr = ipaddress.ip_address(match.group())
            except ValueError:
                continue
            if addr == ipaddress.ip_address('255.255.255.0') or addr in LAB or addr in RESOLVERS or any(addr in network for network in DOCS):
                continue
            suffix = re.match(r'/([0-9]{1,2})(?![0-9])', text[match.end():])
            if suffix:
                try:
                    policy_network = ipaddress.ip_network(str(addr) + '/' + suffix.group(1), strict=True)
                except ValueError:
                    policy_network = None
                if policy_network in POLICY_PREFIXES:
                    continue
            errors.append(f'{relative}: non-lab IPv4 detected')
            break
        if path.suffix.lower() == '.md':
            for link in re.findall(r'!?\[[^\]]*\]\(([^\s)]+)(?:\s+[^)]*)?\)', text):
                url = urllib.parse.urlsplit(link.strip('<>'))
                if url.scheme or url.netloc or not url.path:
                    continue
                target = (path.parent / urllib.parse.unquote(url.path)).resolve()
                if not target.is_relative_to(root) or not target.exists():
                    errors.append(f'{relative}: broken local link')
    return sorted(set(errors))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=pathlib.Path, default=pathlib.Path(__file__).resolve().parents[1])
    parser.add_argument('--tracked', action='store_true', help='Inspect Git-index paths, not ignored local source files')
    args = parser.parse_args()
    root = args.root.resolve()
    if args.tracked:
        result = subprocess.run(['git', '-C', str(root), 'ls-files', '-z'], capture_output=True, check=True)
        paths = [pathlib.Path(p.decode()) for p in result.stdout.split(b'\0') if p]
    else:
        paths = [p.relative_to(root) for p in root.rglob('*') if p.is_file() and '.git' not in p.relative_to(root).parts and '__pycache__' not in p.relative_to(root).parts]
    errors = verify(root, paths)
    if errors:
        print('\n'.join(errors))
        return 1
    print(f'PASS: {len(paths)} candidate files; no configured disclosure patterns or broken local Markdown links detected.')
    print('This does not prove absence of secrets or replace manual screenshot and Git-history review.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
