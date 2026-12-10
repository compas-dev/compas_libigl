from types import SimpleNamespace

import numpy as np
import pytest
import compas_libigl.isolines as isolines_module
from compas_libigl.isolines import trimesh_isolines


def test_trimesh_isolines(tubemesh):
    triangle_mesh = tubemesh.triangulated()
    scalars = np.array(tubemesh.vertices_attribute("z"), dtype=np.float64)
    meshdata = triangle_mesh.to_vertices_and_faces()
    vertices, edges = trimesh_isolines(meshdata, scalars, number_of_isolines=1)
    assert len(vertices) > 0
    assert len(edges) > 0


def test_trimesh_isolines_validates_inputs(tubemesh):
    triangle_mesh = tubemesh.triangulated()
    scalars = np.array(tubemesh.vertices_attribute("z"), dtype=np.float64)
    with pytest.raises(ValueError):
        trimesh_isolines(triangle_mesh.to_vertices_and_faces(), scalars[:-1], number_of_isolines=1)
    with pytest.raises(ValueError):
        trimesh_isolines(triangle_mesh.to_vertices_and_faces(), scalars, number_of_isolines=0)


def test_trimesh_isolines_returns_empty_result_for_constant_field(monkeypatch, tubemesh):
    triangle_mesh = tubemesh.triangulated()
    meshdata = triangle_mesh.to_vertices_and_faces()
    scalars = np.ones(len(meshdata[0]), dtype=np.float64)
    monkeypatch.setattr(
        isolines_module,
        "_isolines",
        SimpleNamespace(trimesh_isolines=lambda *args: pytest.fail("native isolines should not be called")),
    )

    points, segments = trimesh_isolines(meshdata, scalars, number_of_isolines=2)

    assert points == []
    assert segments == []
