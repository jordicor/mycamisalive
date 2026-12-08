import unittest
from pathlib import Path
from unittest.mock import patch

from mycamisalive import container

from opticnerve.products import ProductProfile

PROFILE = Path(container.__file__).with_name("profile.json")


class MyCamIsAliveTests(unittest.TestCase):
    def test_the_profile_loads_against_the_installed_engine(self):
        profile = ProductProfile.load(PROFILE)
        self.assertEqual((profile.name, profile.toolset), ("mycamisalive", "home"))

    def test_the_container_entry_runs_mycamisalive_in_container_mode(self):
        with patch("opticnerve.products.run", return_value=0) as run:
            self.assertEqual(container.main(["start"]), 0)
        self.assertEqual(run.call_args.args, (PROFILE, ["start"]))
        self.assertEqual(run.call_args.kwargs, {"container": True})


if __name__ == "__main__":
    unittest.main()
