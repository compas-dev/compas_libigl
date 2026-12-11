from compas_libigl.parametrisation import trimesh_harmonic
from compas_libigl.parametrisation import trimesh_lscm


def test_trimesh_harmonic(tubemesh):
    triangle_mesh = tubemesh.triangulated()
    uv = trimesh_harmonic(triangle_mesh.to_vertices_and_faces())
    assert len(uv) == tubemesh.number_of_vertices()
    assert len(uv[0]) == 2  # Each UV coordinate should be 2D


def test_trimesh_lscm(tubemesh):
    triangle_mesh = tubemesh.triangulated()
    uv = trimesh_lscm(triangle_mesh.to_vertices_and_faces())
    assert len(uv) == tubemesh.number_of_vertices()
    assert len(uv[0]) == 2  # Each UV coordinate should be 2D
