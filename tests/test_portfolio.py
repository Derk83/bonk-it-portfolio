"""Behavior tests for the publication guard; no network or live lab access."""
import pathlib
import subprocess
import sys
import tempfile
import unittest

TOOL = pathlib.Path(__file__).resolve().parents[1] / 'tools' / 'verify_portfolio.py'


class PublicationGuardTests(unittest.TestCase):
    def check_tree(self, files):
        self.assertTrue(TOOL.is_file(), 'Publication verifier has not been implemented')
        with tempfile.TemporaryDirectory() as d:
            root = pathlib.Path(d)
            for name, text in files.items():
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text)
            return subprocess.run([sys.executable, str(TOOL), '--root', str(root)], capture_output=True, text=True)

    def test_accepts_lab_only_content(self):
        result = self.check_tree({'README.md': '# Lab\n10.77.50.10\n[Runbook](docs/start.md)\n', 'docs/start.md': 'Use ad.bonklab.test, not a live domain.\n'})
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_rejects_raw_inventory_path(self):
        result = self.check_tree({'private-nodes.json': '{}'})
        self.assertNotEqual(result.returncode, 0, 'Raw inventory must never pass publication review')
        self.assertIn('restricted path', result.stdout)

    def test_rejects_env_file(self):
        result = self.check_tree({'.env': 'EXAMPLE=value'})
        self.assertNotEqual(result.returncode, 0, 'Environment files must be blocked')
        self.assertIn('restricted path', result.stdout)

    def test_rejects_private_key_content(self):
        result = self.check_tree({'notes.md': '-----BEGIN OPENSSH ' + 'PRIVATE KEY-----'})
        self.assertNotEqual(result.returncode, 0, 'Private key material must be blocked')
        self.assertIn('credential pattern', result.stdout)

    def test_rejects_github_token_without_printing_value(self):
        marker = 'ghp_' + 'A' * 36
        result = self.check_tree({'notes.md': marker})
        self.assertNotEqual(result.returncode, 0, 'Credential-like tokens must be blocked')
        self.assertNotIn(marker, result.stdout, 'Verifier must not leak the detected value')

    def test_rejects_home_network_address(self):
        result = self.check_tree({'notes.md': '192.168.' + '0.250'})
        self.assertNotEqual(result.returncode, 0, 'Production/private network addresses must be blocked')
        self.assertIn('non-lab IPv4', result.stdout)

    def test_rejects_live_service_domain(self):
        result = self.check_tree({'notes.md': 'https://service.' + 'bonk' + 'systems.com'})
        self.assertNotEqual(result.returncode, 0, 'Live service hostnames must be blocked')
        self.assertIn('live service domain', result.stdout)

    def test_rejects_broken_local_link(self):
        result = self.check_tree({'README.md': '[Missing](docs/missing.md)'})
        self.assertNotEqual(result.returncode, 0, 'Missing documentation must be reported')
        self.assertIn('broken local link', result.stdout)

    def test_accepts_reviewed_network_policy_literals(self):
        result = self.check_tree({'policy.conf': '10.0.0.0/8 172.16.0.0/12 192.168.0.0/16 0.0.0.0/0 9.9.9.9 149.112.112.112'})
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_rejects_home_host_even_with_cidr_suffix(self):
        for prefix in ('24', '16'):
            with self.subTest(prefix=prefix):
                result = self.check_tree({'notes.md': '192.168.' + '0.250/' + prefix})
                self.assertNotEqual(result.returncode, 0, 'A CIDR suffix must not whitelist a household host')
                self.assertIn('non-lab IPv4', result.stdout)

    def test_rejects_unreviewed_public_address(self):
        result = self.check_tree({'notes.md': '8.8.' + '8.8'})
        self.assertNotEqual(result.returncode, 0, 'Only explicitly reviewed resolver addresses are permitted')
        self.assertIn('non-lab IPv4', result.stdout)

    def test_accepts_anchors_and_external_links(self):
        result = self.check_tree({'README.md': '[Here](#here) [Docs](https://example.com/page)\n'})
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_accepts_documentation_and_mask_addresses(self):
        result = self.check_tree({'README.md': '127.0.0.1 255.255.255.0 192.0.2.1 198.51.100.1 203.0.113.1'})
        self.assertEqual(result.returncode, 0, result.stdout)


if __name__ == '__main__':
    unittest.main()
