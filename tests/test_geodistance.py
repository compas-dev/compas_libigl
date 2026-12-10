from compas_libigl.geodistance import trimesh_geodistance
from compas_libigl.geodistance import trimesh_geodistance_multiple


def test_trimesh_geodistance(tubemesh):
    triangle_mesh = tubemesh.triangulated()
    source = 0
    meshdata = triangle_mesh.to_vertices_and_faces()
    distances = trimesh_geodistance(meshdata, source, method="exact")
    assert len(distances) == tubemesh.number_of_vertices()
    distances = trimesh_geodistance(meshdata, source, method="heat")
    assert len(distances) == tubemesh.number_of_vertices()


def test_trimesh_geodistance_multiple(tubemesh):
    triangle_mesh = tubemesh.triangulated()
    M = triangle_mesh.to_vertices_and_faces()
    sources = [0, 1]
    distances = trimesh_geodistance_multiple(M=M, sources=sources, method="exact")
    assert len(distances) == tubemesh.number_of_vertices()
    distances = trimesh_geodistance_multiple(M=M, sources=sources, method="heat")
    assert len(distances) == tubemesh.number_of_vertices()
