"""Run the read-only PowerShell CSV exercise against valid/invalid inputs.

Set PWSH to the executable path; these tests do not contact Active Directory.
"""
import csv
import os
import pathlib
import shutil
import subprocess
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).resolve().parents[1] / 'scripts' / 'Test-OnboardingCsv.ps1'
PWSH = os.environ.get('PWSH') or shutil.which('pwsh')


class OnboardingCsvTests(unittest.TestCase):
    def run_csv(self, rows, header=None):
        self.assertTrue(SCRIPT.is_file(), 'PowerShell validation exercise has not been implemented')
        self.assertTrue(PWSH, 'Set PWSH to an installed PowerShell executable')
        with tempfile.TemporaryDirectory() as d:
            path = pathlib.Path(d) / 'users.csv'
            with path.open('w', newline='') as out:
                writer = csv.writer(out)
                writer.writerow(header or ['SamAccountName', 'GivenName', 'Surname', 'Department'])
                writer.writerows(rows)
            return subprocess.run([PWSH, '-NoLogo', '-NoProfile', '-File', str(SCRIPT), '-Path', str(path)], text=True, capture_output=True)

    def test_valid_input(self):
        r = self.run_csv([['alee', 'Alex', 'Lee', 'IT']])
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn('1 validated', r.stdout)

    def test_duplicate_case_insensitive(self):
        r = self.run_csv([['alee', 'Alex', 'Lee', 'IT'], ['ALee', 'Avery', 'Lee', 'IT']])
        self.assertNotEqual(r.returncode, 0, 'Duplicate usernames must be rejected')
        self.assertIn('Duplicate username', r.stdout + r.stderr)

    def test_empty_given_name(self):
        r = self.run_csv([['alee', '', 'Lee', 'IT']])
        self.assertNotEqual(r.returncode, 0, 'Empty identity fields must be rejected')
        self.assertIn('Required field', r.stdout + r.stderr)

    def test_long_username(self):
        r = self.run_csv([['a' * 21, 'Alex', 'Lee', 'IT']])
        self.assertNotEqual(r.returncode, 0, 'Invalid username length must be rejected')
        self.assertIn('Invalid username', r.stdout + r.stderr)

    def test_missing_column(self):
        r = self.run_csv([['alee', 'Alex', 'Lee']], ['SamAccountName', 'GivenName', 'Surname'])
        self.assertNotEqual(r.returncode, 0, 'Missing columns must be rejected')
        self.assertIn('Missing column', r.stdout + r.stderr)

    def test_invalid_department(self):
        r = self.run_csv([['alee', 'Alex', 'Lee', 'Unknown']])
        self.assertNotEqual(r.returncode, 0, 'Unrecognized departments must be rejected')
        self.assertIn('Invalid department', r.stdout + r.stderr)

    def test_header_only_rejected(self):
        r = self.run_csv([])
        self.assertNotEqual(r.returncode, 0, 'Empty onboarding requests must be rejected')
        self.assertIn('no users', r.stdout + r.stderr)


if __name__ == '__main__':
    unittest.main()
