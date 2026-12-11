from pathlib import Path

import pytest
from compas.datastructures import Mesh


@pytest.fixture
def tubemesh() -> Mesh:
    return Mesh.from_off(Path(__file__).parents[1] / "data" / "tubemesh.off")
