"""The five demonstrations of the automated loop, with real builds, tests, clients and installs."""

import pytest
from support import ROOT
from unifi_sdks.simulate import simulate


@pytest.mark.parametrize("part", ["changes", "failures"])
def test_the_whole_loop(part):
    simulate(ROOT, ROOT / "build" / "simulation", part)
