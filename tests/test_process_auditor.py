import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from process_auditor import check_privileges

class TestProcessAuditor(unittest.TestCase):
    def test_check_privileges(self):
        mock_procs = [
            {"pid": 1, "uid": 0, "cmd": "/sbin/init"}, # Safe, init needs root
            {"pid": 100, "uid": 33, "cmd": "nginx: worker process"}, # Safe, non-root uid (33)
            {"pid": 101, "uid": 0, "cmd": "nginx: master process"} # Unsafe/Flagged if we consider master or just nginx
        ]
        
        findings = check_privileges(mock_procs)
        
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0]['pid'], 101)
        self.assertIn("nginx", findings[0]['cmd'])

if __name__ == '__main__':
    unittest.main()
