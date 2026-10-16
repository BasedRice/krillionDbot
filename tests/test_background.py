import unittest
from types import SimpleNamespace
from unittest.mock import patch

import background


class LaunchTests(unittest.TestCase):
    def test_uses_the_login_task_when_installed(self):
        with patch.object(background.os, "name", "nt"), \
                patch.object(background.subprocess, "run", return_value=SimpleNamespace(returncode=0)) as run, \
                patch.object(background.subprocess, "Popen") as popen:
            background.launch_supervisor()
        self.assertEqual(run.call_args.args[0], ["schtasks", "/run", "/tn", "krillionDbot"])
        popen.assert_not_called()

    def test_starts_it_directly_without_the_task(self):
        with patch.object(background.os, "name", "nt"), \
                patch.object(background.subprocess, "run", return_value=SimpleNamespace(returncode=1)), \
                patch.object(background.subprocess, "Popen") as popen:
            background.launch_supervisor()
        self.assertTrue(popen.call_args.args[0][-1].endswith("background.py"))


if __name__ == "__main__":
    unittest.main()
