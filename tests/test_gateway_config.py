"""Static fail-closed configuration checks. Live packet tests are separate evidence."""
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
CONFIG = ROOT / 'infrastructure' / 'gateway'


class GatewayConfigTests(unittest.TestCase):
    def text(self, name):
        path = CONFIG / name
        self.assertTrue(path.is_file(), 'Gateway safety configuration is not implemented: ' + name)
        return path.read_text()

    def test_forwarding_policy_is_default_drop(self):
        text = self.text('nftables.conf')
        self.assertRegex(text, r'chain forward\s*\{\s*type filter hook forward priority filter; policy drop;')

    def test_router_input_is_default_drop(self):
        text = self.text('nftables.conf')
        self.assertRegex(text, r'chain input\s*\{\s*type filter hook input priority filter; policy drop;')

    def test_private_and_reserved_destinations_are_blocked(self):
        text = self.text('nftables.conf')
        for prefix in ['10.0.0.0/8', '172.16.0.0/12', '192.168.0.0/16', '169.254.0.0/16', '100.64.0.0/10', '127.0.0.0/8', '224.0.0.0/4', '240.0.0.0/4']:
            self.assertIn(prefix, text, 'Missing required non-public destination block: ' + prefix)
        self.assertIn('iifname "lan0" oifname "wan0" ip daddr @nonpublic4 counter drop', text)

    def test_lan_source_must_match_lab_prefix(self):
        text = self.text('nftables.conf')
        self.assertIn('iifname "lan0" oifname "wan0" ip saddr != 10.77.50.0/24 counter drop', text)

    def test_web_egress_is_limited_to_lab_to_wan(self):
        text = self.text('nftables.conf')
        self.assertIn('iifname "lan0" oifname "wan0" ip saddr 10.77.50.0/24 tcp dport { 80, 443 } counter accept', text)
        self.assertIn('ip daddr @resolvers4 udp dport 53 counter accept', text)
        self.assertIn('ip daddr @resolvers4 tcp dport 53 counter accept', text)

    def test_ipv6_forwarding_is_explicitly_denied(self):
        self.assertIn('meta nfproto ipv6 counter drop', self.text('nftables.conf'))
        text = self.text('60-bonklab.conf')
        self.assertIn('net.ipv6.conf.all.disable_ipv6=1', text)
        self.assertIn('net.ipv6.conf.default.disable_ipv6=1', text)

    def test_nat_is_scoped_and_no_inbound_port_forward_is_defined(self):
        text = self.text('nftables.conf')
        self.assertIn('oifname "wan0" ip saddr 10.77.50.0/24 counter masquerade', text)
        rules = '\n'.join(line.split('#', 1)[0] for line in text.splitlines())
        self.assertNotRegex(rules, r'\b(dnat|redirect)\b')

    def test_persistent_forwarding_defaults_off(self):
        text = self.text('60-bonklab.conf')
        self.assertIn('net.ipv4.ip_forward=0', text)
        self.assertNotIn('net.ipv4.ip_forward=1', text)

    def test_forwarding_service_depends_on_firewall(self):
        text = self.text('bonklab-forwarding.service')
        for line in ['BindsTo=nftables.service', 'After=nftables.service network-online.target', 'ExecStartPre=/usr/sbin/nft list table inet bonklab_filter', 'ExecStartPre=/usr/sbin/nft list table ip bonklab_nat', 'ExecStop=/usr/sbin/sysctl -q -w net.ipv4.ip_forward=0']:
            self.assertIn(line, text, 'Missing fail-closed service control: ' + line)

    def test_dhcp_is_client_only_on_wan(self):
        text = self.text('nftables.conf')
        self.assertIn('iifname "wan0" udp sport 67 udp dport 68 counter accept', text)
        self.assertNotRegex(text, r'udp dport 67 .*accept')


if __name__ == '__main__':
    unittest.main()
